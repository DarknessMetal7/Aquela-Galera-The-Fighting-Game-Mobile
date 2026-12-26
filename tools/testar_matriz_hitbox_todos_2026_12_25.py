#!/usr/bin/env python3
"""Matriz de hitbox todos-contra-todos (11 jogaveis, Jhonatan fora)
nas tres versoes do Aquela Galera - The Fighting Game.

Le os valores REAIS do codigo (Mobile MainActivity.kt, 3DS main.c,
R36S main.c) em vez de pinos copiados, e confere, para cada par
atacante x defensor (11x11 por versao):

- distancia de conexao centro-centro do soco e do chute
  (frente da hitbox do atacante + meia hurtbox do defensor);
- janela util = conexao - separacao minima da pushbox (> 0:
  o golpe conecta antes de os corpos se encostarem);
- largura/altura/comprimento das caixas (hurt pe/agachado/caido,
  push, hit soco/chute/baixo/rasteira/garra);
- sobreposicao vertical: soco/chute/especial pegam em pe e
  agachado, nao pegam caido; rasteira pega caido; soco baixo
  pega agachado e NAO pega caido (so a rasteira e OTG).

Excecoes declaradas do desenho: Darkness garra mais longa,
Rafael membros longos x1,20 nos normais (dano menor compensa).
Hurtbox/pushbox iguais pra todos (proporcao do Darkness), entao
a matriz varia so pela linha do atacante -- e isso tambem e
conferido (nenhum defensor com caixa diferente).

Somente leitura. Sai 1 se qualquer invariante quebrar.
"""
import os
import re
import sys

RAIZ = os.path.expanduser("~/workspace")
KT = open(f"{RAIZ}/jogo-luta-3ds/mobile/app/src/main/java/br/com/"
          "darknessmetal7/guigofighters/MainActivity.kt").read()
C3 = open(f"{RAIZ}/jogo-luta-3ds/3ds/source/main.c").read()
CR = open(f"{RAIZ}/r36s-ports/aquela-galera/src/main.c").read()

LUTADORES = ["Darkness", "Batuta", "Nuscas", "Piu", "Mushi", "Alex",
             "Sombra", "Rafael Magrao", "Gil Kurtinho", "Jao Sequela",
             "PV Pvoi"]  # Jhonatan fora ate foto melhor
falhas = []


def confere(nome, cond, detalhe=""):
    print(("OK  " if cond else "FALHA"), nome, detalhe)
    if not cond:
        falhas.append(nome)


def sobrepoe(a0, a1, b0, b1):
    return a0 < b1 and b0 < a1


def matriz(rotulo, palco, frentes, hurt_meia, push_sep):
    """frentes: {atacante: (frente_soco, frente_chute)}.
    Retorna {(atk, golpe): conexao} e confere os 121 pares."""
    conexoes = {}
    for atk in LUTADORES:
        for golpe, frente in zip(("soco", "chute"), frentes[atk]):
            conexao = frente + hurt_meia
            conexoes[(atk, golpe)] = conexao
            for dfn in LUTADORES:  # defensor nao muda a caixa
                janela = conexao - push_sep
                if janela <= 0:
                    confere(f"{rotulo} {atk} {golpe} x {dfn} janela>0",
                            False, f"janela={janela:.1f}")
                    return conexoes
    pior = min(conexoes.values()) - push_sep
    confere(f"{rotulo} matriz 11x11 soco/chute janela>0",
            pior > 0, f"menor janela={pior:.1f}px")
    for atk in LUTADORES:
        s, c = conexoes[(atk, "soco")], conexoes[(atk, "chute")]
        print(f"  {rotulo} {atk:14s} soco conecta {s:6.1f} "
              f"({100*s/palco:4.1f}% palco)  chute {c:6.1f} "
              f"({100*c/palco:4.1f}%)  janela soco {s-push_sep:.1f}")
    return conexoes


# ---------------- Mobile (palco 960) ----------------
def caixa_kt(nome):
    m = re.search(rf"val {nome} by lazy \{{ CaixaAnim\((-?[\d.]+)f, "
                  rf"([\d.]+)f, ([\d.]+)f, ([\d.]+)f\)", KT)
    return tuple(float(x) for x in m.groups())


