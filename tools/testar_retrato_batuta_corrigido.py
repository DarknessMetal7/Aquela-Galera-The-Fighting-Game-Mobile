#!/usr/bin/env python3
"""Regressao: retrato da direita encara o centro.

O Guigo apontou o retrato do Batuta ao contrario nos renders
588/505. O HUD do jogo ja espelhava o lado direito; os
renders-espelho e que tinham esquecido o espelho.
"""
from pathlib import Path

from PIL import Image, ImageChops

RAIZ = Path(__file__).resolve().parent.parent
GERADOR = (RAIZ / "tools/gerar_render_589_retrato_batuta_corrigido.py"
           ).read_text(encoding="utf-8")
FONTE = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
         "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
falhas = []


def checa(cond, rotulo):
    print(("OK  " if cond else "FALHA ") + rotulo)
    if not cond:
        falhas.append(rotulo)


checa("if (r.centerX() > 480f)" in FONTE
      and "c.scale(-1f, 1f)" in FONTE,
      "HUD Mobile espelha retrato do lado direito")
checa("if x > W // 2:" in GERADOR
      and "rosto.transpose(Image.FLIP_LEFT_RIGHT)" in GERADOR,
      "gerador do render 589 espelha retrato da direita")

antes = Image.open(
    RAIZ / "renders/588-visual-fluido-darkness-batuta-usina.png"
).convert("RGB")
depois = Image.open(
    RAIZ / "renders/589-retrato-batuta-corrigido.png").convert("RGB")
quadro = (859, 65, 934, 140)
# O fundo atras das bordas transparentes nao espelha, entao
# a prova pixel a pixel e: interior mudou, exterior nao.
checa(ImageChops.difference(
    antes.crop(quadro), depois.crop(quadro)).getbbox() is not None,
    "589: interior do retrato mudou (espelho aplicado)")
fora_antes = antes.copy()
fora_depois = depois.copy()
for img in (fora_antes, fora_depois):
    img.paste((0, 0, 0), quadro)
checa(ImageChops.difference(fora_antes, fora_depois).getbbox() is None,
      "589: nada fora do retrato mudou")

if falhas:
    raise SystemExit(f"{len(falhas)} falha(s): {falhas}")
print("retrato Batuta Mobile: tudo verde")
