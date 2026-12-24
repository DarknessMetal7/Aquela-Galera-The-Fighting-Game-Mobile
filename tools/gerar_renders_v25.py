#!/usr/bin/env python3
"""Renders-espelho 0.25.0 (NAO e captura de aparelho): impacto
arcade profissional no contato real (nucleo alongado, lascas
triangulares, anel fino, speedlines), treino com hitbox/
hurtbox/pushbox alinhadas, elenco, magia chama/garra e K.O.
Espelha MainActivity 0.25.0: ALTURA 348, CHAO 474, escalas por
lutador (Batuta 1,20), sombra com degrade, cenario suave."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, random, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, hud, chama, A, CHAO, ALTURA, RAIZ

ESC = {'guigo': 1.02, 'rodolpho': 1.20, 'nuscas': 1.0,
       'piu': 0.88, 'mushi': 1.06, 'alex': 1.04}
NOME = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA', 'nuscas': 'NUSCAS',
        'piu': 'PIU', 'mushi': 'MUSHI', 'alex': 'ALEX'}
FATOR = {'idle': 1.0, 'soco': 0.92, 'chute': 0.96, 'especial': 0.97,
         'hit': 0.94, 'hit2': 0.94, 'bloquear': 0.97, 'cair': 0.34,
         'cair2': 0.55, 'vitoria': 1.0, 'andar': 0.99}
random.seed(25)

def spr(ch, pose, skin=1, fator=None, flip=False, esc_extra=1.0):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * (FATOR.get(pose, 1.0) if fator is None else fator) * esc_extra)
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def fundo(nome='bar', veil=0.34):
    im = Image.open(f'{A}/cenarios/{nome}.png').convert('RGB').resize((960, 540), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.1))
    im = Image.blend(im, Image.new('RGB', (960, 540), (8, 4, 18)), veil).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, CHAO, 960, 540], fill=(16, 9, 28, 238))
    d.line([0, CHAO, 960, CHAO], fill=(150, 90, 220, 160), width=2)
    return im

def sombra(im, cx, larg=88, alfa=150):
    """Elipse com degrade radial (espelho da sombra 0.25.0)."""
    w, h = larg * 2, 30
    mask = Image.new('L', (w, h), 0)
    px = mask.load()
    for yy in range(h):
        for xx in range(w):
            dx = (xx - w / 2) / (w / 2); dy = (yy - h / 2) / (h / 2)
            r = math.sqrt(dx * dx + dy * dy)
            px[xx, yy] = int(alfa * max(0.0, 1 - r) ** 1.6)
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255))
    preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 12))

def reflexo(im, s, x, y):
    r = s.transpose(Image.FLIP_TOP_BOTTOM).resize((s.width, max(8, int(s.height * 0.40))), Image.LANCZOS)
    a = r.getchannel('A')
    grad = Image.new('L', (1, r.height))
    for i in range(r.height):
        grad.putpixel((0, i), int(34 * (1 - i / r.height)))
    a = Image.composite(a, Image.new('L', r.size, 0),
                        grad.resize(r.size).point(lambda v: v))
    # aplica alfa baixo com fade
    import PIL.ImageChops as C
    a = C.multiply(s.transpose(Image.FLIP_TOP_BOTTOM).resize(r.size, Image.LANCZOS).getchannel('A'),
                   grad.resize(r.size))
    r.putalpha(a)
    im.alpha_composite(r, (x, CHAO + 2))

def por(im, ch, pose, cx, skin=1, flip=False, dy=0, esc_extra=1.0, com_reflexo=True):
    s = spr(ch, pose, skin, flip=flip, esc_extra=esc_extra)
    x, y = int(cx - s.width / 2), int(CHAO - s.height + dy)
    if com_reflexo:
        reflexo(im, s, x, y)
    im.alpha_composite(s, (x, y))
    return s, x, y

def borda_opaca(s, x, y, y0, y1, lado='dir'):
    """Ponta real do membro/corpo na faixa vertical [y0,y1] da tela."""
    a = s.getchannel('A')
    melhor = None
    for yy in range(max(0, y0 - y), min(s.height, y1 - y)):
        for xx in range(s.width):
            if a.getpixel((xx, yy)) > 40:
                v = x + xx
                if melhor is None or (v > melhor if lado == 'dir' else v < melhor):
                    melhor = v
    return melhor

def impacto(d, x, y, dir=1, cor=(250, 204, 21), forca=1.0):
    """Espelho do impactoEfeitos/desenharEfeitos 0.25.0: anel fino,
    lascas triangulares assimetricas, lente branca alongada,
    speedlines afiladas e particulas em risco com queda."""
    # anel de choque fino expandindo
    r = 42 * forca
    d.ellipse([x - r, y - r * 0.78, x + r, y + r * 0.78],
              outline=cor + (105,), width=2)
    # speedlines curtas afiladas
    for i in range(5):
        yy = y + random.uniform(-28, 28) * forca
        comp = random.uniform(38, 82) * forca
        bx = x - dir * random.uniform(8, 34)
        d.polygon([(bx + dir * comp, yy), (bx, yy - 2.4), (bx + dir * comp * 0.18, yy), (bx, yy + 2.4)],
                  fill=(255, 255, 255, 125))
    # lascas triangulares voando (cone assimetrico, com queda)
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
    # lascas do burst junto ao nucleo
    esc = 21 * forca
    for i in range(7):
        ang = -0.95 + i * 0.30 + math.sin(x * 0.37 + i * 2.39) * 0.16
        comp = esc * (1.45 + 0.7 * abs(math.sin(i * 1.31)))
        larg = esc * 0.17 * (1 - abs(i - 3) * 0.13)
        px, py = math.cos(ang), math.sin(ang)
        d.polygon([(x + dir * px * comp, y + py * comp),
                   (x - dir * py * larg, y + px * larg),
                   (x + dir * py * larg, y - px * larg)], fill=cor + (225,))
    # lente branca alongada + miolo na cor
    d.polygon([(x + dir * esc * 1.55, y), (x + dir * esc * 0.25, y - esc * 0.42),
               (x - dir * esc * 0.95, y), (x + dir * esc * 0.25, y + esc * 0.42)],
              fill=(255, 255, 255, 250))
    d.polygon([(x + dir * esc * 1.05, y), (x, y - esc * 0.20),
               (x - dir * esc * 0.55, y), (x, y + esc * 0.20)], fill=cor + (235,))
    # particulas em risco caindo
    for i in range(10):
        ang = random.uniform(-0.9, 0.7); dist = random.uniform(26, 80) * forca
        px = x + dir * math.cos(ang) * dist
        py = y + math.sin(ang) * dist + dist * 0.22
        d.line([px - dir * 9, py - 4, px, py], fill=cor + (220,), width=3)

def rodape(d, txt):
    d.text((24, 512), txt, font=fonte(16), fill=(220, 200, 255))

out = os.path.join(RAIZ, 'renders')

# ---- 84: Darkness soco encostando no Alex (pes no chao, impacto no contato)
im = fundo('bar', 0.36); d = ImageDraw.Draw(im, 'RGBA')
sombra(im, 305, 82); sombra(im, 585, 92)
dk, dx_, dy_ = por(im, 'guigo', 'soco', 305)
punho = borda_opaca(dk, dx_, dy_, 205, 255, 'dir')
# Alex recuando com pes plantados; peito encosta no punho
al, ax_, ay_ = por(im, 'alex', 'hit2', 585, flip=True)
peito = borda_opaca(al, ax_, ay_, 195, 260, 'esq')
# reposiciona: desenha de novo deslocado pra encostar (fundo ja tem o 1o;
# por isso montamos numa camada separada acima do fundo)
im = fundo('bar', 0.36); d = ImageDraw.Draw(im, 'RGBA')
desloc = (punho - 8) - peito
sombra(im, 305, 82); sombra(im, 585 + desloc, 92)
por(im, 'guigo', 'soco', 305)
por(im, 'alex', 'hit2', 585 + desloc, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
impacto(d, punho - 4, 228, dir=1, cor=(250, 204, 21), forca=1.0)
d.text((110, 112), '3 HITS', font=fonte(38), fill=(250, 204, 21))
hud(d, 'DARKNESS', 'ALEX')
rodape(d, 'ESPELHO 0.25.0 - impacto no contato real, Alex com pes no chao')
im.convert('RGB').save(f'{out}/84-luta-impacto-contato-real.png')
print('84 punho', punho, 'peito', peito, 'desloc', desloc)

# ---- 85: treino Mushi soco x Batuta guarda, caixas alinhadas
im = fundo('treino', 0.22); d = ImageDraw.Draw(im, 'RGBA')
sombra(im, 320, 94); sombra(im, 552, 112)
mu, mx_, my_ = por(im, 'mushi', 'soco', 320)
bt, bx_, by_ = por(im, 'rodolpho', 'bloquear', 552, flip=True)
camada = Image.new('RGBA', (960, 540), (0,0,0,0))
d = ImageDraw.Draw(camada, 'RGBA')
def caixa(cx, esc, larg_corpo, hurt_h=322, hit=None, membro=1.0):
    # hurtbox azul
    hw = 88 * esc * larg_corpo
    d.rectangle([cx - hw / 2, CHAO - (4 + hurt_h) * esc, cx + hw / 2, CHAO - 4 * esc],
                fill=(37, 99, 235, 62), outline=(59, 130, 246, 255), width=3)
    # pushbox verde
    pw = 80 * esc * larg_corpo
    d.rectangle([cx - pw / 2, CHAO - 252 * esc, cx + pw / 2, CHAO],
                fill=(34, 197, 94, 42), outline=(74, 222, 128, 255), width=3)
    if hit:
        x0, yb, w, h = hit
        dxv = 16 * 1.38
        d.rectangle([cx + dxv + x0 * membro * esc, CHAO - (yb + h) * esc,
                     cx + dxv + (x0 + w) * membro * esc, CHAO - yb * esc],
                    fill=(220, 38, 38, 88), outline=(239, 68, 68, 255), width=3)
caixa(320, ESC['mushi'], 1.06, hit=(34, 222, 80, 66), membro=1.22)
caixa(552, ESC['rodolpho'], 1.16, hurt_h=316)
im.alpha_composite(camada)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([232, 96, 728, 126], fill=(10, 5, 24, 215), outline=(59, 130, 246), width=2)
d.text((480, 111), 'HITBOX: azul hurtbox · vermelho hitbox · verde pushbox',
       font=fonte(16), fill=(255, 255, 255), anchor='mm')
hud(d, 'MUSHI', 'BATUTA')
rodape(d, 'ESPELHO 0.25.0 - treino: caixas alinhadas ao desenho')
im.convert('RGB').save(f'{out}/85-treino-hitbox-hurtbox-pushbox.png')
print('85 ok')

# ---- 86: elenco dos seis, sombra suave, Batuta mais alto
im = fundo('bar', 0.44); d = ImageDraw.Draw(im, 'RGBA')
d.text((480, 34), 'AQUELA GALERA', font=fonte(38), fill=(255, 255, 255), anchor='mm')
ordem = ['piu', 'nuscas', 'guigo', 'rodolpho', 'mushi', 'alex']
for i, ch in enumerate(ordem):
    cx = 95 + i * 154
    sombra(im, cx, 74, 135)
    por(im, ch, 'idle', cx, flip=(i >= 3), esc_extra=0.80)
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((cx, 492), NOME[ch], font=fonte(17), fill=(255, 255, 255), anchor='mm')
rodape(d, 'ESPELHO 0.25.0 - elenco, sombra suave, Batuta 1,20')
im.convert('RGB').save(f'{out}/86-elenco-seis-sombra-suave.png')
print('86 ok')

# ---- 87: magia chama/garra encostando na guarda do Batuta
im = fundo('bar', 0.36); d = ImageDraw.Draw(im, 'RGBA')
sombra(im, 285, 82); sombra(im, 700, 112)
dk, dx_, dy_ = por(im, 'guigo', 'especial', 285)
bt, bx_, by_ = por(im, 'rodolpho', 'bloquear', 700, flip=True)
guarda = borda_opaca(bt, bx_, by_, 205, 275, 'esq')
d = ImageDraw.Draw(im, 'RGBA')
# chama com a ponta (x+52) encostando na guarda; rastro atras
chama(d, guarda - 50, 212, dir=1, escala=1.12)
impacto(d, guarda - 2, 212, dir=1, cor=(192, 132, 252), forca=0.92)
hud(d, 'DARKNESS', 'BATUTA')
rodape(d, 'ESPELHO 0.25.0 - magia chama/garra no contato (sem bola roxa)')
im.convert('RGB').save(f'{out}/87-especial-magia-garra-contato.png')
print('87 guarda', guarda)

# ---- 88: K.O. - Alex caindo, burst no ultimo contato
im = fundo('bar', 0.38); d = ImageDraw.Draw(im, 'RGBA')
sombra(im, 300, 82); sombra(im, 620, 105, 120)
por(im, 'guigo', 'especial', 300)
al, ax_, ay_ = por(im, 'alex', 'cair2', 620, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
peito = borda_opaca(al, ax_, ay_, 300, 390, 'esq') or 520
impacto(d, peito + 26, 338, dir=1, cor=(250, 204, 21), forca=1.45)
d.text((480, 150), 'K.O.!', font=fonte(92), fill=(250, 204, 21),
       anchor='mm', stroke_width=4, stroke_fill=(90, 40, 0))
hud(d, 'DARKNESS', 'ALEX')
rodape(d, 'ESPELHO 0.25.0 - K.O.: hitstop 12f, burst no ultimo contato')
im.convert('RGB').save(f'{out}/88-ko-ultimo-contato.png')
print('88 peito', peito)
print('renders 84-88 ok')
