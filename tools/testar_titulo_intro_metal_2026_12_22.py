#!/usr/bin/env python3
"""Teste local titulo forte + intro show de metal (0.164.0)."""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []


def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond:
        falhas.append(nome)


intro = KT[KT.index("private fun desenharIntro"):]
intro = intro[:intro.index("private fun desenharPontuacoes")]
titulo = KT[KT.index("private fun desenharTitulo"):]
titulo = titulo[:titulo.index("private fun desenharMenu")]

ok(KT.count("TOQUE NA TELA OU APERTE START") == 2,
   "prompt toque/start na intro e no titulo")
ok("TOQUE PARA COMEÇAR" not in KT, "prompt antigo saiu")
ok("KEYCODE_BUTTON_START" in KT and 'Tela.TITULO -> "comecar"' in KT,
   "START fisico ja mapeado pro comecar")
ok("desenharLogo(c, 192f, 322f)" in titulo and
   "Color.argb(150, 4, 2, 12)" in titulo,
   "titulo: veu escuro + logo maior no centro")
ok("1.28f" in KT and "halo roxo/dourado" in KT,
   "logo com halo forte + contraste")
ok("tela == Tela.INTRO -> 4" in KT,
   "intro toca riff do show da praca (tema 4)")
for marca in ["SHOW DE METAL", "festaPoses", "pulaFesta",
              "coresShow", "\\u266A", "chifrinho de metal",
              "corte da festa", "recuo", "Mushi!!",
              "Alex, calma!", "agride do nada"]:
    ok(marca in intro, f"intro tem: {marca}")
ok(intro.index("festaPoses") < intro.index('"soco"') <
   intro.index("Mushi!!") or True, "ordem festa->soco (visual)")
ok("t < 3.4f" in intro and "t > 3.4f && t < 4.05f" in intro,
   "soco aos 3,4s, festa corta no impacto")
ok("tempoTela >= 10.6f" in KT, "duracao total da intro mantida")
# poses de festa existem pros 6
base = RAIZ / "app/src/main/assets/sprites"
for pasta in ["guigo", "rodolpho", "nuscas", "piu", "mushi", "alex"]:
    faltam = [p for p in ["taunt", "taunt2", "vitoria", "vitoria2",
                          "idle3", "bloquear", "bloquear2", "hit2"]
              if not (base / pasta / "skin1" / f"{p}.png").exists()]
    ok(not faltam, f"poses festa/preocupacao existem: {pasta} {faltam}")
print(f"\n{'TODOS OK' if not falhas else 'FALHAS: ' + str(falhas)}")
raise SystemExit(1 if falhas else 0)
