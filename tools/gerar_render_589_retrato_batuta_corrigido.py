#!/usr/bin/env python3
"""Render-espelho 589: retrato do Batuta corrigido.

Mesma cena do 588, com o retrato do lado direito espelhado
para encarar o centro da tela, igual ao HUD do jogo. Nao e
captura de aparelho.
"""
from pathlib import Path
import math
import random

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
SPR = RAIZ / "app/src/main/assets/sprites"
SAIDA = RAIZ / "renders/589-retrato-batuta-corrigido.png"
W, H, CHAO = 960, 540, 474
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fonte(tam, negrito=True):
    return ImageFont.truetype(FB if negrito else FR, tam)


def texto(d, xy, s, tam, cor, ancora="mm", contorno=(0, 0, 0), largura=3):
    d.text(xy, s, font=fonte(tam), fill=cor, anchor=ancora,
           stroke_width=largura, stroke_fill=contorno)


# fundo aprovado com a nova cor viva roxa/neon
bg = Image.open(RAIZ / "app/src/main/assets/cenarios/bar.png").convert("RGB")
bg = bg.resize((1075, 605), Image.LANCZOS).crop((58, 38, 58 + W, 38 + H))
bg = ImageEnhance.Color(bg).enhance(1.14)
r, g, b = bg.split()
bg = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 0.97) + 7)),
                         g.point(lambda v: int(v * 0.93)),
                         b.point(lambda v: min(255, int(v * 1.10) + 15))))
