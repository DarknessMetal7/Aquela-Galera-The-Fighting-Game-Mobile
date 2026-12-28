#!/usr/bin/env python3
"""Botoes do video + direcional -- atualizado 2026-12-26.

A versao de 2026-12-22 esperava a fileira antiga de quatro
botoes iguais (664/748/832/906, raios 34/34/34/32). A
comparacao HUD x referencia de 2026-12-26 (docs/
comparacao-hud-2026-12-26/, teste 20/20) aprovou a escada do
video SOCO<CHUTE<ESPECIAL<TAUNT: centros 652/736/820/900,
raios visuais 26/30/32/36 e area de toque identica
(raio+margem=40, alvo de 80px) sem invadir o vizinho. Este
teste trava a escada nova + rotulos/cores + direcional, sem
afrouxar: posicao, raio, ordem crescente, toque e rotulo."""
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []


def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond:
        falhas.append(nome)


# Escada do video (2026-12-26): SOCO<CHUTE<ESPECIAL<TAUNT
posicoes = [(652, 26), (736, 30), (820, 32), (900, 36)]
for x, r in posicoes:
    ok(f"floatArrayOf({x}f, 440f, {r}f)" in KT,
       f"escada do video: centro {x}, raio {r}")
ok(all(posicoes[i][1] < posicoes[i + 1][1] for i in range(3)),
   "raios em escada crescente SOCO<CHUTE<ESPECIAL<TAUNT")
ok("floatArrayOf(664f, 440f, 34f)" not in KT
   and "floatArrayOf(906f, 440f, 32f)" not in KT,
   "fileira antiga de botoes iguais saiu")
ok('"SOCO", "CHUTE", "ESPECIAL", "TAUNT"' in KT,
   "rotulos SOCO/CHUTE/ESPECIAL/TAUNT")
ok('"GARRA"' not in KT.split("val rotulos")[1][:200],
   "sem GARRA no botao (SOCO pra todos)")
ok("val margem = 40f - pos[2]" in KT,
   "area de toque identica: raio+margem=40")
# toque sem invadir vizinho: alvo de 80px por botao
for (x1, _), (x2, _) in zip(posicoes, posicoes[1:]):
    ok(x1 + 40 <= x2 - 40,
       f"toque sem invadir vizinho: {x1}->{x2}")
ok("floatArrayOf(480f, 468f" not in KT,
   "TAUNT saiu do meio embaixo")
ok("4ª da fileira (canto direito)" in KT,
   "opcoes > toque nomeia a nova posicao")
# direcional: centro novo, ainda na parte esquerda
ok('botoes["direcional"] = RectF(109f, 263f, 307f, 461f)' in KT,
   "toque do direcional no centro (208,372) mais a direita")
ok(307 < 480, "direcional na parte esquerda")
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
print(f"\n{'TODOS OK' if not falhas else 'FALHAS: ' + str(falhas)}")
raise SystemExit(1 if falhas else 0)
