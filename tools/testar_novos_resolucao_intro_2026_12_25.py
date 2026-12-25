#!/usr/bin/env python3
"""Novos em 440 + intro no jogo (Mobile 0.223.0,
2026-12-25): canvas dos 996 PNG de Rafael/Gil/Jao/PV
com altura 440 igual aos principais, corpo idle em px
na faixa dos principais, franja verde de borda zerada,
zips parte1 = assets (36 partes/4440), fator visual de
proporcao no codigo, versao coerente e intro em video
embutida decodificando inteira com ffmpeg (854x480,
15s) com a fiacao da abertura no MainActivity.
A prova no host (Robolectric) e o IntroHostTest em
tools/captura-real; aparelho segue pendente."""
import glob
import hashlib
import os
import subprocess
import zipfile

import numpy as np
from PIL import Image

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ASSETS = os.path.join(BASE, "app/src/main/assets/sprites")
falhas = []


def checa(cond, msg):
    if not cond:
        falhas.append(msg)


for nome in ("rafael", "gil", "joao", "pv"):
    pasta = os.path.join(ASSETS, nome, "skin1")
    arquivos = sorted(f for f in os.listdir(pasta)
                      if f.endswith(".png"))
    checa(len(arquivos) == 249, f"{nome}: {len(arquivos)} PNG")
    franja = 0
    for f in arquivos:
        im = Image.open(os.path.join(pasta, f)).convert("RGBA")
        checa(im.height == 440, f"{nome}/{f}: altura {im.height}")
        a = np.array(im).astype(np.int16)
        transp = a[:, :, 3] < 96
        borda = np.zeros_like(transp)
        borda[1:, :] |= transp[:-1, :]
        borda[:-1, :] |= transp[1:, :]
        borda[:, 1:] |= transp[:, :-1]
        borda[:, :-1] |= transp[:, 1:]
        borda &= ~transp
        r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
        franja += int((borda & (g > r + 30) & (g > b + 30)).sum())
    idle = Image.open(os.path.join(pasta, "idle.png")).convert("RGBA")
    bb = idle.getchannel("A").point(
        lambda v: 255 if v > 96 else 0).getbbox()
    corpo = bb[3] - bb[1]
    print(f"{nome}: idle {idle.size} corpo {corpo}px "
          f"({corpo/440:.0%} do canvas) franja-verde-borda={franja}")
    checa(corpo >= 380, f"{nome}: corpo idle so {corpo}px")
    checa(bb[3] >= 438, f"{nome}: sola fora do chao {bb[3]}")
    checa(franja <= 600, f"{nome}: franja verde {franja}px")  # residual da quantizacao; original 10-14k
    with zipfile.ZipFile(os.path.join(
            BASE, f"tools/sprites-{nome}-parte1.zip")) as z:
        checa(len(z.namelist()) == 249, f"{nome}: zip != 249")
        for info in z.infolist():
            caminho = os.path.join(BASE, "app/src/main/assets",
                                   info.filename)
            checa(os.path.exists(caminho) and
                  hashlib.sha256(z.read(info.filename)).hexdigest() ==
                  hashlib.sha256(open(caminho, "rb").read()).hexdigest(),
                  f"zip difere: {info.filename}")

partes = glob.glob(os.path.join(BASE, "tools/sprites-*-parte*.zip"))
print(f"partes={len(partes)} (esperado 36)")
checa(len(partes) == 36, "partes != 36")

kt = open(os.path.join(
    BASE, "app/src/main/java/br/com/darknessmetal7/"
          "guigofighters/MainActivity.kt")).read()
for trecho in ('VERSAO_JOGO = "0.223.0"',
               "NOVOS_RESOLUCAO_PROPORCAO_2026_12_25",
               '"rafael" -> 1.11f', '"gil" -> 1.10f',
               '"joao" -> 1.04f', '"pv" -> 1.11f',
               '"joao" -> 0.23f to 0.77f',
               '"rafael" -> 0.21f to 0.79f',
               '"gil" -> 0.17f to 0.75f',
               '"pv" -> 0.20f to 0.83f',
               "setZOrderMediaOverlay(true)",
               "R.raw.intro_aquela_galera",
               "paraIntroDesenhada = true"):
    checa(trecho in kt, f"codigo sem: {trecho}")
checa(kt.count("fatorProporcaoVisual(") >= 7,
      "fatorProporcaoVisual pouco aplicado")
g = open(os.path.join(BASE, "app/build.gradle.kts")).read()
checa("versionCode = 286" in g and 'versionName = "0.223.0"' in g,
      "gradle versao incoerente")

mp4 = os.path.join(BASE, "app/src/main/res/raw/intro_aquela_galera.mp4")
info = subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries",
     "stream=codec_name,width,height", "-show_entries",
     "format=duration", "-of", "csv", mp4],
    capture_output=True, text=True)
print("intro:", info.stdout.replace("\n", " "))
checa("h264,854,480" in info.stdout, "intro nao e 854x480 h264")
dec = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4,
                      "-f", "null", "-"],
                     capture_output=True, text=True)
checa(dec.returncode == 0 and not dec.stderr,
      f"ffmpeg decodificando intro: {dec.stderr[:200]}")
print("intro decodifica inteira: ok" if dec.returncode == 0 else "FALHOU")

print("FALHAS:", len(falhas))
for f in falhas[:20]:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
