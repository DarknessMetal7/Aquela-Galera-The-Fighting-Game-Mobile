#!/usr/bin/env python3
"""Recompoe a Usina Do Metal na proporcao de cenario KOF.

Nao gera arte nova: usa a imagem aprovada e reduz uniformemente o
bar para 88%, ancorado no chao (pes em y=452). Assim letreiro sai
de tras do HUD, balcao/bancos/garrafas ficam menores que os
lutadores e sobra plano de chao na frente, como nos cenarios KOF.
O entorno e a mesma arte ampliada, desfocada e escurecida (profundidade).
Uso: ajustar_usina.py [fonte] [destino]
"""
from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

raiz = Path(__file__).resolve().parent.parent
fonte = Path(sys.argv[1]) if len(sys.argv) > 1 else raiz / "app/src/main/assets/cenarios/bar.png"
destino = Path(sys.argv[2]) if len(sys.argv) > 2 else raiz / "app/src/main/assets/cenarios/bar.png"
src = Image.open(fonte).convert("RGB")
# Normaliza a arte aprovada p/ 960x540 (recorte central 16:9, sem distorcer)
alvo = 16 / 9
if src.width / src.height > alvo:
    w = round(src.height * alvo); x = (src.width - w) // 2
    src = src.crop((x, 0, x + w, src.height))
else:
    h = round(src.width / alvo); y = (src.height - h) // 2
    src = src.crop((0, y, src.width, y + h))
src = src.resize((960, 540), Image.LANCZOS)
if src.info.get("real_fighters_usina") == "kof-88":
    raise SystemExit("fonte ja ajustada (marcador kof-88); passe a arte original")

# Fundo de profundidade: mesma arte, maior, escura e desfocada.
fundo = src.resize((1152, 648), Image.LANCZOS).crop((96, 54, 1056, 594))
fundo = ImageEnhance.Brightness(fundo).enhance(0.58).filter(ImageFilter.GaussianBlur(3))

# Bar em 88% (845x475), centrado e com a base no fim da tela:
# letreiro ~y83 (abaixo das barras), balcao ~y329, bancos ate ~y410,
# pes dos lutadores em y452 = plano da frente bem separado do fundo.
bar = src.resize((845, 475), Image.LANCZOS)
mascara = Image.new("L", bar.size, 0)
d = ImageDraw.Draw(mascara)
d.rectangle([12, 10, 845 - 12, 475], fill=255)
mascara = mascara.filter(ImageFilter.GaussianBlur(8))
fundo.paste(bar, (58, 65), mascara)
# Teto escuro: apaga o letreiro fantasma da camada de profundidade
teto = Image.new("RGBA", (960, 540), (0, 0, 0, 0)); dt = ImageDraw.Draw(teto)
for y in range(84):
    dt.line([(0, y), (960, y)], fill=(5, 10, 8, round(242 * (1 - y / 84))))
for x in range(70):
    a = round(150 * (1 - x / 70))
    dt.line([(x, 0), (x, 540)], fill=(4, 8, 6, a))
    dt.line([(959 - x, 0), (959 - x, 540)], fill=(4, 8, 6, a))
fundo = Image.alpha_composite(fundo.convert("RGBA"), teto).convert("RGB")

# Vinheta leve nas bordas pra cena nao competir com os lutadores.
vin = Image.new("L", (960, 540), 0)
dv = ImageDraw.Draw(vin)
dv.ellipse([-220, -150, 1180, 690], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(90))
preto = Image.new("RGB", (960, 540), (4, 8, 6))
saida = Image.composite(fundo, preto, vin)
from PIL.PngImagePlugin import PngInfo
meta = PngInfo(); meta.add_text("real_fighters_usina", "kof-88")
saida.save(destino, pnginfo=meta)
print(f"Usina ajustada: {destino} 960x540, bar 88%, letreiro fora do HUD")
