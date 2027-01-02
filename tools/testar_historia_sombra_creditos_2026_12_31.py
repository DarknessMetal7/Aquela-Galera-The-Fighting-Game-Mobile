#!/usr/bin/env python3
"""Teste host Mobile HISTORIA_SOMBRA_CREDITOS_CORRENDO_2026-12-31.

Confere presenca/ordem das cenas dos 11 (Jhonatan fora),
Sombra se transformando na pessoa na historia e se
desfazendo no final, creditos correndo pelos cenarios
ate Team Darkness Metal/Fim do jogo e o fluxo
historia->final->creditos->pontuacoes->menu (autosave).
Sem aparelho: so fonte + paridade de textos com 3DS/R36S.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
MOB = (ROOT / "mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt")
DS = ROOT / "3ds/source/main.c"
R36 = (ROOT.parent / "r36s-ports/aquela-galera/src/main.c")
falhas = []


def check(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


t = MOB.read_text(encoding="utf-8")
# consistencia codigo x gradle (sem pino fixo: pino velho gerava falha falsa
# a cada bump de outra frente; corrigido 2027-01-01, 0.625.0/689 na epoca)
import re as _re
_m = _re.search(r'VERSAO_JOGO = "([^"]+)"', t)
gradle = (ROOT / "mobile/app/build.gradle.kts").read_text()
_g = _re.search(r'versionName = "([^"]+)"', gradle)
check(bool(_m) and bool(_g) and _m.group(1) == _g.group(1),
      f"versao codigo={_m.group(1) if _m else '?'} gradle={_g.group(1) if _g else '?'}")

# 11 textos da copia, Jhonatan (8) fora
bloco = t[t.index("fun textosSombraCopia"):
          t.index("fun copiaDoSombra")]
for idx in (0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11):
    check(f"\n        {idx} ->" in bloco or idx == 0,
          f"texto copia idx {idx}")
check("\n        8 ->" not in bloco, "Jhonatan sem cena")
check("copiou" not in bloco and "cara do" not in bloco
      and "virou o" not in bloco,
      "sem texto do que copiou (2027-01-01)")

# historia: morph + taunt da copia + linhas trocam
check("desenharClipCena(c, ASSOMBRADO_IDX, \"idle\"" in t,
      "historia Sombra entra")
check('desenharClipCena(c, copia, "taunt"' in t,
      "copia manda no taunt")
check("textosSombraCopia(idx)" in t, "linhas da copia")
check("A sombra se desfez: ninguém manda na turma." in t,
      "final copia se desfaz (legenda)")

# creditos: 11 entradas ordem selecao + cenarios
ent = t[t.index("fun creditosEntradas"):
        t.index("fun abrirCreditos")]
ordem = [int(x) for x in re.findall(r"Triple\((\d+),", ent)]
check(ordem == [0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 6],
      f"ordem creditos {ordem}")
cen = [int(x) for x in re.findall(r"Triple\(\d+, \"[^\"]+\", (\d+)\)", ent)]
check(cen == [2, 6, 1, 4, 1, 6, 5, 4, 7, 5, 3],
      f"cenarios creditos {cen}")
for s in ("CRÉDITOS", "Team Darkness Metal", "Fim do jogo",
          "Obrigado por jogar!", "PULAR",
          "logo_team_darkness_metal"):
    check(s in t, f"creditos contem {s!r}")
check('"correr", "correr2", "correr3"' in t,
      "fila correndo poses existentes")

# fluxo
check("abrirCreditos(doFinal = true)" in t, "ENDING->creditos")
check("abrirCreditos(doFinal = false)" in t, "menu->creditos")
check("tela == Tela.CREDITOS -> 2" in t,
      "musica pesada existente (Usina) nos creditos")
term = t[t.index("fun terminarCreditos"):
         t.index("fun avancarCreditos")]
check("abrirPontuacoes(" in term and "Tela.MENU" in term,
      "creditos->pontuacoes/menu")
check("salvarAoVoltarMenuPendente = true" in t,
      "autosave preservado")

# paridade de textos com as irmas
for nome, path in (("3DS", DS), ("R36S", R36)):
    irma = path.read_text(encoding="utf-8", errors="ignore")
    for s in ("Uma sombra conhecida tomou a praça...",
              "O chefão que faz a turma lutar",
              "Fim do jogo", "Obrigado por jogar!",
              "Team Darkness Metal"):
        check(s in irma, f"paridade {nome}: {s[:34]!r}")

print("FALHAS:", len(falhas))
sys.exit(1 if falhas else 0)
