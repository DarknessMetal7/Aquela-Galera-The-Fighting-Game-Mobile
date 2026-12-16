#!/usr/bin/env python3
"""Gera asset do logo oficial + icones do launcher a partir da arte
aprovada pelo Guigo (gotico metal, lavaredas, brilho equilibrado).
Fundo preto vira transparencia suave (alpha pela luminosidade),
pra logo assentar no fundo escuro do jogo sem retangulo visivel."""
import os, sys
from PIL import Image
import numpy as np

BASE = os.path.join(os.path.dirname(__file__), "..")
FONTE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    BASE, "..", "opcoes",
    "media-generation-mesmo-logotipo-real-fighters-d-0-"
    "1ab2e3c2-b5b7-4270-bb45-7a1a45e08838.webp")

img = Image.open(FONTE).convert("RGB")
# Recorte do logo (letras + lavaredas), tirando o preto sobrando
logo = img.crop((30, 50, 1378, 1680))
a = np.asarray(logo).astype(np.int16)
brilho = a.max(axis=2)
alpha = np.clip((brilho - 12) * 5, 0, 255).astype(np.uint8)
rgba = np.dstack([np.asarray(logo), alpha])
asset = Image.fromarray(rgba, "RGBA")
asset = asset.resize((720, int(720 * asset.height / asset.width)),
                     Image.LANCZOS)
destino = os.path.join(BASE, "app/src/main/assets/logo.png")
asset.quantize(colors=256, method=Image.FASTOCTREE).save(
    destino, optimize=True)
print("asset:", destino, asset.size, os.path.getsize(destino), "bytes")

# Icone do APK: recorte quadrado centrado nas letras, fundo preto
icone = img.crop((104, 280, 1304, 1480))
tamanhos = {"mdpi": 48, "hdpi": 72, "xhdpi": 96,
            "xxhdpi": 144, "xxxhdpi": 192}
for dens, tam in tamanhos.items():
    pasta = os.path.join(BASE, f"app/src/main/res/mipmap-{dens}")
    os.makedirs(pasta, exist_ok=True)
    icone.resize((tam, tam), Image.LANCZOS).save(
        os.path.join(pasta, "ic_launcher.png"), optimize=True)
    # Round: mesmo logo com mascara circular sobre preto
    redondo = icone.resize((tam, tam), Image.LANCZOS).convert("RGBA")
    mascara = Image.new("L", (tam, tam), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mascara).ellipse([0, 0, tam, tam], fill=255)
    redondo.putalpha(mascara)
    redondo.save(os.path.join(pasta, "ic_launcher_round.png"),
                 optimize=True)
    print("icone", dens, tam)
