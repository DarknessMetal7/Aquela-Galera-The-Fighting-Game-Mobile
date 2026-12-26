#!/usr/bin/env python3
"""Proporcao dos novos (Guigo 2026-12-25): Jao desproporcional
na selecao; mesmo defeito em Rafael/Gil/PV. Causa: canvas
256x317 com corpo so na metade de baixo (idle ~52% da altura
do canvas), enquanto os principais preenchem o canvas
(idle ~99%). O desenho usa altura fixa do canvas, entao o
corpo saia com metade do tamanho. Correcao 0.221: recorte
uniforme sem topo vazio + despill verde. Este teste trava:
idle de todos preenche >=88% do canvas, sem pasta backup
nos assets, zips = assets (48 partes / 5187 sprites, workflow 0.248.0)."""
import glob
import hashlib
import os
import zipfile

from PIL import Image

BASE = os.path.join(os.path.dirname(__file__), "..")
ASSETS = os.path.join(BASE, "app/src/main/assets/sprites")
falhas = []

for nome in sorted(os.listdir(ASSETS)):
    pasta = os.path.join(ASSETS, nome)
    for sub in os.listdir(pasta):
        if sub != "skin1":
            falhas.append(f"pasta extra nos assets: {nome}/{sub}")
    im = Image.open(os.path.join(pasta, "skin1/idle.png"))
    alfa = im.convert("RGBA").getchannel("A").point(
        lambda v: 255 if v > 96 else 0)
    bb = alfa.getbbox()
    frac = (bb[3] - bb[1]) / im.height
    print(f"{nome}: idle {im.size} corpo {bb[3]-bb[1]} "
          f"({frac:.1%} do canvas)")
    if frac < 0.88:
        falhas.append(f"{nome} idle so {frac:.1%} do canvas")

partes = sorted(glob.glob(os.path.join(
    BASE, "tools/sprites-*-parte*.zip")))
total = 0
for parte in partes:
    with zipfile.ZipFile(parte) as z:
        for info in z.infolist():
            total += 1
            caminho = os.path.join(
                BASE, "app/src/main/assets", info.filename)
            if not os.path.exists(caminho):
                falhas.append(f"zip sem asset: {info.filename}")
                continue
            if hashlib.sha256(z.read(info.filename)).hexdigest() != \
                    hashlib.sha256(open(caminho, "rb").read()).hexdigest():
                falhas.append(f"zip difere do asset: {info.filename}")
print(f"partes={len(partes)} sprites={total}")
if len(partes) != 48 or total != 5187:
    falhas.append("contagem workflow 48/5187 quebrada")

print("FALHAS:", len(falhas))
for f in falhas:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
