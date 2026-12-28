#!/usr/bin/env python3
"""Auditoria contraste/leitura 2026-12-27 (host, sem aparelho).

Mede contraste WCAG dos pares texto/fundo reais das tres
versoes e confere no codigo onde o texto cai: menu/HUD/
anuncio/balao tem placa, contorno ou sombra; o nome da
celula da grade do Mobile caia direto sobre a arte do
retrato (branco 12px sobre camiseta branca do Jao / azul
do Piu: contraste mediano 3,3-3,5 na captura real), sem
a faixa escura que as irmas ja tem (3DS nome sobre celula
escura, R36S nome sobre painel). Correcao: faixa escura
atras do nome da celula, so desenho.
"""
import pathlib, re, sys

RAIZ = pathlib.Path.home() / "workspace"
MOB = RAIZ / "jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
DS = RAIZ / "jogo-luta-3ds/3ds/source/main.c"
R36 = RAIZ / "r36s-ports/aquela-galera/src/main.c"
falhas = []

def lum(r, g, b):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)

def cr(a, b):
    la, lb = lum(*a), lum(*b)
    return (max(la, lb) + .05) / (min(la, lb) + .05)

def mistura(fg, alfa, bg):
    return tuple(round(f * alfa + b * (1 - alfa)) for f, b in zip(fg, bg))

def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)

# pares reais texto/fundo (cores literais do codigo)
pares = [
    ("branco/placa roxa selecionada", (255,255,255), (109,40,217), 4.5),
    ("branco/placa vermelha selecionada", (255,255,255), (185,28,28), 4.5),
    ("lavanda/menu escuro", (200,180,230), (17,11,36), 4.5),
    ("cinza apagado/menu escuro", (150,130,185), (17,11,36), 4.5),
    ("dourado/menu escuro", (250,204,21), (16,10,32), 4.5),
    ("balao escuro/branco", (30,27,45), (245,245,250), 4.5),
    ("preto/dourado selo 1P", (0,0,0), (250,204,21), 4.5),
    ("ceu/contorno anuncio", (125,211,252), (8,47,73), 4.5),
    ("verde/contorno anuncio", (74,222,128), (5,46,22), 4.5),
]
for nome, a, b, minimo in pares:
    checa(f"{nome} {cr(a,b):.2f} >= {minimo}", cr(a, b) >= minimo)

# nome da celula: antes branco sobre arte clara (mediano
# medido na captura 0.374: Jao 3,3 / Piu 3,5 / Mushi 4,2);
# depois branco sobre faixa argb(200,8,5,20) mesmo sobre
# arte branca pura
faixa = mistura((8, 5, 20), 200 / 255, (255, 255, 255))
checa(f"nome celula branco/faixa sobre arte branca {cr((255,255,255),faixa):.2f} >= 4.5",
      cr((255, 255, 255), faixa) >= 4.5)

mob = MOB.read_text(errors="ignore")
ds = DS.read_text(errors="ignore")
r36 = R36.read_text(errors="ignore")

# helpers de texto com sombra/contorno nas tres
checa("Mobile texto() com sombra preta", "setShadowLayer(3f" in mob)
checa("3DS textoM com sombra preta", "px+1,py+1" in ds and "COR(0,0,0)" in ds)
checa("R36S textoSombra com sombra escura",
      "cor(8,4,16,255); texto(x+s,y+s,s,t)" in r36)
# irmas: nome da celula sobre fundo escuro
checa("3DS nome celula sobre celula escura",
      "rectM(x,y0,58,90,COR(24,10,46))" in ds)
checa("R36S nome celula sobre painel",
      "painelDiagonal(x,SEL_GRADE_Y+sobe" in r36)
# correcao Mobile: faixa atras do nome, antes dos selos
i_faixa = mob.find("AUDITORIA_CONTRASTE_LEITURA_2026_12_27")
i_nome = mob.find('texto(c, nomeVisivel(def).substringBefore(" "),')
checa("Mobile faixa escura atras do nome da celula",
      i_faixa != -1 and i_nome != -1 and i_faixa < i_nome
      and "Color.argb(200, 8, 5, 20)" in mob[i_faixa:i_nome])
checa("Mobile versao 0.375.0", 'VERSAO_JOGO = "0.375.0"' in mob)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
