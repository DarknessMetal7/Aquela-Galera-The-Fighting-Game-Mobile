#!/usr/bin/env python3
"""Renders-espelho 0.26.1 (NAO e captura de aparelho): screenshots
NOVAS nunca mostradas -- K.O. duplo empatado (novidade 0.26.1),
janela ERRO do Nuscas, nota do Piu, raio do Mushi, SOCAO do Alex
na guarda do Batuta (tamanho do Mushi) e roupas alternativas.
Espelha MainActivity 0.26.1: ALTURA 348, CHAO 474, Batuta 1,06
x0,88, fatorPose do motor, projeteis com a geometria/cores do
codigo (nota, raio cibernetico, janela de erro)."""
from PIL import Image, ImageDraw
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, A, CHAO, ALTURA, RAIZ
from gerar_renders_v26 import fundo, sombra, impacto, rodape, ESC, LARG, borda

FATOR = {'idle': 1.0, 'soco': 0.92, 'chute': 0.96, 'especial': 0.97,
         'taunt': 0.98, 'agachar': 0.72, 'pular': 0.82, 'hit': 0.94,
         'correr': 0.94, 'bloquear': 0.97, 'cair': 0.34, 'levantar': 0.64}
random.seed(27)
out = os.path.join(RAIZ, 'renders')

