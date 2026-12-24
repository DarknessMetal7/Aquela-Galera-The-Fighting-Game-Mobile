#!/usr/bin/env python3
"""Renders-espelho 0.26.0 (NAO e captura de aparelho): Batuta no
tamanho do Mushi e menos musculoso (Guigo 2026-12-17).
Espelha MainActivity 0.26.0: ALTURA 348, CHAO 474, Batuta
alturaEscala 1,06 (= Mushi, era 1,20) e largura do sprite x0,88."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, A, CHAO, ALTURA, RAIZ

ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
LARG = {'rodolpho': 0.88}  # Batuta menos musculoso
NOME = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA', 'nuscas': 'NUSCAS',
        'piu': 'PIU', 'mushi': 'MUSHI', 'alex': 'ALEX'}
FATOR = {'idle': 1.0, 'soco': 0.92, 'bloquear': 0.97, 'hit2': 0.94}
random.seed(26)

def spr(ch, pose, skin=1, flip=False, esc_extra=1.0):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0) * esc_extra)
    w = round(im.width * h / im.height * LARG.get(ch, 1.0))
    im = im.resize((w, h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def fundo(nome='bar', veil=0.36):
    im = Image.open(f'{A}/cenarios/{nome}.png').convert('RGB').resize((960, 540), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.1))
    im = Image.blend(im, Image.new('RGB', (960, 540), (8, 4, 18)), veil).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, CHAO, 960, 540], fill=(16, 9, 28, 238))
    d.line([0, CHAO, 960, CHAO], fill=(150, 90, 220, 160), width=2)
    return im

def sombra(im, cx, larg=88, alfa=150):
    w, h = larg * 2, 30
    mask = Image.new('L', (w, h), 0); px = mask.load()
    for yy in range(h):
        for xx in range(w):
            dx = (xx - w / 2) / (w / 2); dy = (yy - h / 2) / (h / 2)
            px[xx, yy] = int(alfa * max(0.0, 1 - math.hypot(dx, dy)) ** 1.6)
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255)); preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 12))

def por(im, ch, pose, cx, flip=False, esc_extra=1.0):
    s = spr(ch, pose, flip=flip, esc_extra=esc_extra)
    x, y = int(cx - s.width / 2), int(CHAO - s.height)
    im.alpha_composite(s, (x, y))
    return s, x, y

def borda(s, x, y, y0, y1, lado):
    a = s.getchannel('A'); melhor = None
    for yy in range(max(0, y0 - y), min(s.height, y1 - y)):
        for xx in range(s.width):
            if a.getpixel((xx, yy)) > 40:
                v = x + xx
                if melhor is None or (v > melhor if lado == 'dir' else v < melhor):
                    melhor = v
    return melhor

def impacto(d, x, y, cor=(250, 204, 21), forca=1.0):
    r = 42 * forca
    d.ellipse([x - r, y - r * 0.78, x + r, y + r * 0.78], outline=cor + (105,), width=2)
    for i in range(13):
        ang = random.uniform(-0.95, 0.72); dist = random.uniform(22, 84) * forca
        px = x + math.cos(ang) * dist; py = y + math.sin(ang) * dist + dist * dist * 0.0016
        comp = random.uniform(9, 20) * forca; larg = random.uniform(3, 7) * forca
        ux, uy = math.cos(ang), math.sin(ang) + 0.35
        n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
        c = (255, 255, 255, 235) if i % 4 == 0 else cor + (230,)
        d.polygon([(px + ux * comp, py + uy * comp), (px - uy * larg, py + ux * larg),
                   (px + uy * larg, py - ux * larg)], fill=c)
    esc = 21 * forca
    d.polygon([(x + esc * 1.55, y), (x + esc * 0.25, y - esc * 0.42),
               (x - esc * 0.95, y), (x + esc * 0.25, y + esc * 0.42)],
              fill=(255, 255, 255, 250))
    d.polygon([(x + esc * 1.05, y), (x, y - esc * 0.20),
               (x - esc * 0.55, y), (x, y + esc * 0.20)], fill=cor + (235,))

def rodape(d, txt):
    d.text((24, 512), txt, font=fonte(16), fill=(220, 200, 255))

out = os.path.join(RAIZ, 'renders')

# ---- 89: elenco dos seis (mesma cena do 86, Batuta = Mushi)
im = fundo('bar', 0.44); d = ImageDraw.Draw(im, 'RGBA')
d.text((480, 34), 'AQUELA GALERA', font=fonte(38), fill=(255, 255, 255), anchor='mm')
for i, ch in enumerate(['piu', 'nuscas', 'guigo', 'rodolpho', 'mushi', 'alex']):
    cx = 95 + i * 154
    sombra(im, cx, 74, 135)
    por(im, ch, 'idle', cx, flip=(i >= 3), esc_extra=0.80)
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((cx, 492), NOME[ch], font=fonte(17), fill=(255, 255, 255), anchor='mm')
rodape(d, 'ESPELHO 0.26.0 - elenco: Batuta no tamanho do Mushi, menos musculoso')
im.convert('RGB').save(f'{out}/89-elenco-batuta-tamanho-mushi.png')
print('89 ok')

# ---- 90: Batuta x Mushi frente a frente, mesma altura (guia no topo)
im = fundo('bar', 0.36)
sombra(im, 330, 92); sombra(im, 630, 94)
bt, bx, by = por(im, 'rodolpho', 'idle', 330)
mu, mx, my = por(im, 'mushi', 'idle', 630, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
topo = min(by, my)
for x in range(180, 790, 26):  # linha guia tracejada na altura da cabeca
    d.line([x, topo, x + 15, topo], fill=(250, 204, 21, 200), width=3)
hud(d, 'BATUTA', 'MUSHI')
rodape(d, 'ESPELHO 0.26.0 - Batuta e Mushi na mesma altura, Batuta menos musculoso')
im.convert('RGB').save(f'{out}/90-batuta-mushi-mesma-altura.png')
print('90 alturas batuta', bt.height, 'mushi', mu.height,
      'larguras', bt.width, mu.width)

# ---- 91: luta Batuta soco encostando na guarda do Mushi
bt, bx, by = spr('rodolpho', 'soco'), None, None
punho_rel = borda(bt, 0, CHAO - bt.height, 205, 255, 'dir')
mu = spr('mushi', 'bloquear', flip=True)
guarda_rel = borda(mu, 0, CHAO - mu.height, 195, 265, 'esq')
# centros: punho encosta na guarda
cx_b = 330
cx_m = cx_b + (punho_rel - bt.width / 2) - (guarda_rel - mu.width / 2) + 6
im = fundo('bar', 0.36)
sombra(im, cx_b, 90); sombra(im, cx_m, 92)
por(im, 'rodolpho', 'soco', cx_b)
por(im, 'mushi', 'bloquear', cx_m, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, cx_b + punho_rel - bt.width / 2 - 2, 202, forca=1.05)
hud(d, 'BATUTA', 'MUSHI')
rodape(d, 'ESPELHO 0.26.0 - luta: Batuta novo tamanho, impacto no contato')
im.convert('RGB').save(f'{out}/91-luta-batuta-mushi.png')
print('91 cx_mushi', round(cx_m))
print('renders 89-91 ok')
