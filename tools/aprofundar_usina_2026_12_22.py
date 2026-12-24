#!/usr/bin/env python3
"""Aprofunda a arte da Usina do Metal (mobile, 2026-12-22):
a partir do bar.png anterior (backup), escurece sombras,
poe letreiro neon proprio "USINA DO METAL", cabos/luzes
penduradas, reflexo roxo/quente no piso, grao e vinheta.
Nenhum asset do video de referencia e copiado; e a nossa
usina com a pegada de luz/profundidade do video."""
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

BASE = Path(__file__).resolve().parent
orig = Image.open(BASE / "backup-visual-video2-2026-12-22/bar.png.antes").convert("RGB")
S = 2
img = orig.resize((960 * S, 540 * S), Image.LANCZOS)
random.seed(20261222)

# curva de sombra: escurece o escuro, segura o brilho quente
lut = []
for i in range(256):
    t = i / 255
    lut.append(int(255 * (t ** 1.28) * 0.96))
img = img.point(lut * 3)
img = ImageEnhance.Color(img).enhance(1.08)

d = ImageDraw.Draw(img, "RGBA")
def rect(x, y, x2, y2, c): d.rectangle([x*S, y*S, x2*S, y2*S], fill=c)
def line(p, c, w=1): d.line([(x*S, y*S) for x, y in p], fill=c, width=max(1, int(w*S)))
def ell(x, y, x2, y2, c): d.ellipse([x*S, y*S, x2*S, y2*S], fill=c)

# faixa de sombra do mezanino (profundidade no miolo)
for i in range(46):
    a = int(70 * (1 - i / 46))
    rect(0, 238 + i, 960, 239 + i, (6, 2, 14, a))
rect(0, 392, 960, 452, (8, 3, 16, 96))

# cabos pendurados com lampadas quentes (silhueta + brilho)
glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for cx, comp in [(150, 86), (330, 64), (640, 72), (822, 92)]:
    line([(cx, 40), (cx + 6, 40 + comp)], (10, 5, 20, 230), 2.5)
    gd.ellipse([(cx-46)*S, (34+comp)*S, (cx+58)*S, (86+comp)*S],
               fill=(255, 176, 92, 66))
    ell(cx - 13, 40 + comp, cx + 19, 56 + comp, (16, 9, 28, 255))
    ell(cx - 5, 52 + comp, cx + 11, 64 + comp, (255, 214, 150, 255))
img = Image.alpha_composite(img.convert("RGBA"),
                            glow.filter(ImageFilter.GaussianBlur(18 * S)))
d = ImageDraw.Draw(img, "RGBA")

# letreiro neon proprio no alto do miolo
fonte = ImageFont.truetype(
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44 * S)
texto = "USINA DO METAL"
neon = Image.new("RGBA", img.size, (0, 0, 0, 0))
nd = ImageDraw.Draw(neon)
caixa = nd.textbbox((0, 0), texto, font=fonte, stroke_width=2 * S)
tw = (caixa[2] - caixa[0]) / S
x0 = (960 - tw) / 2
for raio, alfa in [(26, 120), (14, 150), (6, 200)]:
    camada = Image.new("RGBA", img.size, (0, 0, 0, 0))
    cd = ImageDraw.Draw(camada)
    cd.text((x0 * S, 84 * S), texto, font=fonte,
            fill=(196, 92, 255, alfa), stroke_width=2 * S,
            stroke_fill=(196, 92, 255, alfa))
    neon = Image.alpha_composite(
        neon, camada.filter(ImageFilter.GaussianBlur(raio)))
nd = ImageDraw.Draw(neon)
nd.text((x0 * S, 84 * S), texto, font=fonte,
        fill=(42, 14, 74, 255), stroke_width=2 * S,
        stroke_fill=(232, 176, 255, 255))
# raiozinho neon sob o letreiro (desenho nosso)
pts = [(x0 + 18, 148), (x0 + 150, 142), (x0 + 128, 154),
       (x0 + 300, 144), (x0 + tw - 18, 150)]
nd.line([(x*S, y*S) for x, y in pts], fill=(216, 140, 255, 220),
        width=4 * S, joint="curve")
img = Image.alpha_composite(img, neon)
d = ImageDraw.Draw(img, "RGBA")

# maquinas/correntes em silhueta nas laterais (profundidade)
for cx in (262, 700):
    for k in range(9):
        ell(cx - 4, 96 + k * 13, cx + 4, 106 + k * 13, (20, 12, 34, 220))
    line([(cx, 214), (cx - 12, 238)], (20, 12, 34, 255), 5)
    line([(cx, 214), (cx + 12, 238)], (20, 12, 34, 255), 5)

# piso: tabuas/metal em perspectiva + reflexos verticais
for i in range(15):
    x = i * 72 - 60
    line([(x + 90, 452), (x - 40, 540)], (0, 0, 0, 64), 2)
for y, a in [(470, 70), (492, 52), (518, 36)]:
    rect(0, y, 960, y + 2, (0, 0, 0, a))
reflexo = Image.new("RGBA", img.size, (0, 0, 0, 0))
rd = ImageDraw.Draw(reflexo)
for cx, cor, larg in [(480, (196, 92, 255), 150), (180, (255, 176, 92), 54),
                      (330, (255, 196, 120), 40), (650, (255, 176, 92), 44),
                      (820, (196, 92, 255), 52)]:
    for k in range(9):
        y = 456 + k * 9
        w = larg * (1 - k * 0.07)
        trem = random.uniform(-7, 7)
        rd.rectangle([(cx - w/2 + trem)*S, y*S, (cx + w/2 + trem)*S,
                      (y + 4)*S], fill=cor + (int(64 * (1 - k / 10)),))
img = Image.alpha_composite(
    img, reflexo.filter(ImageFilter.GaussianBlur(3 * S)))
d = ImageDraw.Draw(img, "RGBA")

# vinheta + grao fino (tira o aspecto chapado/vetorial)
vin = Image.new("L", img.size, 0)
vd = ImageDraw.Draw(vin)
vd.ellipse([-260*S, -190*S, 1220*S, 700*S], fill=255)
vin = vin.filter(ImageFilter.GaussianBlur(90 * S))
escuro = Image.new("RGBA", img.size, (3, 1, 9, 255))
img = Image.composite(img, escuro, vin)
grao = Image.effect_noise(img.size, 14).convert("L")
img = Image.blend(img.convert("RGB"),
                  Image.merge("RGB", (grao, grao, grao)), 0.045)

saida = BASE.parent / "app/src/main/assets/cenarios/bar.png"
final = img.resize((960, 540), Image.LANCZOS)
# 256 cores com dither: leve no APK, visual igual
final.quantize(colors=256, method=Image.MEDIANCUT,
               dither=Image.FLOYDSTEINBERG).save(saida, optimize=True)
print("OK usina aprofundada ->", saida)