def spr(ch, pose, skin=1, flip=False):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0))
    w = round(im.width * h / im.height * LARG.get(ch, 1.0))
    im = im.resize((w, h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def por(im, ch, pose, cx, skin=1, flip=False, dy=0):
    s = spr(ch, pose, skin, flip)
    x, y = int(cx - s.width / 2), int(CHAO - s.height + dy)
    im.alpha_composite(s, (x, y))
    return s, x, y

def anuncio(d, txt, cor=(250, 204, 21)):
    d.text((482, 152), txt, font=fonte(72), fill=(10, 5, 22), anchor='mm')
    d.text((480, 150), txt, font=fonte(72), fill=cor, anchor='mm')

def halo(im, x, y, r, cor):
    ov = Image.new('RGBA', (r * 2, r * 2), (0, 0, 0, 0))
    px = ov.load()
    for yy in range(r * 2):
        for xx in range(r * 2):
            dist = math.hypot(xx - r, yy - r) / r
            if dist < 1:
                px[xx, yy] = cor + (int(95 * (1 - dist) ** 1.5),)
    im.alpha_composite(ov, (int(x - r), int(y - r)))

def rastro(d, x, y, cor, n=7, dir=1):
    for i in range(n):
        px = x - dir * (46 + i * 26); py = y + random.randint(-16, 16)
        d.line([px, py, px + dir * 15, py - 2], fill=cor + (190,), width=3)

# ---- 93: K.O. duplo = EMPATE (0.26.1), os dois caem
im = fundo('bar', 0.42)
sombra(im, 300, 120, 140); sombra(im, 660, 130, 140)
por(im, 'guigo', 'cair', 300)
por(im, 'alex', 'cair', 660, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
hud(d, 'DARKNESS', 'ALEX')
# barras vazias dos dois (ninguem ganhou o round)
d.rectangle([24, 18, 424, 40], fill=(40, 8, 18), outline=(250, 204, 21), width=2)
d.rectangle([536, 18, 936, 40], fill=(40, 8, 18), outline=(250, 204, 21), width=2)
anuncio(d, 'EMPATE!')
rodape(d, 'ESPELHO 0.26.1 - K.O. duplo: os dois caem, ninguem ganha o round')
im.convert('RGB').save(f'{out}/93-ko-duplo-empate.png'); print('93 ok')

# ---- 94: Nuscas solta a janela de ERRO verde no Piu bloqueando
im = fundo('bar', 0.36)
sombra(im, 255, 88); sombra(im, 715, 72)
por(im, 'nuscas', 'especial', 255)
por(im, 'piu', 'bloquear', 715, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
x, cy = 525, 292
rastro(d, x, cy, (74, 222, 128))
halo(im, x, cy, 46, (74, 222, 128)); d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([x - 34, cy - 26, x + 34, cy + 26], 6,
                    fill=(8, 32, 20, 255), outline=(74, 222, 128, 255), width=3)
d.rectangle([x - 34, cy - 26, x + 34, cy - 13], fill=(22, 101, 52, 255))
d.ellipse([x - 29, cy - 23, x - 21, cy - 15], fill=(220, 38, 38, 255))
d.ellipse([x - 17, cy - 23, x - 9, cy - 15], fill=(250, 204, 21, 255))
for (x0, y0, x1) in [(-26, -7, 8), (-18, 2, 24), (-26, 11, -2)]:
    d.rectangle([x + x0, cy + y0, x + x1, cy + y0 + 4], fill=(134, 239, 172, 255))
d.rounded_rectangle([x + 2, cy + 8, x + 38, cy + 26], 4, fill=(220, 38, 38, 255))
d.text((x + 20, cy + 17), 'ERRO', font=fonte(13), fill=(255, 255, 255), anchor='mm')
hud(d, 'NUSCAS', 'PIU')
rodape(d, 'ESPELHO 0.26.1 - especial do Nuscas: janela de codigo/erro verde')
im.convert('RGB').save(f'{out}/94-nuscas-janela-erro-piu.png'); print('94 ok')

# ---- 95: nota da Rima no Beat do Piu encostando no Mushi
mu = spr('mushi', 'hit', flip=True)
mx = 700 - mu.width / 2
borda_mu = borda(mu, mx, CHAO - mu.height, 210, 300, 'esq')
im = fundo('bar', 0.36)
sombra(im, 255, 74); sombra(im, 700, 92)
por(im, 'piu', 'especial', 255)
por(im, 'mushi', 'hit', 700, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
x, cy = int(borda_mu - 6), 258
rastro(d, x, cy, (56, 189, 248))
halo(im, x, cy, 42, (56, 189, 248))
nota = Image.new('RGBA', (90, 90), (0, 0, 0, 0)); nd = ImageDraw.Draw(nota)
nd.ellipse([25, 40, 62, 63], fill=(250, 204, 21, 255))
nota = nota.rotate(18, center=(45, 51), resample=Image.BICUBIC)
im.alpha_composite(nota, (x - 45, cy - 45))
d = ImageDraw.Draw(im, 'RGBA')
d.line([x + 11, cy + 2, x + 11, cy - 34], fill=(56, 189, 248, 255), width=5)
d.polygon([(x + 11, cy - 34), (x + 30, cy - 28), (x + 26, cy - 12), (x + 11, cy - 20)],
          fill=(56, 189, 248, 255))
impacto(d, x + 14, cy, cor=(56, 189, 248), forca=0.85)
hud(d, 'PIU', 'MUSHI')
rodape(d, 'ESPELHO 0.26.1 - Rima no Beat do Piu encostando no Mushi')
im.convert('RGB').save(f'{out}/95-piu-nota-beat-mushi.png'); print('95 ok borda', borda_mu)

# ---- 96: raio cibernetico do Mushi pegando o Alex no pulo
im = fundo('treino', 0.30)
sombra(im, 255, 92); sombra(im, 705, 56, 80)
por(im, 'mushi', 'especial', 255)
por(im, 'alex', 'pular', 705, flip=True, dy=-148)
d = ImageDraw.Draw(im, 'RGBA')
x, cy = 545, 238
rastro(d, x, cy, (34, 211, 238))
halo(im, x, cy, 46, (34, 211, 238)); d = ImageDraw.Draw(im, 'RGBA')
pts = [(x - 38, cy + 14), (x - 12, cy - 6), (x + 2, cy + 8),
       (x + 20, cy - 18), (x + 40, cy - 2)]
for wdt, cor in [(11, (37, 99, 235, 255)), (6, (34, 211, 238, 255)),
                 (3, (255, 255, 255, 255))]:
    d.line(pts, fill=cor, width=wdt, joint='curve')
d.line([x - 6, cy - 2, x + 6, cy - 26], fill=(125, 211, 252, 255), width=3)
d.line([x + 12, cy - 8, x + 24, cy + 16], fill=(125, 211, 252, 255), width=3)
d.ellipse([x + 35, cy - 7, x + 45, cy + 3], fill=(255, 255, 255, 255))
hud(d, 'MUSHI', 'ALEX')
rodape(d, 'ESPELHO 0.26.1 - raio cibernetico do Mushi no Alex pulando')
im.convert('RGB').save(f'{out}/96-mushi-raio-alex-pulo.png'); print('96 ok')

# ---- 97: SOCAO (dash punch) do Alex na guarda do Batuta
al = spr('alex', 'soco')
punho = borda(al, 0, CHAO - al.height, 190, 260, 'dir')
bt = spr('rodolpho', 'bloquear', flip=True)
guarda = borda(bt, 0, CHAO - bt.height, 185, 270, 'esq')
cx_a = 350
cx_b = cx_a + (punho - al.width / 2) - (guarda - bt.width / 2) + 4
im = fundo('bar', 0.36)
sombra(im, cx_a, 92); sombra(im, cx_b, 84)
por(im, 'alex', 'soco', cx_a)
por(im, 'rodolpho', 'bloquear', cx_b, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, cx_a + punho - al.width / 2 - 2, 194, cor=(125, 211, 252), forca=1.0)
hud(d, 'ALEX', 'BATUTA')
rodape(d, 'ESPELHO 0.26.1 - SOCAO do Alex na guarda do Batuta (tamanho do Mushi)')
im.convert('RGB').save(f'{out}/97-alex-socao-guarda-batuta.png')
print('97 ok cx_batuta', round(cx_b))

# ---- 98: roupas alternativas -- Darkness Colete Metal x Piu Moletom Azul
dk = spr('guigo', 'chute', skin=2)
pe = borda(dk, 0, CHAO - dk.height, 150, 230, 'dir')
pi = spr('piu', 'idle', skin=4, flip=True)
cabeca = borda(pi, 0, CHAO - pi.height, 175, 255, 'esq')
cx_d = 330
cx_p = cx_d + (pe - dk.width / 2) - (cabeca - pi.width / 2) + 8
im = fundo('bar', 0.38)
sombra(im, cx_d, 88); sombra(im, cx_p, 70)
por(im, 'guigo', 'chute', cx_d, skin=2)
por(im, 'piu', 'idle', cx_p, skin=4, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, cx_d + pe - dk.width / 2 - 4, 198,
        cor=(192, 132, 252), forca=0.95)
hud(d, 'DARKNESS', 'PIU')
rodape(d, 'ESPELHO 0.26.1 - roupas: Darkness Colete Metal no chute x Piu Moletom Azul')
im.convert('RGB').save(f'{out}/98-roupas-darkness-piu.png')
print('98 ok cx_piu', round(cx_p))
print('renders 93-98 ok')
