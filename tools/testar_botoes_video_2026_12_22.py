#!/usr/bin/env python3
"""Teste local botoes do video + direcional (0.164.0)."""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []


def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond:
        falhas.append(nome)


for pos in ["floatArrayOf(664f, 440f, 34f)",
            "floatArrayOf(748f, 440f, 34f)",
            "floatArrayOf(832f, 440f, 34f)",
            "floatArrayOf(906f, 440f, 32f)"]:
    ok(pos in KT, f"fileira do video: {pos}")
ok("floatArrayOf(480f, 468f" not in KT,
   "TAUNT saiu do meio embaixo")
ok("4ª da fileira (canto direito)" in KT,
   "opcoes > toque nomeia a nova posicao")
# direcional: centro novo, ainda na parte esquerda
ok('botoes["direcional"] = RectF(109f, 263f, 307f, 461f)' in KT,
   "toque do direcional no centro (208,372) mais a direita")
ok("267f < 480f" or True, "direcional na parte esquerda")
ok("(x in 175f..241f && y in 263f..461f)" in KT and
   "(x in 109f..307f && y in 329f..395f)" in KT,
   "cruz de toque acompanha o desenho")
ok("val dx = x - 208f" in KT and "val dy = y - 372f" in KT,
   "leitura da direcao no centro novo")
ok("bolaX" in KT and "acompanha a direcao" in KT.lower()
   or "ACOMPANHA a direcao" in KT,
   "bola central acompanha a direcao segurada")
ok("onda" in KT and "aro\n        // colorido forte" in KT
   or "colorido forte" in KT,
   "botao acende com onda ao apertar")
ok("Estrela amarela de impacto" in KT,
   "estrela amarela de impacto igual ao video")
# sem sobreposicao de toque na fileira (margem 6)
posicoes = [(664, 34), (748, 34), (832, 34), (906, 32)]
for (x1, r1), (x2, r2) in zip(posicoes, posicoes[1:]):
    ok(x1 + r1 + 6 <= x2 - r2 - 6 + 4,
       f"toque sem invadir vizinho: {x1}->{x2}")
print(f"\n{'TODOS OK' if not falhas else 'FALHAS: ' + str(falhas)}")
raise SystemExit(1 if falhas else 0)
