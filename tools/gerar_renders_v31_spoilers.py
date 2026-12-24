#!/usr/bin/env python3
"""Spoilers novos 110-113 da 0.28.0 (renders-espelho, NAO captura
de aparelho): cenas ineditas mostrando os INBETWEENS por codigo --
ciclo de andar do Darkness com fantasmas das transformacoes
vizinhas, voo da corrida do Batuta (tamanho do Mushi), rampa de
smear na antecipacao do chute do Mushi (antes do snap, sem
contato) e arco de pulo do Darkness com inclinacao continua sobre
a rasteira do Alex. Assets reais, transformacoes espelhando os
valores dos clips/ease do MainActivity.kt. Sem raposa, sem bola
roxa, Darkness magrinho de cabelao roxo."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os, random

RAIZ = os.path.join(os.path.dirname(__file__), '..')
A = os.path.join(RAIZ, 'app/src/main/assets')
CHAO, ALTURA = 474, 348
ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
LARG = {'rodolpho': 0.88}  # Batuta menos musculoso (0.26.0)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'andar': 0.99, 'andar2': 0.99,
         'andar3': 0.99, 'correr': 0.94, 'correr2': 0.94,
         'chute': 0.96, 'chute2': 0.96, 'bloquear': 0.97,
         'pular2': 0.82, 'agachar': 0.72}
random.seed(31)
out = os.path.join(RAIZ, 'renders')


def fonte(s):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, s) if os.path.exists(p) else \
        ImageFont.load_default()


def spr(ch, pose, flip=False, esc_x=1.0, esc_y=1.0, rot=0.0,
        fantasma=None):
    """Sprite com a transformacao do quadro/inbetween: escala e
    rotacao em torno dos pes (eixo do motor). fantasma=(r,g,b,alfa)
    vira silhueta translucida na cor dada."""
    im = Image.open(f'{A}/sprites/{ch}/skin1/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0) * esc_y)
    w = round(im.width * h / im.height * LARG.get(ch, 1.0) * esc_x
              / esc_y)
    im = im.resize((w, h), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if fantasma:
        alfa = im.split()[3].point(lambda a: a * fantasma[3] // 255)
        cor = Image.new('RGBA', im.size, fantasma[:3] + (255,))
        cor.putalpha(alfa)
        im = cor
    if rot:
        # rot positivo = tronco pra frente (sentido do virado);
        # PIL gira anti-horario, e espelhado inverte o sinal
        ang = rot if flip else -rot
        im = im.rotate(ang, resample=Image.BICUBIC, expand=True,
                       center=(im.width / 2, im.height))
    return im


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


def sombra(im, cx, larg=88, alfa=150, dy=0):
    w, h = larg * 2, 30
    mask = Image.new('L', (w, h), 0)
    px = mask.load()
    for yy in range(h):
        for xx in range(w):
            dx = (xx - w / 2) / (w / 2)
            dyy = (yy - h / 2) / (h / 2)
            px[xx, yy] = int(alfa * max(0.0, 1 - math.hypot(dx, dyy))
                             ** 1.6)
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255))
    preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 12 + dy))


def por(im, ch, pose, cx, flip=False, dy=0, dx=0, **kw):
    s = spr(ch, pose, flip=flip, **kw)
    # pes no CHAO+dy: com rotacao expandida a base cresce um pouco
    im.alpha_composite(s, (int(cx - s.width / 2 + dx),
                           int(CHAO - s.height + dy)))
    return s


def hud(d, nome1, nome2):
    d.rectangle([24, 18, 424, 40], fill=(40, 8, 18),
                outline=(250, 204, 21), width=2)
    d.rectangle([24, 18, 354, 40], fill=(60, 220, 60))
    d.rectangle([536, 18, 936, 40], fill=(40, 8, 18),
                outline=(250, 204, 21), width=2)
    d.rectangle([676, 18, 936, 40], fill=(60, 220, 60))
    d.rectangle([448, 12, 512, 56], fill=(10, 6, 20),
                outline=(250, 204, 21), width=2)
    d.text((480, 34), '87', font=fonte(30), fill=(255, 255, 255),
           anchor='mm')
    d.text((24, 46), nome1, font=fonte(22), fill=(255, 255, 255))
    d.text((936, 46), nome2, font=fonte(22), fill=(255, 255, 255),
           anchor='ra')


def rodape(d, txt):
    d.text((24, 512), txt, font=fonte(16), fill=(220, 200, 255))


def poeira(d, cx, n=7, cor=(190, 170, 220)):
    for _ in range(n):
        x = cx + random.uniform(-46, 46)
        y = CHAO - random.uniform(3, 12)
        r = random.uniform(4, 11)
        d.ellipse([x - r, y - r * 0.4, x + r, y + r * 0.4],
                  fill=cor + (random.randint(26, 60),))


# ---- 110: ciclo de andar do Darkness com inbetweens (fantasmas
# das transformacoes vizinhas do clip, pe de apoio ancorado)
im = fundo()
sombra(im, 330, 92)
sombra(im, 705, 88)
por(im, 'guigo', 'andar', 248, dy=0, rot=2,
    fantasma=(168, 85, 247, 34))
por(im, 'guigo', 'andar2', 415, dy=-5, rot=2,
    fantasma=(168, 85, 247, 34))
por(im, 'guigo', 'andar3', 330, dy=-4, rot=2.5)  # inbetween
por(im, 'nuscas', 'idle', 705, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 330)
hud(d, 'DARKNESS', 'NUSCAS')
rodape(d, 'ESPELHO 0.28.0 - andar com inbetweens: hold+ease, '
          'pe de apoio ancorado sem deslizar')
im.convert('RGB').save(os.path.join(
    out, '110-andar-inbetween-darkness-nuscas.png'))

# ---- 111: voo da corrida do Batuta (tamanho do Mushi), fantasma
# do contato atras, Piu saltitante esperando
im = fundo('treino', veil=0.22)
sombra(im, 350, 95)
sombra(im, 700, 78)
d = ImageDraw.Draw(im, 'RGBA')
for i in range(7):  # linhas de velocidade na fase do passo
    y = 205 + i * 36 + random.uniform(-9, 9)
    x0 = 105 + random.uniform(0, 95)
    d.line([x0, y, x0 + random.uniform(55, 120), y],
           fill=(249, 115, 22, 78), width=3)
por(im, 'rodolpho', 'correr', 268, dy=0, rot=4,
    fantasma=(249, 115, 22, 38))
por(im, 'rodolpho', 'correr2', 360, dy=-9, rot=4.5)  # voo
por(im, 'piu', 'idle2', 700, flip=True, dy=-7, rot=-2)
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 300, n=9)
hud(d, 'BATUTA', 'PIU')
rodape(d, 'ESPELHO 0.28.0 - corrida do Batuta: contato curto, '
          'voo segurado, fantasma na fase do passo')
im.convert('RGB').save(os.path.join(
    out, '111-corrida-batuta-voo-piu.png'))

# ---- 112: antecipacao do chute do Mushi com rampa de smear
# (antes do snap do impacto: arco nascendo, sem contato ainda)
im = fundo()
sombra(im, 320, 92)
sombra(im, 680, 92)
por(im, 'mushi', 'chute2', 320, dx=-12, dy=2, rot=-4,
    esc_x=1.02, esc_y=0.95)
por(im, 'alex', 'bloquear', 680, flip=True, rot=-2)
d = ImageDraw.Draw(im, 'RGBA')
# arco do smear em rampa (alfa parcial, igual ao fim do startup)
ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
od.arc([320 - 196, 318 - 196, 320 + 196, 318 + 196],
       start=-58, end=40, fill=(34, 211, 238, 92), width=26)
od.arc([320 - 160, 318 - 160, 320 + 160, 318 + 160],
       start=-52, end=34, fill=(255, 255, 255, 80), width=9)
im.alpha_composite(ov)
d = ImageDraw.Draw(im, 'RGBA')
hud(d, 'MUSHI', 'ALEX')
rodape(d, 'ESPELHO 0.28.0 - antecipacao do chute: smear em rampa, '
          'snap do impacto so no quadro ativo')
im.convert('RGB').save(os.path.join(
    out, '112-antecipacao-chute-mushi-alex.png'))

# ---- 113: arco de pulo do Darkness (inclinacao continua por vy)
# passando por cima da rasteira do Alex
im = fundo()
sombra(im, 400, 70, alfa=95)
sombra(im, 685, 95)
d = ImageDraw.Draw(im, 'RGBA')
# trajetoria tracejada do arco
for i in range(17):
    t = i / 16
    x = 225 + t * 330
    y = CHAO - 26 - math.sin(t * math.pi) * 128
    if i % 2 == 0:
        d.ellipse([x - 3.5, y - 3.5, x + 3.5, y + 3.5],
                  fill=(216, 180, 254, 150))
por(im, 'alex', 'agachar', 685, flip=True, rot=2)
por(im, 'guigo', 'pular2', 395, dy=-116, rot=-1)  # apice do arco
d = ImageDraw.Draw(im, 'RGBA')
# arco baixo da rasteira varrendo perto do chao, sem encostar
ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
od.arc([518, CHAO - 164, 742, CHAO + 4], start=118, end=202,
       fill=(250, 204, 21, 110), width=17)
od.arc([540, CHAO - 142, 720, CHAO - 6], start=122, end=198,
       fill=(255, 255, 255, 90), width=7)
im.alpha_composite(ov)
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 610, n=6)
hud(d, 'DARKNESS', 'ALEX')
rodape(d, 'ESPELHO 0.28.0 - pulo com inclinacao continua no arco, '
          'por cima da rasteira do Alex')
im.convert('RGB').save(os.path.join(
    out, '113-pulo-darkness-rasteira-alex.png'))

print('renders 110-113 ok')