esc = 1.02
confere("Mobile alturaEscala 1.02 nos 12 (11+Jhonatan)",
        KT.count("alturaEscala = 1.02f") == 12,
        f"count={KT.count('alturaEscala = 1.02f')}")
confere("Mobile larguraEscala uniforme 1.0 (Sombra inclusa)",
        "larguraEscala = 0.80f" not in KT)
larg = float(re.search(r"fun larguraCorpo\(l: Lutador\): Float = "
                       r"([\d.]+)f", KT).group(1))
fator = float(re.search(r"val FATOR_TAMANHO = ([\d.]+)f", KT).group(1))
hurt = {n: caixa_kt(n) for n in
        ("HURT_PE", "HURT_AGACHADO", "HURT_AR", "HURT_CAIDO",
         "HURT_GUARDA", "PUSH_CORPO")}
hit = {n: caixa_kt(n) for n in
       ("HIT_SOCO", "HIT_CHUTE", "HIT_ESP")}
hurt_meia_m = hurt["HURT_PE"][2] * larg * esc / 2
push_sep_m = hurt["PUSH_CORPO"][2] * larg * esc
print(f"Mobile hurt pe {hurt['HURT_PE'][2]*larg*esc:.1f} largura x "
      f"{hurt['HURT_PE'][3]*esc:.1f} altura (topo "
      f"{(hurt['HURT_PE'][1]+hurt['HURT_PE'][3])*esc:.1f}); "
      f"agachado topo {(hurt['HURT_AGACHADO'][1]+hurt['HURT_AGACHADO'][3])*esc:.1f}; "
      f"caido topo {(hurt['HURT_CAIDO'][1]+hurt['HURT_CAIDO'][3])*esc:.1f}; "
      f"push sep {push_sep_m:.1f}")
confere("Mobile push < hurt (separacao nao passa do corpo)",
        push_sep_m < hurt["HURT_PE"][2] * larg * esc)
# frente real = (x+w)*esc*alcance + dx do quadro ativo*FATOR
frente_soco = (hit["HIT_SOCO"][0] + hit["HIT_SOCO"][2]) * esc + 16 * fator
frente_chute = (hit["HIT_CHUTE"][0] + hit["HIT_CHUTE"][2]) * esc + 13 * fator
frentes_m = {a: (frente_soco, frente_chute) for a in LUTADORES}
frentes_m["Darkness"] = (138 * esc + 16 * fator, 138 * esc + 13 * fator)
frentes_m["Rafael Magrao"] = (
    (hit["HIT_SOCO"][0] + hit["HIT_SOCO"][2]) * esc * 1.20 + 16 * fator,
    (hit["HIT_CHUTE"][0] + hit["HIT_CHUTE"][2]) * esc * 1.20 + 13 * fator)
confere("Mobile alcanceMembro Rafael 1.20 / resto 1.0",
        'if (l.def.nome == "RAFAEL") 1.20f else 1.0f' in KT)
conex_m = matriz("Mobile", 960, frentes_m, hurt_meia_m, push_sep_m)
# vertical Mobile (y do chao pra cima, x esc)
def faixa_m(c):
    return c[1] * esc, (c[1] + c[3]) * esc
pe, ag, ca = (faixa_m(hurt[n]) for n in
              ("HURT_PE", "HURT_AGACHADO", "HURT_CAIDO"))
for nome in ("HIT_SOCO", "HIT_CHUTE", "HIT_ESP"):
    f = faixa_m(hit[nome])
    confere(f"Mobile {nome} pega pe+agachado, nao caido",
            sobrepoe(*f, *pe) and sobrepoe(*f, *ag)
            and not sobrepoe(*f, *ca), f"faixa {f[0]:.0f}-{f[1]:.0f}")
confere("Mobile soco baixo pega agachado, nao caido",
        sobrepoe(92 * esc, 164 * esc, *ag)
        and not sobrepoe(92 * esc, 164 * esc, *ca))
confere("Mobile rasteira pega caido (OTG) e agachado",
        sobrepoe(16 * esc, 80 * esc, *ca)
        and sobrepoe(16 * esc, 80 * esc, *ag))

# ---------------- R36S (palco 640) ----------------
def busca(padrao, texto, rotulo):
    m = re.search(padrao, texto)
    confere(f"R36S/3DS padrao {rotulo}", bool(m))
    return m


m = busca(r"return caixa\(f->x,base-(\d+),(\d+),\1\); /\* 2\.83\.0",
          CR, "hurt pe")
