#!/usr/bin/env python3
"""Spoilers novos 106-109 (renders-espelho, NAO captura de aparelho):
cenas nunca mostradas do motor 0.27.0 com assets reais -- provocacao
do Piu (som de pato), vitoria do Darkness, escudo Overclock do Mushi
segurando a onda do Batuta e corrida frente a frente no treino.
Batuta tamanho do Mushi x0,88, magia chama/garra, sem raposa."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, A, CHAO, ALTURA, RAIZ

ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
LARG = {'rodolpho': 0.88}
FATOR = {'idle': 1.0, 'soco': 0.92, 'chute': 0.96, 'especial': 0.97,
         'taunt': 0.98, 'agachar': 0.72, 'pular': 0.82, 'hit': 0.94,
         'correr': 0.94, 'bloquear': 0.97, 'cair': 0.34, 'vitoria': 1.0}
random.seed(30)
out = os.path.join(RAIZ, 'renders')

def spr(ch, pose, skin=1, flip=False):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0))
    w = round(im.width * h / im.height * LARG.get(ch, 1.0))
    im = im.resize((w, h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def fundo(nome='bar', veil=0.36):
    im = Image.open(f'{A}/cenarios/{nome}.png').convert('RGB')
    im = im.resize((960, 540), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.1))
    im = Image.blend(im, Image.new('RGB', (960, 540), (8, 4, 18)),
                     veil).convert('RGBA')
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
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255))
    preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 12))

def por(im, ch, pose, cx, flip=False, dy=0, skin=1):
    s = spr(ch, pose, skin, flip)
    x, y = int(cx - s.width / 2), int(CHAO - s.height + dy)
    im.alpha_composite(s, (x, y))
    return s, x, y

def impacto(d, x, y, cor=(250, 204, 21), forca=1.0, dir=1):
    r = 42 * forca
    d.ellipse([x - r, y - r * 0.78, x + r, y + r * 0.78],
              outline=cor + (105,), width=2)
    for i in range(13):
        ang = random.uniform(-0.95, 0.72)
        dist = random.uniform(22, 84) * forca
        px = x + dir * math.cos(ang) * dist
        py = y + math.sin(ang) * dist + dist * dist * 0.0016
        comp = random.uniform(9, 20) * forca
        larg = random.uniform(3, 7) * forca
        ux, uy = dir * math.cos(ang), math.sin(ang) + 0.35
        n = math.hypot(ux, uy); ux, uy = ux / n, uy / n
        c = (255, 255, 255, 235) if i % 4 == 0 else cor + (230,)
        d.polygon([(px + ux * comp, py + uy * comp),
                   (px - uy * larg, py + ux * larg),
                   (px + uy * larg, py - ux * larg)], fill=c)
    esc = 21 * forca
    d.polygon([(x + dir * esc * 1.55, y), (x + dir * esc * 0.25, y - esc * 0.42),
               (x - dir * esc * 0.95, y), (x + dir * esc * 0.25, y + esc * 0.42)],
              fill=(255, 255, 255, 250))
    d.polygon([(x + dir * esc * 1.05, y), (x, y - esc * 0.20),
               (x - dir * esc * 0.55, y), (x, y + esc * 0.20)],
              fill=cor + (235,))

def rodape(d, txt):
    d.text((24, 512), txt, font=fonte(16), fill=(220, 200, 255))

def rotulo(d, txt, x, y, cor=(250, 204, 21), tam=40):
    d.text((x + 2, y + 2), txt, font=fonte(tam),
           fill=(10, 5, 22), anchor='mm')
    d.text((x, y), txt, font=fonte(tam), fill=cor, anchor='mm')

# ---- 106: provocacao do Piu, som de pato, Alex olhando
im = fundo(); sombra(im, 330, 80); sombra(im, 655, 92)
por(im, 'piu', 'taunt', 330)
por(im, 'alex', 'idle', 655, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# balao de fala acima do Piu
d.ellipse([368, 92, 560, 168], fill=(250, 248, 240, 245),
          outline=(20, 12, 36, 255), width=3)
d.polygon([(400, 160), (372, 196), (432, 164)], fill=(250, 248, 240, 245))
d.text((464, 130), 'QUA?!', font=fonte(44), fill=(20, 12, 36),
       anchor='mm')
for (nx, ny, tam) in [(250, 150, 30), (212, 205, 24), (585, 210, 26)]:
    d.text((nx, ny), '♪', font=fonte(tam), fill=(96, 165, 250, 235),
           anchor='mm')
hud(d, 'PIU', 'ALEX')
rodape(d, 'ESPELHO 0.27.0 - provocacao do Piu: som de pato do nada, energia subindo')
im.convert('RGB').save(os.path.join(out, '106-piu-provocacao-qua.png'))

# ---- 107: vitoria do Darkness, Alex caido
im = fundo(); sombra(im, 370, 92); sombra(im, 680, 110)
por(im, 'guigo', 'vitoria', 370)
por(im, 'alex', 'cair', 680, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
for _ in range(46):
    x, y = random.uniform(60, 900), random.uniform(84, 300)
    cor = random.choice([(250, 204, 21), (168, 85, 247),
                         (96, 165, 250), (248, 113, 113)])
    d.rectangle([x, y, x + random.uniform(3, 7), y + random.uniform(6, 12)],
                fill=cor + (220,))
rotulo(d, 'VITÓRIA', 480, 112, tam=46)
hud(d, 'DARKNESS', 'ALEX')
d.rectangle([538, 20, 934, 38], fill=(40, 8, 18))  # Alex sem vida
rodape(d, 'ESPELHO 0.27.0 - pose de vitoria do Darkness, Alex no chao')
im.convert('RGB').save(os.path.join(out, '107-vitoria-darkness.png'))

# ---- 108: escudo Overclock do Mushi segurando a onda do Batuta
im = fundo(); sombra(im, 295, 92); sombra(im, 665, 95)
por(im, 'rodolpho', 'especial', 295)
por(im, 'mushi', 'bloquear', 665, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# onda death metal viajando (arcos laranja/vermelho, sem bola roxa)
for i, (ox, r) in enumerate([(452, 30), (492, 40), (530, 50)]):
    cor = (249, 115, 22) if i % 2 == 0 else (220, 38, 38)
    d.arc([ox - r, 300 - r, ox + r, 300 + r], start=-68, end=68,
          fill=cor + (235,), width=9)
# escudo hexagonal ciano na frente do Mushi
cx, cy, r = 575, 300, 92
pts = [(cx + r * math.cos(math.radians(a)),
        cy + r * math.sin(math.radians(a))) for a in range(0, 360, 60)]
ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
ImageDraw.Draw(ov).polygon(pts, fill=(34, 211, 238, 46))
im.alpha_composite(ov)
d = ImageDraw.Draw(im, 'RGBA')
d.polygon(pts, outline=(34, 211, 238, 255), width=4)
pts2 = [(cx + (r - 18) * math.cos(math.radians(a)),
         cy + (r - 18) * math.sin(math.radians(a)))
        for a in range(30, 390, 60)]
d.polygon(pts2, outline=(165, 243, 252, 190), width=2)
impacto(d, 492, 300, cor=(249, 115, 22), forca=0.8, dir=-1)
hud(d, 'BATUTA', 'MUSHI')
rodape(d, 'ESPELHO 0.27.0 - escudo Overclock do Mushi segurando a onda death metal')
im.convert('RGB').save(os.path.join(out, '108-mushi-escudo-overclock.png'))

# ---- 109: corrida frente a frente no treino, poeira e linhas de velocidade
im = fundo('treino', veil=0.22); sombra(im, 345, 92); sombra(im, 640, 80)
d = ImageDraw.Draw(im, 'RGBA')
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
for i in range(7):
    y = 205 + i * 36 + random.uniform(-8, 8)
    od.line([150 + random.uniform(0, 70), y, 262, y],
            fill=(216, 180, 254, 110), width=3)
    od.line([698, y, 790 + random.uniform(0, 70), y],
            fill=(147, 197, 253, 110), width=3)
im.alpha_composite(ov)
por(im, 'guigo', 'correr', 345)
por(im, 'piu', 'correr', 640, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
for (px, py) in [(252, 464), (232, 470), (724, 464), (744, 470)]:
    od.ellipse([px - 18, py - 7, px + 18, py + 7], fill=(190, 170, 220, 70))
im.alpha_composite(ov)
d = ImageDraw.Draw(im, 'RGBA')
hud(d, 'DARKNESS', 'PIU')
rodape(d, 'ESPELHO 0.27.0 - corrida frente a frente, ciclo pela distancia sem deslize')
im.convert('RGB').save(os.path.join(out, '109-corrida-darkness-piu-treino.png'))

print('renders 106-109 ok')
