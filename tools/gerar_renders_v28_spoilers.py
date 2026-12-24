#!/usr/bin/env python3
"""Renders-espelho 0.27.0 (NAO e captura de aparelho): cenas NOVAS
da auditoria KOF -- rasteira que derruba, combo do lado direito,
projeteis se anulando, soco aereo, hitbox da rasteira no treino e
defesa baixa. Espelha MainActivity 0.27.0: ALTURA 348, CHAO 474,
Batuta 1,06 x0,88, chama/garra sem bola roxa, onda death metal."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, chama, A, CHAO, ALTURA, RAIZ

ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
LARG = {'rodolpho': 0.88}
FATOR = {'idle': 1.0, 'soco': 0.92, 'chute': 0.96, 'especial': 0.97,
         'taunt': 0.98, 'agachar': 0.72, 'pular': 0.82, 'hit': 0.94,
         'correr': 0.94, 'bloquear': 0.97, 'cair': 0.34,
         'levantar': 0.64}
random.seed(28)
out = os.path.join(RAIZ, 'renders')

def spr(ch, pose, skin=1, flip=False, squash=1.0):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0) * squash)
    w = round(im.width * (ALTURA * ESC[ch] * FATOR.get(pose, 1.0))
              / im.height * LARG.get(ch, 1.0))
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

def por(im, ch, pose, cx, flip=False, dy=0, squash=1.0, skin=1):
    s = spr(ch, pose, skin, flip, squash)
    x, y = int(cx - s.width / 2), int(CHAO - s.height + dy)
    im.alpha_composite(s, (x, y))
    return s, x, y

def borda(s, x, y, y0, y1, lado):
    a = s.getchannel('A'); melhor = None
    for yy in range(max(0, y0 - y), min(s.height, y1 - y)):
        for xx in range(s.width):
            if a.getpixel((xx, yy)) > 40:
                v = x + xx
                if melhor is None or (v > melhor if lado == 'dir'
                                      else v < melhor):
                    melhor = v
    return melhor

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

def hud2(d, n1, n2):
    hud(d, n1, n2)
    d.rectangle([448, 12, 512, 56], fill=(10, 6, 20),
                outline=(250, 204, 21), width=2)
    d.text((480, 34), '47', font=fonte(30),
           fill=(255, 255, 255), anchor='mm')

def por_chute_baixo(im, ch, cx, flip=False):
    # espelha o squash do motor no golpe baixo: sprite achatado
    # e inclinado pra perna do chute descer pras pernas do alvo
    s = spr(ch, 'chute', flip=flip, squash=0.62)
    s = s.rotate(29 if flip else -29, resample=Image.BICUBIC,
                 center=(s.width * (0.62 if flip else 0.38),
                         s.height * 0.92))
    x, y = int(cx - s.width / 2), int(CHAO - s.height + 14)
    im.alpha_composite(s, (x, y))
    return s, x, y

def rotulo(d, txt, x, y, cor=(250, 204, 21), tam=34):
    d.text((x + 2, y + 2), txt, font=fonte(tam),
           fill=(10, 5, 22), anchor='mm')
    d.text((x, y), txt, font=fonte(tam), fill=cor, anchor='mm')

# ---- 99: rasteira (baixo+chute) do Darkness derrubando o Alex
al = spr('alex', 'cair', flip=True)
ax = 650 - al.width / 2
borda_al = borda(al, ax, CHAO - al.height, 400, 474, 'esq')
im = fundo('bar', 0.36)
sombra(im, 420, 92); sombra(im, 650, 130)
por_chute_baixo(im, 'guigo', 420)
por(im, 'alex', 'cair', 650, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, int(borda_al + 8), 438, forca=0.95)
hud2(d, 'DARKNESS', 'ALEX')
rotulo(d, 'RASTEIRA!', 480, 128)
rodape(d, 'ESPELHO 0.27.0 - baixo+chute: rasteira nas pernas derruba o Alex')
im.convert('RGB').save(f'{out}/99-rasteira-darkness-alex.png')
print('99 ok borda', borda_al)

# ---- 100: combo do lado DIREITO (CPU Mushi, 4 hits no Piu)
pi = spr('piu', 'hit')
px0 = 330 - pi.width / 2
borda_pi = borda(pi, px0, CHAO - pi.height, 190, 300, 'dir')
im = fundo('bar', 0.36)
sombra(im, 330, 74); sombra(im, 548, 94)
por(im, 'piu', 'hit', 330)
por(im, 'mushi', 'soco', 548, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, int(borda_pi - 9), 200, cor=(34, 211, 238),
        forca=0.9, dir=-1)
hud2(d, 'PIU', 'MUSHI')
rotulo(d, '4 HITS!', 810, 128)
rodape(d, 'ESPELHO 0.27.0 - combo dos dois lados: contador do lado de quem bate')
im.convert('RGB').save(f'{out}/100-combo-mushi-piu-direita.png')
print('100 ok borda', borda_pi)

# ---- 101: projeteis se anulando (chama/garra x onda death metal)
im = fundo('bar', 0.36)
sombra(im, 255, 92); sombra(im, 720, 94)
por(im, 'guigo', 'especial', 255)
por(im, 'rodolpho', 'especial', 720, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
cy = CHAO - 185  # altura da mao/peito (0.27.0)
chama(d, 445, cy, dir=1)
# onda death metal do Batuta vindo da direita (arcos laranja)
for k in range(3):
    raio = 16 + k * 13
    d.arc([535 - raio, cy - raio, 535 + raio, cy + raio],
          start=122, end=238, fill=(249, 115 - k * 22, 22, 235 - k * 55),
          width=7 - k)
d.ellipse([522, cy - 7, 548, cy + 7], fill=(255, 220, 130, 255))
impacto(d, 497, cy, forca=1.0)
hud2(d, 'DARKNESS', 'BATUTA')
rotulo(d, 'SE ANULARAM!', 480, 128, tam=30)
rodape(d, 'ESPELHO 0.27.0 - projeteis opostos se anulam no encontro')
im.convert('RGB').save(f'{out}/101-projeteis-se-anulam.png')
print('101 ok')

# ---- 102: soco aereo do Piu pegando o Nuscas (juggle)
nu = spr('nuscas', 'hit', flip=True)
nx = 625 - nu.width / 2
borda_nu = borda(nu, nx, CHAO - nu.height, 180, 290, 'esq')
im = fundo('treino', 0.30)
sombra(im, 392, 60, 90); sombra(im, 625, 88)
por(im, 'piu', 'soco', 392, dy=-48)
por(im, 'nuscas', 'hit', 625, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, int(borda_nu + 4), 214, cor=(56, 189, 248), forca=0.85)
hud2(d, 'PIU', 'NUSCAS')
rotulo(d, 'SOCO AÉREO!', 480, 128, tam=30)
rodape(d, 'ESPELHO 0.27.0 - no ar so soco/chute, um por pulo; pouso cancela')
im.convert('RGB').save(f'{out}/102-soco-aereo-piu-nuscas.png')
print('102 ok borda', borda_nu)

# ---- 103: treino, hitbox BAIXA da rasteira alinhada as pernas
im = fundo('treino', 0.34)
sombra(im, 330, 92); sombra(im, 640, 88)
por_chute_baixo(im, 'guigo', 330)
por(im, 'alex', 'agachar', 640, flip=True)
ov = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
od = ImageDraw.Draw(ov, 'RGBA')
def caixa(r, cor, rot=None):
    od.rectangle(r, fill=cor + (46,), outline=cor + (255,), width=3)
    if rot:
        od.text((r[0] + 4, r[1] - 20), rot, font=fonte(15),
                fill=cor + (255,))
caixa([240, 150, 330, 474], (80, 160, 255), 'HURT')
caixa([319, 394, 447, 458], (255, 60, 60))
caixa([245, 222, 325, 474], (60, 220, 120))
caixa([590, 269, 690, 474], (80, 160, 255), 'HURT')
caixa([600, 222, 680, 474], (60, 220, 120), 'PUSH')
od.text((338, 374), 'HIT BAIXO', font=fonte(15),
        fill=(255, 60, 60, 255))
im.alpha_composite(ov)
d = ImageDraw.Draw(im, 'RGBA')
hud2(d, 'DARKNESS', 'ALEX')
rodape(d, 'ESPELHO 0.27.0 - treino: hitbox da rasteira nas pernas, nao no rosto')
im.convert('RGB').save(f'{out}/103-treino-hitbox-rasteira.png')
print('103 ok')

# ---- 104: defesa baixa do Alex bloqueando a rasteira do Batuta
al2 = spr('alex', 'agachar', flip=True)
ax2 = 625 - al2.width / 2
borda_al2 = borda(al2, ax2, CHAO - al2.height, 390, 474, 'esq')
im = fundo('bar', 0.36)
sombra(im, 420, 94); sombra(im, 625, 88)
por_chute_baixo(im, 'rodolpho', 420)
por(im, 'alex', 'agachar', 625, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, int(borda_al2 + 6), 430, cor=(56, 189, 248), forca=0.62)
hud2(d, 'BATUTA', 'ALEX')
rotulo(d, 'DEFESA BAIXA!', 480, 128, cor=(56, 189, 248), tam=30)
rodape(d, 'ESPELHO 0.27.0 - defesa baixa bloqueia a rasteira (chip + blockstun)')
im.convert('RGB').save(f'{out}/104-defesa-baixa-alex-batuta.png')
print('104 ok borda', borda_al2)