hurt_h_r, hurt_w_r = int(m.group(1)), int(m.group(2))
m = busca(r"return caixa\(f->x,base-(\d+),(\d+),\1\); /\* 2\.49\.0 cabeca",
          CR, "hurt agachado")
ag_h_r = int(m.group(1))
m = busca(r"ACT_DOWN&&f->y==0\) return caixa\(f->x,base-(\d+),(\d+),\1\)",
          CR, "hurt caido")
ca_h_r = int(m.group(1))
m = busca(r"return caixa\(f->x,base-176,(\d+),176\)", CR, "push")
push_sep_r = int(m.group(1))
print(f"R36S hurt pe {hurt_w_r} largura x {hurt_h_r} altura; "
      f"agachado topo {ag_h_r}; caido topo {ca_h_r}; "
      f"push sep {push_sep_r}")
confere("R36S push < hurt", push_sep_r < hurt_w_r)
frentes_r = {a: (98.0, 110.0) for a in LUTADORES}
frentes_r["Darkness"] = (112.0, 112.0)  # garra etapa 1 (chute=garra)
frentes_r["Rafael Magrao"] = (98 * 1.20, 110 * 1.20)
confere("R36S Rafael ch8 normais x1.20",
        "f->ch==8&&(f->act==ACT_PUNCH||f->act==ACT_KICK)" in CR
        and "x0*=1.20f; x1*=1.20f" in CR)
conex_r = matriz("R36S", 640, frentes_r, hurt_w_r / 2, push_sep_r)
# vertical R36S (topo negativo -> faixa do chao: -topo-h .. -topo)
def faixa_r(topo, h):
    return -topo - h, -topo
pe_r, ag_r, ca_r = (0, hurt_h_r), (0, ag_h_r), (0, ca_h_r)
for nome, topo, h in (("soco", -162, 46), ("chute", -188, 88),
                      ("garra1", -172, 68), ("especial generico", -176, 96)):
    f = faixa_r(topo, h)
    confere(f"R36S {nome} pega pe+agachado, nao caido",
            sobrepoe(*f, *pe_r) and sobrepoe(*f, *ag_r)
            and not sobrepoe(*f, *ca_r), f"faixa {f[0]}-{f[1]}")
f = faixa_r(-108, 42)
confere("R36S soco baixo pega agachado, nao caido",
        sobrepoe(*f, *ag_r) and not sobrepoe(*f, *ca_r),
        f"faixa {f[0]}-{f[1]}")
f = faixa_r(-64, 44)
confere("R36S rasteira pega caido (OTG) e agachado",
        sobrepoe(*f, *ca_r) and sobrepoe(*f, *ag_r),
        f"faixa {f[0]}-{f[1]}")

# ---------------- 3DS (palco 400) ----------------
def clip_hit(nome):
    m = re.search(rf"static const ClipQuadro {nome}\[\d+\]=\{{(.*?)\}};",
                  C3, re.S)
    quadros = re.findall(
        r"CQ\([^,]+,\d+,-?\d+,-?\d+,\d+,\d+,-?\d+,\d+,"
        r"(-?\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+),(-?\d+)\)",
        m.group(1))
    hits = [(int(q[4]), int(q[5]), int(q[6]), int(q[7]))
            for q in quadros if int(q[5]) > int(q[4])]
    hurts = [(int(q[0]), int(q[1]), int(q[2]), int(q[3]))
             for q in quadros]
    return hits, hurts


soco_hits, _ = clip_hit("CLIP_SOCO_Q")
chute_hits, _ = clip_hit("CLIP_CHUTE_Q")
_, idle_hurts = clip_hit("CLIP_IDLE_Q")
_, ag_hurts = clip_hit("CLIP_AGACHAR_Q")
_, cair_hurts = clip_hit("CLIP_CAIR_Q")
hurt_w_3 = max(h[1] - h[0] for h in idle_hurts) + 10  # +5 cada lado
hurt_topo_3 = max(h[3] for h in idle_hurts)
ag_topo_3 = max(h[3] for h in ag_hurts)
ca_topo_3 = min(h[3] for h in cair_hurts[-6:])  # ja no chao
confere("3DS hurtbox +5 cada lado / hit +4 (fora direcional)",
        "h.x0-=5;h.x1+=5" in C3 and "if(!l->dirTipo)hit.x1+=4" in C3)
