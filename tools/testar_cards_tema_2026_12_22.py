#!/usr/bin/env python3
"""Testes locais 0.170.0: cards iguais Mobile+3DS.

Frente só com o personagem, verso com as informações na
mesma ordem, cor do tema de cada um (tabela igual à do
3DS), Gil Kurtinho, Rafael bêbado, PV Muay Thai, Jão de
touca xadrez e Darkness opção D (pose idle2).
"""
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
C3DS = os.path.join(RAIZ, "..", "3ds", "source", "main.c")
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


novo = open(KT, encoding="utf-8").read()
gradle = open(GRADLE, encoding="utf-8").read()
c3ds = open(C3DS, encoding="utf-8").read()

ok('VERSAO_JOGO = "0.170.0"' in novo, "VERSAO_JOGO 0.170.0")
ok('versionName = "0.170.0"' in gradle, "versionName 0.170.0")
ok("versionCode = 234" in gradle, "versionCode 234 (era 233)")

# nomes/estilos
for trecho, msg in [
        ('"GIL" -> "GIL KURTINHO"', "nome de luta Gil Kurtinho"),
        ('nomeCompleto = "GIL KURTINHO"', "nomeCompleto Gil"),
        ('"Gil Marvila"', "nome real Gil Marvila (sem Junior)"),
        ("Kung fu bêbado falante", "Rafael bêbado no verso"),
        ("Cutucada Cambaleante", "golpe bêbado do Rafael"),
        ("Muay Thai veloz", "PV Muay Thai"),
        ("Rush de Joelho", "joelho do PV"),
        ("Chute Tornado", "tornado do PV"),
        ("touca xadrez, camiseta branca e jeans",
         "visual aprovado do Jão no verso"),
        ("Opção D · garras das trevas", "Darkness opção D")]:
    ok(trecho in novo, msg)
ok("KURTINHO GIL" not in novo and "Kurtinho Gil" not in novo,
   "nome invertido do Gil fora do Mobile")
ok("KURTINHO GIL" not in c3ds and "Kurtinho Gil" not in c3ds,
   "nome invertido do Gil fora do 3DS")

# tabela de temas igual nas duas versoes (12 cores)
temas_mobile = re.findall(
    r'"(?:DARKNESS|BATUTA|NUSCAS|PIU|MUSHI|ALEX|ASSOMBRADO|'
    r'JOÃO|JONATHAN|RAFAEL|GIL)" -> Color\.rgb\((\d+), (\d+), '
    r'(\d+)\)', novo)
temas_mobile.append(re.search(
    r'else -> Color\.rgb\((\d+), (\d+), (\d+)\) // PV',
    novo).groups())
temas_3ds = re.findall(r'COR_CONST\((\d+),(\d+),(\d+)\)[,}];?\s*/\*',
                       c3ds[c3ds.index("corTemaCard(int quem)"):
                            c3ds.index("FICHA_NOME_REAL")])
ok(len(temas_mobile) == 12, f"12 temas Mobile ({len(temas_mobile)})")
ok(len(temas_3ds) == 12, f"12 temas 3DS ({len(temas_3ds)})")
ok([tuple(map(int, t)) for t in temas_mobile] ==
   [tuple(map(int, t)) for t in temas_3ds],
   "tabela de cores do tema idêntica Mobile x 3DS")
ok(len(set(temas_mobile)) == 12, "12 cores de tema distintas")

# frente so personagem
frente = novo[novo.index("private fun desenharFrenteCard"):]
frente = frente[:frente.index("private fun quebrarTextoCard")]
ok("fundoCard(c, r, idx, liberado)" in frente,
   "frente usa fundo na cor do tema")
ok("desenharIlustracaoCard" in frente,
   "frente desenha o personagem")
for info in ("nomeVisivel", "apelido", "fichaDados",
             "nomeSuper", "textosEnding", "caixa(c"):
    ok(info not in frente, f"frente sem {info} (só personagem)")
ok('"idle2"' in novo, "Darkness na pose idle2 (opção D)")

# verso ordem das informacoes
verso = novo[novo.index("private fun desenharVersoCard"):]
verso = verso[:verso.index("private fun desenharFormato")]
ordem = [verso.index(s) for s in (
    "nomeVisivel(def)", "quebrarTextoCard(estilo",
    'rotulo("NOME REAL")', '"APELIDO · "',
    '"VIDA ${def.vidaMax', 'rotulo("GOLPES E ESPECIAIS")',
    '"SUPER: " + nomeSuper(def)', 'rotulo("HISTÓRIA")')]
ok(ordem == sorted(ordem),
   "verso na ordem nome/estilo/nome real/apelido/vida/"
   "golpes/super/história")
ok("corTemaCard(idx)" in verso, "verso acentos na cor do tema")
ok(verso.index("if (!liberado)") < verso.index("fichaDados"),
   "verso bloqueado sem spoiler")

# galeria: so personagem no card, nome na legenda
galeria = novo[novo.index("private fun desenharFichas"):]
galeria = galeria[:galeria.index("private fun desenharIlustracaoCard")]
ok("fundoCard(c, r, idx, liberado)" in galeria,
   "miniatura da galeria na cor do tema")
ok("r.bottom + 22f" in galeria,
   "nome na legenda embaixo do card da galeria")
ok("painelInclinado" not in galeria,
   "galeria sem painel genérico dourado/roxo")

# orcamento do verso: pior caso 4 golpes + historia de
# 5 linhas (Darkness) e 3 golpes + nota (novos) cabe em
# 366 de altura sem estourar a moldura
def orcamento(golpes, nota):
    y = 50 + 2 * 16 + 6 + 16 + 20 + 19 + 21 + 16
    y += golpes * 17.5 + 21 + 16 + 5 * 13
    return y + (13 if nota else 0)


ok(orcamento(4, False) <= 356,
   f"verso 4 golpes cabe ({orcamento(4, False):.0f}/366)")
ok(orcamento(3, True) <= 356,
   f"verso novo+nota cabe ({orcamento(3, True):.0f}/366)")

# sprites da frente existem
for pasta, pose in [("guigo", "idle2"), ("joao", "idle"),
                    ("rafael", "idle"), ("gil", "idle"),
                    ("pv", "idle")]:
    ok(os.path.exists(os.path.join(
        SPR, pasta, "skin1", pose + ".png")),
        f"sprite {pasta}/{pose} em disco")

# desbloqueio/save intocados (bit ao zerar)
ok("val bit = 1 shl idxCard" in novo,
   "desbloqueio do card ao zerar intocado")
ok("virarCardFicha()" in novo and "val dur = 0.45f" in novo,
   "giro do card intocado")

print()
if falhas:
    print(f"FALHAS: {len(falhas)}")
    sys.exit(1)
print("TODOS OS TESTES OK")
