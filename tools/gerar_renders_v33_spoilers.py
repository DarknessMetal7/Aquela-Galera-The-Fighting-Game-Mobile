#!/usr/bin/env python3
"""Spoilers 131-136 da 0.30.0 (renders-espelho, NAO captura
de aparelho): estilos KOF da turma -- Batuta ombrada/agarrão
sem onda, Nuscas giro que troca de lado sem computador/erro,
Piu chute rodado esforcado, Mushi projecao/contra-ataque de
judo sem raio/escudo/overclock, Alex sumico pelas costas e
o elenco nos estilos novos. Assets reais, expressoes por
estado e smears replicam a geometria do MainActivity.kt.
Sem raposa, sem projetil, sem bola roxa."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os, random

RAIZ = os.path.join(os.path.dirname(__file__), '..')
A = os.path.join(RAIZ, 'app/src/main/assets')
CHAO, ALTURA = 474, 348
ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
LARG = {'rodolpho': 0.88}
FATOR = {'idle': 1.0, 'soco': 0.92, 'chute': 0.96,
         'especial': 0.97, 'hit': 0.94, 'bloquear': 0.97,
         'taunt': 0.98, 'vitoria': 1.0, 'cair': 0.34,
         'agachar': 0.72}
PELE = {'guigo': (232, 190, 160), 'rodolpho': (226, 172, 138),
        'nuscas': (214, 164, 128), 'piu': (214, 164, 128),
        'mushi': (198, 138, 96), 'alex': (226, 164, 120)}
random.seed(33)
out = os.path.join(RAIZ, 'renders')


def fonte(s):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, s) if os.path.exists(p) else \
        ImageFont.load_default()


def spr(ch, pose, flip=False, altura_alvo=None):
    im = Image.open(f'{A}/sprites/{ch}/skin1/{pose}.png') \
        .convert('RGBA')
    h = altura_alvo or round(ALTURA * ESC[ch] *
                             FATOR.get(pose, 1.0))
    w = round(im.width * h / im.height * LARG.get(ch, 1.0))
    im = im.resize((w, h), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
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


def por(im, ch, pose, cx, flip=False, dy=0, altura_alvo=None):
    s = spr(ch, pose, flip=flip, altura_alvo=altura_alvo)
    base = CHAO + dy
    im.alpha_composite(s, (int(cx - s.width / 2),
                           int(base - s.height)))
    return s, base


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


def ancora(ch, pose):
    base = ''.join(c for c in pose if not c.isdigit())
    fx, fy = {
        'soco': (-0.03, 0.105), 'chute': (-0.24, 0.105),
        'especial': (-0.05, 0.125), 'hit': (-0.05, 0.110),
        'bloquear': (0.08, 0.120), 'taunt': (0.04, 0.105),
        'vitoria': (0.0, 0.130), 'agachar': (0.16, 0.140),
    }.get(base, (0.13, 0.100))
    if ch == 'guigo' and base == 'idle':
        fx -= 0.04
    if ch == 'guigo' and base == 'taunt':
        fx += 0.06
    if ch == 'guigo' and base == 'especial':
        fx += 0.11; fy += 0.09
    if ch == 'alex' and base == 'especial':
        fx -= 0.07
    if ch == 'rodolpho' and base == 'especial':
        fx -= 0.06
    if ch == 'piu' and base == 'vitoria':
        fx += 0.16
    if ch == 'piu' and base == 'taunt':
        fx -= 0.07
    if ch == 'nuscas' and base == 'hit':
        fx += 0.20
    if ch == 'nuscas' and base == 'vitoria':
        fx -= 0.04
    if ch == 'nuscas' and base == 'idle':
        fx += 0.05
    if ch == 'mushi' and base == 'hit':
        fx -= 0.19
    if ch == 'mushi' and base == 'taunt':
        fx -= 0.14
    if ch == 'mushi' and base == 'idle':
        fx += 0.06
    if ch == 'alex' and base == 'hit':
        fx -= 0.21
    if ch == 'rodolpho' and base == 'taunt':
        fx -= 0.09
    return fx, fy


def expressao(im, ch, pose, cx, base, largura, altura, expr,
              flip=False):
    """Replica desenharExpressao do Kotlin (0 serio, 1 esforco,
    2 raiva, 3 dor, 4 alegria, 7 drama, 8 serio lento)."""
    if expr == 5:  # taunt conforme o personagem
        expr = {'piu': 4, 'alex': 2, 'rodolpho': 2,
                'mushi': 7, 'nuscas': 8}.get(ch, 0)
    u = altura / 348.0 * 0.80
    if u < 0.30:
        return
    fx, fy = ancora(ch, pose)
    dirx = -1 if flip else 1
    rx = cx + dirx * fx * largura
    ry = base - altura + fy * altura
    d = ImageDraw.Draw(im, 'RGBA')
    escuro = (24, 16, 20, 255)
    # remendo sobre a boca sorrindo
    x0, x1 = sorted([rx + dirx * 1 * u, rx + dirx * 15 * u])
    d.ellipse([x0, ry + 8 * u, x1, ry + 18 * u],
              fill=PELE[ch] + (150,))

    def linha(a, b, c, e, gross, cor=escuro):
        d.line([rx + dirx * a * u, ry + b * u,
                rx + dirx * c * u, ry + e * u],
               fill=cor, width=max(1, round(gross * 0.85 * u)))

    def boca_aberta(y0=9, y1=20):
        x0, x1 = sorted([rx + dirx * 1 * u, rx + dirx * 16 * u])
        d.ellipse([x0, ry + y0 * u, x1, ry + y1 * u],
                  fill=(90, 26, 32, 255))

    if expr == 4:
        linha(-8, -6, 12, -8, 3.6)
        linha(-2, 1, 12, -1, 3.4)
        # sorriso em arco (pontos)
        pts = [(rx + dirx * (7 + 9 * math.cos(t)) * u,
                ry + (11 + 6 * math.sin(t)) * u)
               for t in [i / 10 * math.pi for i in range(11)]]
        d.line(pts, fill=escuro, width=max(1, round(3.6 * u)))
    elif expr == 3:
        linha(-8, -3, 11, -9, 4.2)
        linha(0, -2, 11, 4, 3.6)
        linha(0, 4, 11, -2, 3.6)
        boca_aberta(10, 19)
        linha(1, 12, 15, 17, 2.6, (255, 255, 255, 255))
    elif expr == 2:
        linha(-9, -10, 12, -2, 5)
        linha(-1, 0, 11, 3, 4)
        boca_aberta()
        linha(2, 11, 15, 11, 3, (255, 255, 255, 255))
    elif expr == 1:
        linha(-9, -9, 12, -3, 4.6)
        linha(0, 1, 11, 3, 3.8)
        x0, x1 = sorted([rx + dirx * 1 * u, rx + dirx * 15 * u])
        d.rounded_rectangle([x0, ry + 10 * u, x1, ry + 17 * u],
                            radius=2 * u, fill=(255, 255, 255, 255))
        linha(1, 13.5, 15, 13.5, 2.2)
        linha(6, 10, 6, 17, 1.8)
        linha(11, 10, 11, 17, 1.8)
    elif expr == 7:
        linha(-8, -11, 11, -10, 4)
        d.ellipse([rx + dirx * 6 * u - 2.8 * u, ry - 1.8 * u,
                   rx + dirx * 6 * u + 2.8 * u, ry + 3.8 * u],
                  fill=escuro)
        boca_aberta()
    elif expr == 8:
        linha(-8, -7, 11, -7, 4)
        linha(0, 2, 11, 2, 3.4)
        linha(2, 14, 13, 14, 3)
    else:
        linha(-8, -8, 11, -4, 4.2)
        linha(0, 1, 11, 1, 3.6)
        linha(2, 14, 13, 14, 3)
    if ch == 'guigo' and expr != 4:
        linha(9, -1, 15, -5, 3)


def garras(im, cx, base, altura, etapa, alfa=235, baixo=False,
           recuo=False, dx=0):
    """Replica desenharTrilhasGarra: 3 rasgos preto-roxo."""
    if baixo:
        geo = (38, -0.28, 120, -0.32, 156, -0.16)
    elif recuo:
        geo = (92, -0.86, 146, -0.68, 108, -0.46)
    elif etapa == 3:
        geo = (44, -0.44, 152, -0.56, 126, -0.92)
    elif etapa == 2:
        geo = (38, -0.54, 108, -0.68, 156, -0.86)
    else:
        geo = (38, -0.88, 145, -0.84, 148, -0.56)
    x0, y0, xc, yc, x1, y1 = geo
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, 'RGBA')
    for dxg, dyg in [(-13, -0.038), (0, 0), (13, 0.038)]:
        pts = []
        for i in range(25):
            t = i / 24
            x = ((1 - t) ** 2 * (x0 + dxg) +
                 2 * (1 - t) * t * (xc + dxg) +
                 t ** 2 * (x1 + dxg * 0.6))
            y = ((1 - t) ** 2 * (y0 + dyg) +
                 2 * (1 - t) * t * (yc + dyg) +
                 t ** 2 * (y1 + dyg))
            pts.append((cx + dx + x, base + y * altura))
        for gross, cor in [(9, (18, 4, 34, alfa)),
                           (5, (124, 58, 237, alfa)),
                           (2, (216, 180, 254, alfa))]:
            d.line(pts, fill=cor, width=gross, joint='curve')
            for px, py in (pts[0], pts[-1]):
                r = gross / 2
                d.ellipse([px - r, py - r, px + r, py + r],
                          fill=cor)
    im.alpha_composite(ov)


def faisca(im, x, y, cor=(250, 204, 21)):
    d = ImageDraw.Draw(im, 'RGBA')
    for ang in range(0, 360, 45):
        r = 26 if ang % 90 == 0 else 16
        d.line([x, y, x + r * math.cos(math.radians(ang)),
                y + r * math.sin(math.radians(ang))],
               fill=cor + (235,), width=4)
    d.ellipse([x - 6, y - 6, x + 6, y + 6],
              fill=(255, 255, 255, 255))


def poeira(d, cx, n=7):
    for _ in range(n):
        x = cx + random.uniform(-46, 46)
        y = CHAO - random.uniform(3, 12)
        r = random.uniform(4, 11)
        d.ellipse([x - r, y - r * 0.4, x + r, y + r * 0.4],
                  fill=(190, 170, 220, random.randint(26, 60)))




def arco_rodado(im, cx, base, altura, cor):
    """Smear de giro/chute rodado (Nuscas/Piu) do Kotlin."""
    d = ImageDraw.Draw(im, 'RGBA')
    cy = base - altura * 0.48
    for rr, larg, c in [(132, 13, cor), (104, 6, (255, 255, 255))]:
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr],
              start=-70, end=80, fill=c + (200,), width=larg)


def cunha_pesada(im, cx, base, altura, cor):
    """Smear de ombro/agarrão (Batuta/Mushi) do Kotlin."""
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, 'RGBA')
    yy = base - altura * 0.72
    d.polygon([(cx - 30, yy - 18), (cx + 158, yy - 6),
               (cx + 158, yy + 14), (cx - 30, yy + 24)],
              fill=cor + (105,))
    d.line([cx - 10, yy + 4, cx + 150, yy + 8],
           fill=(255, 255, 255, 200), width=5)
    im.alpha_composite(ov)


def rotulo(d, txt, x, y, cor=(250, 204, 21)):
    d.text((x, y), txt, font=fonte(24), fill=cor, anchor='mm',
           stroke_width=3, stroke_fill=(10, 5, 20))


# ---- 131: Batuta ombrada pesada empurrando o Alex (sem onda)
im = fundo()
sombra(im, 330, 100); sombra(im, 545, 92)
s1, b1 = por(im, 'rodolpho', 'soco', 330)
s2, b2 = por(im, 'alex', 'hit', 545, flip=True)
expressao(im, 'rodolpho', 'soco', 330, b1, s1.width,
          s1.height, 2)
expressao(im, 'alex', 'hit', 545, b2, s2.width, s2.height, 3,
          flip=True)
cunha_pesada(im, 330, b1, s1.height, (239, 68, 68))
faisca(im, 492, CHAO - 232, (239, 68, 68))
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 330); poeira(d, 545)
hud(d, 'BATUTA', 'ALEX')
rotulo(d, 'OMBRADA PESADA', 330, 96)
rodape(d, 'ESPELHO 0.30.0 - Batuta: ombrada avancando que '
          'empurra, sem onda death metal e sem projetil')
im.convert('RGB').save(os.path.join(
    out, '131-batuta-ombrada-pesada-alex.png'))

# ---- 132: Nuscas giro que troca de lado (ja do outro lado)
im = fundo('treino', veil=0.22)
sombra(im, 435, 84); sombra(im, 645, 92)
s2, b2 = por(im, 'piu', 'hit', 435)
s1, b1 = por(im, 'nuscas', 'chute', 645, flip=True)
expressao(im, 'piu', 'hit', 435, b2, s2.width, s2.height, 3)
expressao(im, 'nuscas', 'chute', 645, b1, s1.width, s1.height, 2,
          flip=True)
arco_rodado(im, 645, b1, s1.height, (74, 222, 128))
faisca(im, 528, CHAO - 282, (74, 222, 128))
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 645)
hud(d, 'PIU', 'NUSCAS')
rotulo(d, 'GIRO: TROCOU DE LADO!', 645, 96, (134, 239, 172))
rodape(d, 'ESPELHO 0.30.0 - Nuscas giratorio: chute rodado '
          'acertou e trocou de lado, sem computador/erro')
im.convert('RGB').save(os.path.join(
    out, '132-nuscas-giro-troca-de-lado-piu.png'))

# ---- 133: Piu chute rodado esforcado no Mushi + quack
im = fundo()
sombra(im, 335, 84); sombra(im, 550, 96)
s1, b1 = por(im, 'piu', 'chute', 335)
s2, b2 = por(im, 'mushi', 'hit', 550, flip=True)
expressao(im, 'piu', 'chute', 335, b1, s1.width, s1.height, 1)
expressao(im, 'mushi', 'hit', 550, b2, s2.width, s2.height, 3,
          flip=True)
arco_rodado(im, 335, b1, s1.height, (56, 189, 248))
faisca(im, 488, CHAO - 205, (56, 189, 248))
d = ImageDraw.Draw(im, 'RGBA')
hud(d, 'PIU', 'MUSHI')
rotulo(d, 'CHUTE RODADO ESFORÇADO', 335, 96, (125, 211, 252))
rotulo(d, 'QUA-QUA!', 335, 128, (255, 255, 255))
rodape(d, 'ESPELHO 0.30.0 - Piu esforçado atrapalhado: chute '
          'rodado avancando; taunt e quack de pato')
im.convert('RGB').save(os.path.join(
    out, '133-piu-chute-rodado-mushi.png'))

# ---- 134: Mushi projecao de judo derrubando o Batuta
im = fundo()
sombra(im, 345, 96); sombra(im, 610, 105)
s1, b1 = por(im, 'mushi', 'soco', 345)
s2, b2 = por(im, 'rodolpho', 'cair', 610, flip=True)
expressao(im, 'mushi', 'soco', 345, b1, s1.width,
          s1.height, 2)
cunha_pesada(im, 345, b1, s1.height, (34, 211, 238))
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 610, n=12)
hud(d, 'MUSHI', 'BATUTA')
rotulo(d, 'PROJEÇÃO DE JUDÔ', 345, 96, (125, 211, 252))
rodape(d, 'ESPELHO 0.30.0 - Mushi judo: agarrão projeta e '
          'derruba pesado, sem raio/escudo/overclock')
im.convert('RGB').save(os.path.join(
    out, '134-mushi-projecao-judo-batuta.png'))

# ---- 135: Alex sumico pelas costas do Darkness (baixo)
im = fundo('terror', veil=0.30)
sombra(im, 470, 92); sombra(im, 315, 88)
s2, b2 = por(im, 'guigo', 'idle', 470)
s1, b1 = por(im, 'alex', 'agachar', 315)
expressao(im, 'guigo', 'idle', 470, b2, s2.width, s2.height, 0)
expressao(im, 'alex', 'agachar', 315, b1, s1.width, s1.height, 2)
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 315)
hud(d, 'ALEX', 'DARKNESS')
rotulo(d, 'PELAS COSTAS!', 315, 110, (254, 215, 170))
rodape(d, 'ESPELHO 0.30.0 - Alex: sumico surge baixo atras, '
          'proximo golpe +3; Darkness serio na guarda')
im.convert('RGB').save(os.path.join(
    out, '135-alex-sumico-costas-darkness.png'))

# ---- 136: elenco nos estilos novos, guarda serio
im = fundo()
elenco = [('guigo', 'DARKNESS', 'GARRAS'),
          ('rodolpho', 'BATUTA', 'OMBRADA'),
          ('nuscas', 'NUSCAS', 'GIRO'),
          ('piu', 'PIU', 'RODADO'),
          ('mushi', 'MUSHI', 'AGARRÃO'),
          ('alex', 'ALEX', 'AVANÇO')]
for i, (ch, nome, botao) in enumerate(elenco):
    cx = 92 + i * 156
    sombra(im, cx, 72)
    s1, b1 = por(im, ch, 'idle', cx, altura_alvo=300)
    expressao(im, ch, 'idle', cx, b1, s1.width, s1.height, 0)
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((cx, CHAO + 14), nome, font=fonte(18),
           fill=(255, 255, 255), anchor='mm')
    d.text((cx, CHAO + 34), botao, font=fonte(16),
           fill=(250, 204, 21), anchor='mm')
d = ImageDraw.Draw(im, 'RGBA')
d.text((24, 519), 'ESPELHO 0.30.0 - elenco nos estilos KOF '
       'novos, guarda serio, sem projetil', font=fonte(15),
       fill=(220, 200, 255))
im.convert('RGB').save(os.path.join(
    out, '136-elenco-estilos-kof.png'))
print('renders 131-136 gerados')