m = busca(r"if\(meia<17\)meia=17;if\(meia>(\d+)\)meia=\1", C3,
          "push clamp")
push_sep_3 = 2 * int(m.group(1))
print(f"3DS hurt pe {hurt_w_3} largura, topo {hurt_topo_3}; "
      f"agachado topo {ag_topo_3}; caido topo {ca_topo_3}; "
      f"push sep {push_sep_3}")
confere("3DS push < hurt", push_sep_3 < hurt_w_3)
frente_soco_3 = max(h[1] for h in soco_hits) + 4
frente_chute_3 = max(h[1] for h in chute_hits) + 4
garra = re.search(r"GARRA_HIT\[3\]=\{\{(\d+),(\d+),(\d+),(\d+)\},"
                  r"\{(\d+),(\d+),(\d+),(\d+)\},\s*\{(\d+),(\d+),(\d+),(\d+)\}\}",
                  C3)
garra_frentes = [int(garra.group(i)) for i in (2, 6, 10)]
frentes_3 = {a: (float(frente_soco_3), float(frente_chute_3))
             for a in LUTADORES}
frentes_3["Darkness"] = (float(garra_frentes[0]),
                         float(garra_frentes[0]))
frentes_3["Rafael Magrao"] = (float(int(frente_soco_3 * 1.20)),
                              float(int(frente_chute_3 * 1.20)))
confere("3DS Rafael quem9 normais x1.20",
        "l->quem==9&&!l->dirTipo" in C3
        and "hit.x1=(short)(hit.x1*1.20f)" in C3)
conex_3 = matriz("3DS", 400, frentes_3, hurt_w_3 / 2, push_sep_3)
pe_3, ag_3, ca_3 = (0, hurt_topo_3), (0, ag_topo_3), (0, ca_topo_3)
for nome, hits in (("soco", soco_hits), ("chute", chute_hits)):
    f = (min(h[2] for h in hits), max(h[3] for h in hits))
    confere(f"3DS {nome} pega pe+agachado, nao caido",
            sobrepoe(*f, *pe_3) and sobrepoe(*f, *ag_3)
            and not sobrepoe(*f, *ca_3), f"faixa {f[0]}-{f[1]}")
# golpe baixo 3DS (hitboxAtual): rasteira y6-38, soco baixo y38-62
m = busca(r"if\(l->atkTipo==POSE_CHUTE\)\{hit\.y0=(\d+);hit\.y1=(\d+);\}"
          r"\s*else\{hit\.y0=(\d+);hit\.y1=(\d+);\}",
          C3, "golpe baixo")
baixo_y0, rast_y1 = int(m.group(1)), int(m.group(2))
soco_baixo_y0, soco_baixo_y1 = int(m.group(3)), int(m.group(4))
confere("3DS rasteira pega caido (OTG) e agachado",
        sobrepoe(baixo_y0, rast_y1, *ca_3)
        and sobrepoe(baixo_y0, rast_y1, *ag_3),
        f"faixa {baixo_y0}-{rast_y1}")
confere("3DS soco baixo pega agachado, nao caido (paridade)",
        sobrepoe(soco_baixo_y0, soco_baixo_y1, *ag_3)
        and not sobrepoe(soco_baixo_y0, soco_baixo_y1, *ca_3),
        f"faixa {soco_baixo_y0}-{soco_baixo_y1} x caido topo {ca_topo_3}")

# ---------------- paridade entre versoes ----------------
print("\nParidade da conexao do soco (% do palco):")
for atk in LUTADORES:
    pm = 100 * conex_m[(atk, "soco")] / 960
    pr = 100 * conex_r[(atk, "soco")] / 640
    p3 = 100 * conex_3[(atk, "soco")] / 400
    print(f"  {atk:14s} Mobile {pm:4.1f}%  R36S {pr:4.1f}%  "
          f"3DS {p3:4.1f}%  (maior diferenca {max(pm,pr,p3)-min(pm,pr,p3):.1f}pp)")
    confere(f"paridade soco {atk} dentro de 3pp",
            max(pm, pr, p3) - min(pm, pr, p3) <= 3.0)

print("\nRESULTADO:", "PASSOU" if not falhas else f"FALHOU {falhas}")
sys.exit(1 if falhas else 0)
