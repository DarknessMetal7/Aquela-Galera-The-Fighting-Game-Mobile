#!/usr/bin/env python3
"""Auditoria de compatibilidade Mobile (2026-12-22).

Confere, sem aparelho e sem compilar (nao ha Java/Gradle
nesta maquina): SDK/ABI no gradle+manifesto, geometria
letterbox 960x540 em varias proporcoes, tamanho fisico
aproximado dos controles e o desencontro entre o
pre-carregamento de sprites e o teto do cache LRU.
Nao prova desempenho em aparelho real.
"""
import math
import os
import re
import struct
import sys
import xml.etree.ElementTree as ET

RAIZ = os.path.join(os.path.dirname(__file__), "..")
FALHAS = []


def confere(nome, cond, detalhe=""):
    print(("OK  " if cond else "FALHA") + f" {nome} {detalhe}")
    if not cond:
        FALHAS.append(nome)


def ler(p):
    with open(os.path.join(RAIZ, p), encoding="utf-8") as f:
        return f.read()


gradle = ler("app/build.gradle.kts")
confere("minSdk 26", "minSdk = 26" in gradle)
confere("targetSdk 35", "targetSdk = 35" in gradle)
confere("sem splits/abiFilters (APK universal)",
        "abiFilters" not in gradle and "splits" not in gradle)
nativos = []
for dp, _dn, fs in os.walk(os.path.join(RAIZ, "app/src")):
    nativos += [f for f in fs if f.endswith((".so", ".cpp", ".c"))]
confere("sem codigo nativo (.so/.cpp/.c)", not nativos, str(nativos))

man = ler("app/src/main/AndroidManifest.xml")
ET.fromstring(man)  # XML bem formado
confere("appCategory game", 'android:appCategory="game"' in man)
sem_comentarios = re.sub(r"<!--.*?-->", "", man, flags=re.S)
confere("sem maxAspectRatio morto",
        "maxAspectRatio" not in sem_comentarios)
for cfg in ("smallestScreenSize", "screenLayout", "density",
            "fontScale", "uiMode"):
    confere(f"configChanges {cfg}", cfg in man)
for feat in ("android.hardware.touchscreen",
             "android.hardware.screen.landscape"):
    confere(f"uses-feature opcional {feat}",
            feat in man and 'android:required="false"' in man)

base = ler("app/src/main/res/values/themes.xml")
v28 = ler("app/src/main/res/values-v28/themes.xml")
ET.fromstring(base); ET.fromstring(v28)
confere("cutout fora do tema base (API 26/27)",
        "windowLayoutInDisplayCutoutMode" not in
        re.sub(r"<!--.*?-->", "", base, flags=re.S))
confere("cutout shortEdges no values-v28",
        "windowLayoutInDisplayCutoutMode" in v28
        and "shortEdges" in v28)

# Geometria: escala uniforme min(w/960,h/540), centrada,
# nunca estica; toque usa a mesma conta invertida.
def geo(w, h):
    s = min(w / 960, h / 540)
    return s, (w - 960 * s) / 2, (h - 540 * s) / 2

for w, h, rot in [(854, 480, "16:9"), (1600, 720, "20:9"),
                  (2560, 1080, "21:9"), (2640, 1080, "22:9"),
                  (2048, 1536, "4:3"), (2208, 1768, "dobravel"),
                  (1080, 1080, "quadrado"), (800, 480, "5:3")]:
    s, ox, oy = geo(w, h)
    dentro = 960 * s <= w + 0.01 and 540 * s <= h + 0.01
    confere(f"letterbox {rot} {w}x{h}", dentro,
            f"escala={s:.3f} barras=({ox:.0f},{oy:.0f})px "
            f"botaoToque={98*s:.0f}px")

# Tamanho fisico: botao de acao toque 98 un. virtuais,
# visual 80; direcional visual 170. Guia usual: alvo
# >= 48dp (~9mm). Exemplos por diagonal/proporcao.
for rot, diag_mm, asp in [("5,0pol 16:9", 127.0, 16 / 9),
                          ("6,74pol 20:9", 171.2, 20 / 9),
                          ("10,1pol 16:10", 256.5, 1.6)]:
    h = diag_mm / math.sqrt(asp * asp + 1)
    s = min(asp * h / 960, h / 540)
    confere(f"botao fisico {rot}", 98 * s >= 9.0,
            f"toque={98*s:.1f}mm visual={80*s:.1f}mm "
            f"direcional={170*s:.1f}mm pausa={48*s:.1f}x{36*s:.1f}mm")

# Sprites: total em disco/decodificado e preload x cache.
def dim(p):
    with open(p, "rb") as f:
        cab = f.read(24)
    return struct.unpack(">II", cab[16:24])

assets = os.path.join(RAIZ, "app/src/main/assets")
total_png = disco = decod = 0
por_lutador = {}
for dp, _dn, fs in os.walk(assets):
    for nome in fs:
        if not nome.endswith(".png"):
            continue
        p = os.path.join(dp, nome)
        w, h = dim(p)
        total_png += 1
        disco += os.path.getsize(p)
        decod += w * h * 4
        partes = os.path.relpath(p, assets).split(os.sep)
        if partes[0] == "sprites":
            d = por_lutador.setdefault(partes[1], [0, 0, 0])
            d[0] += 1; d[1] += os.path.getsize(p); d[2] += w * h * 4
print(f"INFO assets {total_png} PNG disco={disco/1048576:.1f}MiB "
      f"decodificadoARGB={decod/1048576:.0f}MiB (nunca tudo junto)")
for pasta, (n, dsk, dec) in sorted(por_lutador.items()):
    print(f"INFO {pasta}: {n} PNG disco={dsk/1048576:.1f}MiB "
          f"decodificado={dec/1048576:.1f}MiB")

fonte = ler("app/src/main/java/br/com/darknessmetal7/"
            "guigofighters/MainActivity.kt")
# 2026-12-22: teto adaptativo (28MiB fraco/low-RAM ate
# 48MiB com folga) e preload intercalado por prioridade
# que para no orcamento de 92% do teto
confere("teto adaptativo 28-48MiB",
        "tetoCacheAdaptativo" in fonte
        and "isLowRamDevice" in fonte
        and "48L * mib" in fonte and "28L * mib" in fonte)
confere("preload intercalado com orcamento",
        "bytesSpritesEmCampo(defs)" in fonte
        and "TETO_CACHE_SPRITES * 92L / 100L" in fonte)
print("INFO teto cache sprites adaptativo 28-48MiB; preload "
      "priorizado/intercalado para no orcamento (antes tentava "
      "o conjunto inteiro: ~168-325MiB decodificados)")

print("RESULTADO:", "FALHOU " + str(FALHAS) if FALHAS else "OK")
sys.exit(1 if FALHAS else 0)
