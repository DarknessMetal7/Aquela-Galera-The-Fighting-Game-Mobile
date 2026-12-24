#!/usr/bin/env python3
"""Renders-espelho 563-565 (0.150.0): desenho novo
de andar/pular/apanhar/cair dos seis (Darkness D,
Batuta D, Nuscas D, Alex D, Piu C, Mushi E).
Espelho conferido com os sprites reais do jogo na
escala/ancora do motor (altura 348 x alturaEscala
1,02 x fatorPose, largura x larguraEscala de cada
lutador, centro nos pes/base), nao e captura do
aparelho. Guardados, nao mostrar ainda (Regra das
3 imagens/3h e sono 00:00-06:40)."""
import io
import pathlib
import zipfile

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FATOR = {'andar': 1.0, 'andar3': 1.0, 'pular': 0.939,
         'pular4': 1.009, 'hit': 0.930, 'hit5': 0.864,
         'cair': 0.484, 'cair2': 0.766}
LARGURA_ESCALA = {'guigo': 1.0, 'rodolpho': 0.7336,
                  'nuscas': 0.8204, 'piu': 0.8204,
                  'mushi': 0.7102, 'alex': 0.6931}


def fonte(tam):
    return ImageFont.truetype(FB, tam)


def fundo():
    im = Image.new('RGB', (960, 540), (13, 6, 28))
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(540):
        c = (13 + y // 28, 6, 28 + y // 18)
        d.line([(0, y), (960, y)], fill=c)
    d.ellipse([790, 36, 884, 130], fill=(226, 232, 240))
    d.ellipse([762, 24, 856, 118], fill=(16, 7, 32))
    for i in range(70):
        x = (i * 137) % 950 + 5
        y = (i * 89) % 300 + 8
        d.ellipse([x, y, x + 2, y + 2],
                  fill=(216, 180, 254, 150))
    for x, h in [(0, 190), (110, 250), (640, 220),
                 (790, 280), (900, 180)]:
        d.rectangle([x, 470 - h, x + 105, 470],
                    fill=(24, 14, 44))
        for j in range(14):
            wx = x + 12 + (j % 3) * 30
            wy = 470 - h + 18 + (j // 3) * 38
            d.rectangle([wx, wy, wx + 13, wy + 17],
                        fill=(250, 204, 21, 90))
    d.rectangle([0, 468, 960, 540], fill=(18, 9, 36))
    d.line([(0, 468), (960, 468)],
           fill=(139, 92, 246), width=3)
    return im, d


def desenha(im, sprite, cx, base, altura, pasta):
    larg = int(sprite.width * altura / sprite.height *
               LARGURA_ESCALA[pasta])
    s = sprite.resize((max(1, larg), altura), Image.LANCZOS)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 70, base - 10, cx + 70, base + 8],
              fill=(0, 0, 0, 130))
    im.paste(s, (cx - larg // 2, base - altura), s)


def pose(pasta, nome, espelhar=False):
    s = Image.open(
        SPR / pasta / 'skin1' / f'{nome}.png'
    ).convert('RGBA')
    if espelhar:
        s = s.transpose(Image.FLIP_LEFT_RIGHT)
    return s


def texto(d, s, x, y, tam, cor, ancora='mm'):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def altura_de(nome, escala=1.0):
    return int(348 * 1.02 * FATOR.get(nome, 1.0) * escala)


# 563: os seis andando (quadro q3 do andar novo,
# altura normalizada igual pra todos)
im, d = fundo()
seis = [('guigo', 'DARKNESS D'), ('rodolpho', 'BATUTA D'),
        ('nuscas', 'NUSCAS D'), ('alex', 'ALEX D'),
        ('piu', 'PIU C'), ('mushi', 'MUSHI E')]
for i, (pasta, rotulo) in enumerate(seis):
    cx = 82 + i * 160
    desenha(im, pose(pasta, 'andar3'), cx, 470,
            altura_de('andar3', 0.82), pasta)
    texto(d, rotulo, cx, 500, 15, (216, 180, 254))
texto(d, 'ANDAR NOVO DOS SEIS — ALTURA NORMALIZADA',
      480, 44, 25, (255, 255, 255))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 76, 15, (196, 181, 253))
im.save(RAIZ / 'renders/563-corpo-andar-seis.png')

# 564: luta -- Darkness no topo do pulo, Batuta
# apanhando forte e Nuscas caido no chao
im, d = fundo()
desenha(im, pose('guigo', 'pular'), 300, 330,
        altura_de('pular'), 'guigo')
desenha(im, pose('rodolpho', 'hit', espelhar=True),
        610, 470, altura_de('hit'), 'rodolpho')
desenha(im, pose('nuscas', 'cair'), 790, 470,
        altura_de('cair'), 'nuscas')
for dx, dy, comp in [(0, 0, 46), (-14, -30, 34),
                     (-14, 30, 34), (16, -18, 28)]:
    d.line([(470 + dx, 210 + dy),
            (470 + dx + comp, 210 + dy)],
           fill=(250, 204, 21), width=5)
texto(d, 'PULAR / APANHAR / CAIR — DESENHO NOVO',
      480, 44, 25, (255, 255, 255))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 76, 15, (196, 181, 253))
im.save(RAIZ / 'renders/564-corpo-pular-apanhar-cair.png')

# 565: antes/agora (andar do Darkness e cair do
# Mushi, recombinacao fina -> desenho das folhas)
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-antes-v150-corpo.zip')


def pose_antes(pasta, nome):
    dados = antes_zip.read(f'{pasta}/skin1/{nome}.png')
    return Image.open(io.BytesIO(dados)).convert('RGBA')


im, d = fundo()
d.line([(480, 90), (480, 470)], fill=(139, 92, 246),
       width=3)
desenha(im, pose_antes('guigo', 'andar'), 150, 470,
        int(348 * 1.02 * 0.99), 'guigo')
desenha(im, pose_antes('mushi', 'cair2'), 370, 470,
        int(348 * 1.02 * 0.55), 'mushi')
desenha(im, pose('guigo', 'andar'), 610, 470,
        altura_de('andar'), 'guigo')
desenha(im, pose('mushi', 'cair2'), 830, 470,
        altura_de('cair2'), 'mushi')
texto(d, 'ANTES (recombinação fina)', 240, 44, 21,
      (252, 165, 165))
texto(d, 'AGORA (desenho das folhas)', 720, 44, 21,
      (134, 239, 172))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 512, 15, (196, 181, 253))
im.save(RAIZ / 'renders/565-corpo-antes-agora.png')
print('renders 563-565 gerados')
