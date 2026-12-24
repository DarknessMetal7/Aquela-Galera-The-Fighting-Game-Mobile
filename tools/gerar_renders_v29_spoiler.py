#!/usr/bin/env python3
"""Spoiler novo 105 (render-espelho, nao captura): chefao Assombrado
copiando o estilo do Alex (SOCAO) contra o Darkness bloqueando.
Assets reais 0.27.0; silhueta escura + aura vermelha = desenho do
Assombrado no motor; impacto no contato punho x guarda."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, A, CHAO, ALTURA, RAIZ

random.seed(29)
ESC = {'guigo': 1.02, 'alex': 1.04}
FATOR = {'bloquear': 0.97, 'soco': 0.92}

def spr(ch, pose, flip=False):
    im = Image.open(f'{A}/sprites/{ch}/skin1/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR[pose])
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def fundo():
    im = Image.open(f'{A}/cenarios/bar.png').convert('RGB').resize((960, 540), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.1))
    im = Image.blend(im, Image.new('RGB', (960, 540), (8, 4, 18)), 0.42).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, CHAO, 960, 540], fill=(16, 9, 28, 238))
    d.line([0, CHAO, 960, CHAO], fill=(220, 60, 80, 180), width=2)
    return im

def sombra(im, cx, larg=92, alfa=160):
    w, h = larg * 2, 30
    mask = Image.new('L', (w, h), 0); px = mask.load()
    for yy in range(h):
        for xx in range(w):
            dx = (xx - w / 2) / (w / 2); dy = (yy - h / 2) / (h / 2)
            px[xx, yy] = int(alfa * max(0.0, 1 - math.hypot(dx, dy)) ** 1.6)
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255)); preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 12))

def silhueta(s, cor=(12, 6, 22)):
    out = Image.new('RGBA', s.size, cor + (255,))
    out.putalpha(s.getchannel('A'))
    return out

def aura(im, s, x, y, cor=(220, 38, 60)):
    sil = silhueta(s, cor)
    for dx, dy in [(-4,0),(4,0),(0,-4),(0,4),(-3,-3),(3,-3),(-3,3),(3,3)]:
        copia = sil.copy()
        a = copia.getchannel('A').point(lambda v: int(v * 0.55))
        copia.putalpha(a)
        im.alpha_composite(copia, (x + dx, y + dy))

def borda(s, x, y, y0, y1, lado):
    a = s.getchannel('A'); melhor = None
    for yy in range(max(0, y0 - y), min(s.height, y1 - y)):
        for xx in range(s.width):
            if a.getpixel((xx, yy)) > 40:
                v = x + xx
                if melhor is None or (v > melhor if lado == 'dir' else v < melhor):
                    melhor = v
    return melhor

def impacto(d, x, y, cor=(248, 113, 113), forca=1.0, dir=-1):
    r = 44 * forca
    d.ellipse([x - r, y - r * 0.78, x + r, y + r * 0.78], outline=cor + (110,), width=2)
    for i in range(13):
        ang = random.uniform(-0.95, 0.72)
        dist = random.uniform(22, 86) * forca
        px = x + dir * math.cos(ang) * dist
        py = y + math.sin(ang) * dist + dist * dist * 0.0016
        comp = random.uniform(9, 20) * forca; larg = random.uniform(3, 7) * forca
        ux, uy = dir * math.cos(ang), math.sin(ang) + 0.35
        n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
        c = (255, 255, 255, 235) if i % 4 == 0 else cor + (230,)
        d.polygon([(px + ux*comp, py + uy*comp), (px - uy*larg, py + ux*larg),
                   (px + uy*larg, py - ux*larg)], fill=c)
    esc = 22 * forca
    d.polygon([(x + dir*esc*1.55, y), (x + dir*esc*0.25, y - esc*0.42),
               (x - dir*esc*0.95, y), (x + dir*esc*0.25, y + esc*0.42)], fill=(255,255,255,250))
    d.polygon([(x + dir*esc*1.05, y), (x, y - esc*0.20),
               (x - dir*esc*0.55, y), (x, y + esc*0.20)], fill=cor + (235,))

im = fundo()
sombra(im, 402, 92); sombra(im, 588, 100)
# Darkness bloqueando (esquerda, virado pro chefao)
dk = spr('guigo', 'bloquear')
dkx, dky = int(402 - dk.width/2), CHAO - dk.height
# Assombrado = silhueta do Alex no SOCAO (direita, virado pro Darkness)
al = spr('alex', 'soco', flip=True)
alx, aly = int(588 - al.width/2), CHAO - al.height
aura(im, al, alx, aly)
im.alpha_composite(silhueta(al), (alx, aly))
im.alpha_composite(dk, (dkx, dky))
d = ImageDraw.Draw(im, 'RGBA')
# impacto no contato: borda direita da guarda x punho (borda esq. do soco)
guarda = borda(dk, dkx, dky, 165, 235, 'dir')
punho = borda(al, alx, aly, 165, 235, 'esq')
print('guarda', guarda, 'punho', punho, 'dk', dk.size, 'al', al.size)
cx = int((guarda + punho) / 2)
impacto(d, cx, 198, forca=1.05, dir=-1)
# olhos vermelhos do Assombrado (altura da cabeca da silhueta)
for ex in (0, 15):
    d.ellipse([560 + ex, aly + 38, 568 + ex, aly + 46], fill=(255, 40, 60, 255))
hud(d, 'DARKNESS', 'ASSOMBRADO')
d.rectangle([448, 12, 512, 56], fill=(10, 6, 20), outline=(250, 204, 21), width=2)
d.text((480, 34), '39', font=fonte(30), fill=(255,255,255), anchor='mm')
txt = 'ASSOMBRADO COPIA: ALEX!'
d.text((482, 114), txt, font=fonte(32), fill=(10,5,22), anchor='mm')
d.text((480, 112), txt, font=fonte(32), fill=(248, 113, 113), anchor='mm')
d.text((24, 512), 'ESPELHO 0.27.0 - chefao Assombrado copia o SOCAO do Alex; Darkness segura na guarda',
       font=fonte(16), fill=(220, 200, 255))
out = os.path.join(RAIZ, 'renders', '105-assombrado-copia-alex-socao.png')
im.convert('RGB').save(out)
print('105 ok', out)
