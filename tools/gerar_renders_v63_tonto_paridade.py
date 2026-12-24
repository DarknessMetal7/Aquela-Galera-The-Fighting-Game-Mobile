#!/usr/bin/env python3
"""Renders-espelho 305-307 (Mobile 0.63.0, leva 19:04).

GUARDADOS pra leva das 21:04 (Regra: 3 imagens oficiais a
cada 3 horas) -- nao mostrar ainda. Espelho desenhado dos
sprites aprovados + CLIP_TONTO real; nao e captura.
"""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (74, 222, 128)
FUNDO = (22, 16, 36, 255); CHAO = 600

def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)

def base(titulo, sub):
    im = Image.new('RGBA', (1280, 720), FUNDO)
    d = ImageDraw.Draw(im)
    for y in range(720):
        d.line([(0, y), (1280, y)],
               fill=(22 + y // 40, 16, 36 + y // 30, 255))
    d.rectangle([0, CHAO, 1280, 720], fill=(38, 30, 54, 255))
    d.line([(0, CHAO), (1280, CHAO)], fill=ROXO, width=3)
    d.text((40, 28), titulo, font=fonte(38), fill=BRANCO)
    d.text((40, 78), sub, font=fonte(22, False), fill=(200, 190, 230))
    d.text((40, 672), 'ESPELHO (não é captura do aparelho) · '
           'GUARDADO pra leva das 21:04', font=fonte(20),
           fill=AMARELO)
    return im, d

def sprite(pers, pose, altura, espelhar=False, rot=0.0):
    im = Image.open(SPR / pers / 'skin1' / f'{pose}.png').convert('RGBA')
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    return im

def colar(im, sp, cx, chao=CHAO, dx=0):
    im.alpha_composite(sp, (int(cx - sp.width / 2 + dx),
                            int(chao - sp.height)))

def estrelas(d, cx, cy, fase=0.0):
    for k in range(3):
        a = fase + k * 2.094
        ex, ey = cx + math.cos(a) * 52, cy + math.sin(a) * 14
        r = 13 + 4 * math.sin(a)
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((ex + math.cos(ang) * rr, ey + math.sin(ang) * rr))
        d.polygon(pts, fill=AMARELO)

TEMPOS = [('hit2', 5, -6, -3.5), ('hit', 4, -4, -2),
          ('idle3', 5, -1, -0.5), ('idle2', 4, 2, 1.5),
          ('idle3', 5, 1, 0.5), ('hit', 4, -3, -1.5),
          ('hit2', 5, -6, -3.5), ('hit', 4, -4.5, -2.5)]

# 305: os 8 tempos do balanco (Darkness)
im, d = base('TONTO EM 8 TEMPOS — Mobile 0.63.0',
             'CLIP_TONTO: ciclo de 36 ticks (holds 5/4/5/4/5/4/5/4), '
             'poses aprovadas hit2/hit/idle3/idle2')
for i, (pose, ticks, dx, rot) in enumerate(TEMPOS):
    cx = 95 + i * 156
    colar(im, sprite('guigo', pose, 300, rot=rot), cx, dx=dx * 2)
    estrelas(d, cx + dx * 2, CHAO - 330, fase=i * 0.8)
    d.text((cx, CHAO + 14), f'{i + 1} · {pose} · {ticks}t',
           font=fonte(19), fill=BRANCO, anchor='ma')
im.convert('RGB').save(REND / '305-tonto-8-tempos-darkness.png')

# 306: paridade canonica mash + armadura (Batuta)
im, d = base('PARIDADE DA TONTURA — valores canônicos',
             'Mash da CPU e ganho na armadura do Batuta alinhados '
             '(Mobile 0.63.0 · 3DS · R36S)')
colar(im, sprite('rodolpho', 'hit2', 340, rot=-3.5), 240)
estrelas(d, 228, CHAO - 375, fase=0.6)
linhas = [('MASH DA CPU (acordar da tontura)', ROXO),
          ('Fácil: aperto a cada 18f → acorda em 116f', BRANCO),
          ('Normal: a cada 12f → 112f', BRANCO),
          ('Difícil: a cada 8f → 104f', BRANCO),
          ('Chefão: um degrau acima, teto 8f → 104f', BRANCO),
          ('', BRANCO),
          ('ARMADURA DO BATUTA enche a tontura', ROXO),
          ('ganho = clamp(round(dano aplicado × 1,35), 3, 20)', BRANCO),
          ('sem contra-ataque · soco +3 · chute +5 · especial +9', VERDE),
          ('antes: 3DS 14/9/6f e R36S não enchia na armadura', AMARELO)]
y = 170
for txt, cor in linhas:
    if txt:
        d.text((470, y), txt, font=fonte(27), fill=cor)
    y += 42
im.convert('RGB').save(REND / '306-paridade-tontura-mash-armadura.png')

# 307: luta espelho, Alex tonto balancando + Darkness guarda
im, d = base('TONTURA! — balanço novo na luta (espelho)',
             'Alex tonto no tempo 2 (hit recuando), '
             'estrelas girando, barrinha TONTURA cheia')
# HUD simples
for x0, nome, frac in ((40, 'DARKNESS', 0.25), (720, 'ALEX', 1.0)):
    d.rectangle([x0, 130, x0 + 520, 152], fill=(40, 40, 60))
    d.rectangle([x0, 130, x0 + 520 * (0.8 if nome == 'DARKNESS' else 0.55), 152],
                fill=(74, 222, 128))
    d.text((x0, 104), nome, font=fonte(24), fill=BRANCO)
    d.rectangle([x0, 158, x0 + 520, 168], fill=(60, 50, 20))
    d.rectangle([x0, 158, x0 + 520 * frac, 168], fill=AMARELO)
    d.text((x0 + 6, 156), 'TONTURA', font=fonte(13), fill=(30, 24, 8))
colar(im, sprite('guigo', 'idle2', 380), 330)
colar(im, sprite('alex', 'hit', 380, espelhar=True, rot=2), 950, dx=8)
estrelas(d, 958, CHAO - 405, fase=1.2)
d.text((640, 210), 'TONTURA!', font=fonte(54), fill=AMARELO, anchor='ma')
im.convert('RGB').save(REND / '307-tontura-luta-balanco-alex.png')
print('renders 305-307 guardados')