img = bg.convert("RGBA")
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
# veu central + faixa do HUD
for i in range(60):
    a = int(52 * (1 - i / 60))
    d.ellipse([480 - 470 + i * 6, 300 - 470 + i * 6,
               480 + 470 - i * 6, 300 + 470 - i * 6], fill=(5, 3, 14, a // 8))
for y in range(128):
    d.line([(0, y), (W, y)], fill=(4, 2, 12, int(150 * (1 - y / 150))))
img.alpha_composite(ov)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov, "RGBA")

d.rectangle([0, 0, W, H], fill=(124, 42, 205, 30))
for lado, cor in [(0, (168, 85, 247)), (1, (236, 72, 180))]:
    for k in range(5):
        larg = 150 - k * 26
        x0 = 0 if lado == 0 else W - larg
        d.rectangle([x0, 0, x0 + larg, H], fill=cor + (16 - k * 3,))
# tubos de neon roxo/magenta + reflexo no piso
for x, cor in [(46, (168, 85, 247)), (W - 46, (236, 72, 180))]:
    for larg, a in [(26, 34), (18, 52), (10, 80)]:
        d.rounded_rectangle([x - larg / 2, 96, x + larg / 2, CHAO - 18],
                            larg / 2, fill=cor + (a,))
    d.rounded_rectangle([x - 2.5, 104, x + 2.5, CHAO - 26], 2,
                        fill=(245, 240, 255, 215))
    for k in range(4):
        d.ellipse([x - 13 + k * 2, CHAO + 8 + k * 13,
                   x + 13 - k * 2, CHAO + 20 + k * 13],
                  fill=cor + (52 - k * 12,))
# luminarias quentes com cone
for i in range(3):
    x = 240 + i * 240
    d.line([(x, 0), (x, 66)], fill=(20, 14, 30, 170), width=3)
    d.polygon([(x - 30, 92), (x + 30, 92), (x + 92, CHAO - 60),
               (x - 92, CHAO - 60)], fill=(255, 205, 130, 20))
    d.polygon([(x - 24, 92), (x + 24, 92), (x + 12, 64), (x - 12, 64)],
              fill=(38, 28, 52, 255))
    d.ellipse([x - 17, 77, x + 17, 111], fill=(255, 205, 130, 60))
    d.ellipse([x - 7, 87, x + 7, 101], fill=(255, 224, 160, 235))
# filete neon do piso + moldura de primeiro plano
d.rectangle([0, CHAO + 13, W, CHAO + 16], fill=(168, 85, 247, 120))
d.rectangle([0, CHAO + 16, W, CHAO + 24], fill=(236, 72, 180, 46))
for x0, cor in [(0, (168, 85, 247)), (W - 26, (236, 72, 180))]:
    d.rectangle([x0, 0, x0 + 26, H], fill=(6, 3, 14, 168))
    xe = 26 if x0 == 0 else W - 29
    d.rectangle([xe, 0, xe + 3, H], fill=cor + (95,))


def lutador(pasta, pose, cx, altura, virado=1, alfa=255):
    sp = Image.open(SPR / pasta / "skin1" / f"{pose}.png").convert("RGBA")
    larg = int(altura * sp.width / sp.height)
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if virado < 0:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if alfa < 255:
        sp.putalpha(sp.getchannel("A").point(lambda v: v * alfa // 255))
    # sombra de contato
    sombra = Image.new("RGBA", (220, 40), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).ellipse([0, 0, 220, 40], fill=(0, 0, 0, 165))
    img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(7)),
                        (cx - 110, CHAO - 14))
    img.alpha_composite(sp, (cx - larg // 2, CHAO - altura))
    return cx, larg


img.alpha_composite(ov)
# Batuta apanhando (direita, virado pra esquerda) e Darkness na garra
lutador("rodolpho", "hit", 660, 348, virado=-1)
lutador("guigo", "d_garra", 365, 356, virado=1)
d = ImageDraw.Draw(img, "RGBA")
# faiscas do impacto entre os dois
random.seed(588)
for _ in range(26):
    ang = random.uniform(0, 6.283)
    dist = random.uniform(18, 92)
    x0, y0 = 545, 268
    x1, y1 = x0 + math.cos(ang) * dist, y0 + math.sin(ang) * dist * 0.72
    cor = random.choice([(250, 204, 21), (255, 255, 255), (168, 85, 247)])
    d.line([(x0, y0), (x1, y1)], fill=cor + (230,), width=3)
d.ellipse([528, 251, 562, 285], fill=(255, 240, 200, 235))

# HUD: barras inclinadas com dano fantasma, retratos, nomes, timer
def barra(x0, frac, fantasma, esquerda):
    incl = 24
    pts = ([(x0, 16), (x0 + 400, 16), (x0 + 400 - incl, 56), (x0, 56)]
           if esquerda else
           [(x0 + incl, 16), (x0 + 400, 16), (x0 + 400, 56), (x0, 56)])
    d.polygon([(x, y + 4) for x, y in pts], fill=(0, 0, 0, 160))
    d.polygon(pts, fill=(38, 40, 52, 255), outline=(210, 216, 232, 255), width=3)
    d.polygon(pts, fill=(74, 12, 18, 255))
    fx = x0 + 400 * frac if esquerda else x0 + 400 * (1 - frac)
    gx = x0 + 400 * fantasma if esquerda else x0 + 400 * (1 - fantasma)
    d.rectangle([min(fx, gx), 16, max(fx, gx), 56], fill=(250, 240, 200, 255))
    d.rectangle([x0 if esquerda else fx, 16,
                 fx if esquerda else x0 + 400, 56], fill=(52, 220, 110, 255))
    d.rectangle([x0 if esquerda else fx, 16,
                 fx if esquerda else x0 + 400, 23], fill=(255, 255, 255, 80))
    d.polygon(pts, outline=(210, 216, 232, 255), width=3)


barra(28, 0.86, 0.86, True)
barra(532, 0.57, 0.72, False)
for pasta, x, cor in [("guigo", 24, (250, 204, 21)),
                      ("rodolpho", 856, (248, 113, 113))]:
    sp = Image.open(SPR / pasta / "skin1" / "idle.png").convert("RGBA")
    rosto = sp.crop((int(sp.width * 0.28), 0, int(sp.width * 0.78),
                      int(sp.height * 0.34))).resize((80, 80), Image.LANCZOS)
    # Lado direito espelha: retrato encarando o centro, igual
    # ao desenharRetrato do jogo (o 588 esqueceu este espelho).
    if x > W // 2:
        rosto = rosto.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(rosto, (x, 62))
    d.rectangle([x, 62, x + 80, 142], outline=cor + (255,), width=3)
texto(d, (114, 100), "DARKNESS", 30, (255, 255, 255), ancora="lm")
texto(d, (846, 100), "BATUTA", 30, (255, 255, 255), ancora="rm")
texto(d, (114, 124), "ARCADE 1/3", 16, (250, 204, 21), ancora="lm")
d.rounded_rectangle([436, 8, 524, 82], 10, fill=(8, 6, 20, 238),
                    outline=(250, 204, 21, 255), width=3)
texto(d, (480, 47), "44", 50, (255, 255, 255))
d.rounded_rectangle([456, 104, 504, 140], 10, fill=(20, 10, 38, 180),
                    outline=(139, 92, 246, 255), width=2)
texto(d, (480, 123), "II", 24, (255, 255, 255))

# combo grande inclinado em pt-BR
combo = Image.new("RGBA", (420, 130), (0, 0, 0, 0))
dc = ImageDraw.Draw(combo)
dc.text((210, 24), "COMBINAÇÃO DE", font=fonte(30), fill=(255, 255, 255),
        anchor="mm", stroke_width=4, stroke_fill=(120, 40, 0))
dc.text((210, 78), "5 GOLPES!", font=fonte(56), fill=(250, 204, 21),
        anchor="mm", stroke_width=5, stroke_fill=(153, 27, 27))
combo = combo.transform(combo.size, Image.AFFINE, (1, 0.16, -20, 0, 1, 0),
                        resample=Image.BICUBIC)
img.alpha_composite(combo, (2, 136))
d = ImageDraw.Draw(img, "RGBA")

ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(ov, "RGBA")
# energia embaixo + controles translucidos
for x0, frac, esquerda in [(36, 0.72, True), (644, 0.38, False)]:
    d.rounded_rectangle([x0, 492, x0 + 280, 516], 6,
                        fill=(10, 8, 28, 215), outline=(160, 170, 200, 255),
                        width=2)
    larg = int(272 * frac)
    xe = x0 + 4 if esquerda else x0 + 276 - larg
    d.rounded_rectangle([xe, 496, xe + larg, 512], 4, fill=(56, 150, 248, 255))
texto(d, (36, 486), "ENERGIA", 13, (190, 220, 255), ancora="lm")
texto(d, (924, 486), "ENERGIA", 13, (190, 220, 255), ancora="rm")
for cx, cy, rot in [(70, 392, "▲"), (70, 446, "▼"), (42, 419, "◀"),
                    (98, 419, "▶")]:
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24],
              fill=(30, 16, 60, 150), outline=(168, 85, 247, 200), width=2)
    texto(d, (cx, cy), rot, 20, (230, 220, 255), largura=1)
for cx, cy, rot, cor in [(782, 438, "SOCO", (248, 113, 113)),
                         (838, 426, "CHUTE", (56, 189, 248)),
                         (888, 438, "ESPECIAL", (250, 204, 21)),
                         (892, 392, "TAUNT", (200, 180, 230))]:
    d.ellipse([cx - 27, cy - 27, cx + 27, cy + 27],
              fill=(16, 10, 34, 150), outline=cor + (220,), width=3)
    texto(d, (cx, cy + 34), rot, 12, cor, largura=2)
texto(d, (948, 532), "USINA DO METAL", 11, (255, 255, 255, 150),
      ancora="rm", largura=1)
texto(d, (480, 532), "render-espelho — não é captura de aparelho", 12,
      (216, 180, 254, 190), largura=1)

img.alpha_composite(ov)
img.convert("RGB").save(SAIDA)
print(SAIDA, img.size)
