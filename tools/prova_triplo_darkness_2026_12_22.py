#!/usr/bin/env python3
"""Prova host 0.171.0 (triplo Darkness andar/correr).

GIF antes (0.170.0, chave+morph) x depois (0.171.0, chave+
t33+t67) expandido por tick dos clips reais + folha dos 18+18
slots. ROTULADO: sequencia de sprites montada no host, NAO e
captura do jogo nem de aparelho. Saida em tools/provas-0.171.0/
"""
import os
import re

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-triplo-"
                   "darkness-2026-12-22.kt.bak")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")
OUT = os.path.join(RAIZ, "tools/provas-0.171.0")
os.makedirs(OUT, exist_ok=True)
ROTULO = "PROVA HOST - sprites, NAO e captura do jogo"


def fonte(tam):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(p, tam) if os.path.exists(p) \
        else ImageFont.load_default()


def clip_poses(src, nome):
    m = re.search(r'ClipAnim\("' + re.escape(nome) +
                  r'",\s*listOf\(', src)
    i = m.end()
    nivel = 1
    j = i
    while j < len(src) and nivel:
        nivel += (src[j] == "(") - (src[j] == ")")
        j += 1
    return [(p, int(t)) for p, t in re.findall(
        r'QuadroAnim\("([^"]+)",\s*(\d+)', src[i:j - 1])]


_cache = {}


def sprite(pose, altura=280):
    if (pose, altura) not in _cache:
        im = Image.open(os.path.join(SKIN, pose + ".png")) \
            .convert("RGBA")
        w = max(1, round(im.width * altura / im.height))
        _cache[(pose, altura)] = im.resize((w, altura), Image.LANCZOS)
    return _cache[(pose, altura)]


def por_tick(quadros):
    return [pose for pose, ticks in quadros for _ in range(ticks)]


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()

for clip, titulo in (("andarDarkness", "ANDAR"),
                     ("correrDarkness", "CORRER")):
    antes = por_tick(clip_poses(velho, clip))
    depois = por_tick(clip_poses(novo, clip))
    assert len(antes) == len(depois), (clip, len(antes), len(depois))
    frames = []
    for tick, (a, d) in enumerate(zip(antes, depois)):
        img = Image.new("RGB", (720, 380), (24, 18, 36))
        dr = ImageDraw.Draw(img)
        dr.rectangle([0, 0, 720, 34], fill=(120, 20, 20))
        dr.text((10, 8), ROTULO, font=fonte(17), fill="white")
        dr.text((10, 42), f"ANTES 0.170.0 (12 slots) {titulo}",
                font=fonte(16), fill=(200, 200, 220))
        dr.text((370, 42), f"DEPOIS 0.171.0 triplo (18) {titulo}",
                font=fonte(16), fill=(160, 255, 190))
        dr.text((10, 352), f"tick {tick + 1}/{len(antes)}  {a}",
                font=fonte(14), fill=(180, 180, 200))
        dr.text((370, 352), d, font=fonte(14),
                fill=(180, 255, 200))
        for pose, cx in ((a, 180), (d, 540)):
            sp = sprite(pose)
            img.paste(sp, (cx - sp.width // 2, 350 - sp.height), sp)
        frames.append(img)
    caminho = os.path.join(OUT, f"triplo-{clip}-antes-depois.gif")
    frames[0].save(caminho, save_all=True,
                   append_images=frames[1:], duration=1000 // 30,
                   loop=0)
    print(caminho, len(frames), "ticks")

# folha dos 36 slots novos, rotulada
folha = Image.new("RGB", (9 * 126, 2 * 270 + 40), (24, 18, 36))
dr = ImageDraw.Draw(folha)
dr.rectangle([0, 0, folha.width, 36], fill=(120, 20, 20))
dr.text((10, 8), ROTULO + " - 0.171.0 andar/correr triplo",
        font=fonte(18), fill="white")
for linha, clip in enumerate(("andarDarkness", "correrDarkness")):
    for i, (pose, ticks) in enumerate(clip_poses(novo, clip)):
        x = (i % 6) * 190
        y = 40 + linha * 270 + (i // 6) * 0
        # 18 slots em 6 colunas x 3 fileiras por clip nao cabe:
        # usa grade 9x2 por clip
        x = (i % 9) * 126
        y = 40 + linha * 270 + (i // 9) * 135
        sp = sprite(pose, altura=112)
        folha.paste(sp, (x + 63 - sp.width // 2, y + 118 - sp.height),
                    sp)
        dr.text((x + 2, y + 120), f"{pose[2:] if pose.startswith(chr(116)+chr(95)) else pose} x{ticks}",
                font=fonte(9), fill=(220, 220, 235))
caminho = os.path.join(OUT, "triplo-darkness-folha-36-slots.png")
folha.save(caminho)
print(caminho)
