#!/usr/bin/env python3
"""Renders-espelho 566-568 (0.151.0): desenho novo
do resto do corpo dos seis (correr/agachar/
bloquear/virar/dash/esquiva/tonto) (Darkness D,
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
FATOR = {'correr3': 0.966, 'bloquear': 1.016,
         'agachar3': 0.873, 'esquiva2': 0.907,
         'tonto': 1.0, 'dash2': 0.832}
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


# 566: os seis correndo (sprint novo q3, altura
# normalizada igual pra todos)
im, d = fundo()
seis = [('guigo', 'DARKNESS D'), ('rodolpho', 'BATUTA D'),
        ('nuscas', 'NUSCAS D'), ('alex', 'ALEX D'),
        ('piu', 'PIU C'), ('mushi', 'MUSHI E')]
for i, (pasta, rotulo) in enumerate(seis):
    cx = 82 + i * 160
    desenha(im, pose(pasta, 'correr3'), cx, 470,
            altura_de('correr3', 0.82), pasta)
    texto(d, rotulo, cx, 500, 15, (216, 180, 254))
texto(d, 'CORRER NOVO DOS SEIS — SPRINT DESENHADO',
      480, 44, 25, (255, 255, 255))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 76, 15, (196, 181, 253))
im.save(RAIZ / 'renders/566-corpo2-correr-seis.png')

# 567: luta -- Darkness dash aereo, Batuta
# bloqueando em pe, Nuscas tonto
im, d = fundo()
desenha(im, pose('guigo', 'dash2'), 270, 400,
        altura_de('dash2'), 'guigo')
desenha(im, pose('rodolpho', 'bloquear',
                 espelhar=True), 620, 470,
        altura_de('bloquear'), 'rodolpho')
desenha(im, pose('nuscas', 'tonto', espelhar=True),
        830, 470, altura_de('tonto'), 'nuscas')
texto(d, 'DASH / BLOQUEAR / TONTO — DESENHO NOVO',
      480, 44, 25, (255, 255, 255))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 76, 15, (196, 181, 253))
im.save(RAIZ / 'renders/567-corpo2-dash-bloquear-tonto.png')

# 568: antes/agora (bloquear2 do Darkness com bola
# roxa -> garra aberta; agachar do Mushi)
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-antes-v151-corpo2.zip')


def pose_antes(pasta, nome):
    dados = antes_zip.read(f'{pasta}/skin1/{nome}.png')
    return Image.open(io.BytesIO(dados)).convert('RGBA')


im, d = fundo()
d.line([(480, 90), (480, 470)], fill=(139, 92, 246),
       width=3)
desenha(im, pose_antes('guigo', 'bloquear2'), 150,
        470, int(348 * 1.02 * 0.97), 'guigo')
desenha(im, pose_antes('mushi', 'agachar'), 370,
        470, int(348 * 1.02 * 0.72), 'mushi')
desenha(im, pose('guigo', 'bloquear2'), 610, 470,
        int(348 * 1.02 * 1.036), 'guigo')
desenha(im, pose('mushi', 'agachar'), 830, 470,
        int(348 * 1.02 * 0.875), 'mushi')
texto(d, 'ANTES (pose antiga)', 240, 44, 21,
      (252, 165, 165))
texto(d, 'AGORA (desenho das folhas)', 720, 44, 21,
      (134, 239, 172))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 512, 15, (196, 181, 253))
im.save(RAIZ / 'renders/568-corpo2-antes-agora.png')
print('renders 566-568 gerados')
