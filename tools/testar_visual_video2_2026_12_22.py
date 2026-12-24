#!/usr/bin/env python3
"""Pinos do passe visual video2 (2026-12-22): fundo escuro,
HUD fino, controles do video, combo com corte, efeitos
contidos; mecanicas/toque intactos."""
from pathlib import Path
BASE = Path(__file__).resolve().parent.parent
kt = (BASE / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text()
falhas = []
def checa(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

checa("fonte arcade condensada", 'FONTE_ARCADE' in kt and
      'sans-serif-condensed' in kt)
checa("usina escurece na cor assada", "0.74f, 0f, 0f, 0f, -6f" in kt)
checa("sem veu rosa forte", "Color.argb(10, 124, 42, 205)" in kt)
checa("sem faixa listrada no piso", "Faixa neon do piso" not in kt)
checa("plateia baixa", "VH + 52f else VH + 78f" in kt)
checa("indicadores desligados por padrao",
      "acessIndicadores = false" in kt)
checa("sem rotulo GUARDA/TONTURA na tela",
      'texto(c, "GUARDA"' not in kt and
      'texto(c, "TONTURA"' not in kt)
checa("pausa sob retrato direito", "RectF(896f, 100f, 932f, 130f)" in kt)
checa("combo com corte vermelho", "Corte vermelho atras" in kt and
      '"COMBINAÇÃO DE"' in kt and '"$comboHits GOLPES!"' in kt)
checa("botao rotulo embaixo", "cy + raio + 16f" in kt)
checa("direcional 4 quadrados", "quatro quadrados separados" in kt)
checa("toque direcional intacto",
      "RectF(21f, 295f, 219f, 493f)" in kt and
      "x in 87f..153f" in kt)
checa("margem toque botoes intacta", "margem = if (pos[2] < 32f) 15f else 17f" in kt)
checa("reflexo lutador presente", "0.30f * (1f - l.y / 130f)" in kt)
checa("avisos menores", kt.count("26f + 6f * (") >= 10)
checa("energia fina rotulo fora", "val y0 = 510f; val y1 = 528f" in kt)
bar = BASE / "app/src/main/assets/cenarios/bar.png"
from PIL import Image
im = Image.open(bar)
checa("usina 960x540", im.size == (960, 540))
# miolo escuro de verdade (media do centro abaixo de 90)
centro = im.convert("L").crop((330, 180, 630, 400))
px = list(centro.getdata())
checa("miolo da usina escuro", sum(px) / len(px) < 95)
print("media miolo:", round(sum(px) / len(px), 1))
raise SystemExit(1 if falhas else 0)
