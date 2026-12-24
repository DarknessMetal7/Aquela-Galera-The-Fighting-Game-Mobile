#!/usr/bin/env python3
"""Renders-espelho 503-505 (0.130.0): entrada
presa ao sair do app. Espelho conferido, nao
e captura do aparelho. Sprites aprovados,
sem redesenho."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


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


def sprite(im, pasta, pose, cx, base, altura=300,
           espelhar=False):
    p = SPR / pasta / 'skin1' / f'{pose}.png'
    s = Image.open(p).convert('RGBA')
    bbox = s.getbbox()
    if bbox:
        s = s.crop(bbox)
    larg = int(s.width * altura / s.height)
    s = s.resize((larg, altura), Image.LANCZOS)
    if espelhar:
        s = s.transpose(Image.FLIP_LEFT_RIGHT)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - larg // 3, base - 10,
               cx + larg // 3, base + 8],
              fill=(0, 0, 0, 130))
    im.paste(s, (cx - larg // 2, base - altura), s)


def texto(d, s, x, y, tam, cor, ancora='mm'):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def hud(d, nome1, pct1, nome2, pct2):
    for x0, pct, cor in [(70, pct1, (250, 204, 21)),
                         (570, pct2, (248, 113, 113))]:
        d.rounded_rectangle([x0, 28, x0 + 320, 52], 6,
                            outline=(255, 255, 255),
                            width=3)
        d.rounded_rectangle(
            [x0 + 3, 31, x0 + 3 + int(314 * pct), 49],
            5, fill=cor)
    texto(d, nome1, 70, 72, 20, (255, 255, 255), 'lm')
    texto(d, nome2, 890, 72, 20, (255, 255, 255), 'rm')
    texto(d, '60', 480, 46, 38, (250, 204, 21))


def rodape(d, s):
    d.rounded_rectangle([36, 488, 924, 528], 10,
                        outline=(250, 204, 21), width=2)
    texto(d, s, 480, 508, 19, (250, 204, 21))


def controles(d, aceso):
    # direcional em cruz (esquerda) + botoes (direita)
    cor_cruz = (109, 40, 217, 220) if aceso else \
        (20, 10, 38, 120)
    d.rectangle([91, 319, 149, 489], fill=cor_cruz,
                outline=(168, 85, 247), width=3)
    d.rectangle([35, 375, 205, 433], fill=cor_cruz,
                outline=(168, 85, 247), width=3)
    texto(d, '◀', 63, 404, 30, (255, 255, 255))
    for cx, rot, cor in [(690, 'GARRA', (239, 68, 68)),
                         (795, 'CHUTE', (56, 189, 248)),
                         (900, 'ESPECIAL',
                          (168, 85, 247))]:
        preench = cor if (aceso and rot == 'GARRA') \
            else (20, 10, 38)
        d.ellipse([cx - 40, 384, cx + 40, 464],
                  fill=preench, outline=cor, width=4)
        texto(d, rot, cx, 424, 14, (255, 255, 255))


# 503: voltou do app neutro, controles apagados
im, d = fundo()
hud(d, '▲ DARKNESS 100%', 1.0, '■ BATUTA 100%', 1.0)
texto(d, 'VOLTOU DO APP: NEUTRO (0.130.0)',
      480, 112, 27, (250, 204, 21))
sprite(im, 'guigo', 'idle', 330, 470, 300)
sprite(im, 'rodolpho', 'idle', 660, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
controles(d, aceso=False)
texto(d, 'antes: defendendo preso, GARRA acesa sem dedo',
      480, 150, 19, (248, 113, 113))
rodape(d, 'sair limpa toque + físico + analógico')
im.save(RAIZ / 'renders/503-volta-neutro.png')

# 504: matriz do que zera ao sair
im, d = fundo()
texto(d, 'AO SAIR DO APP, ZERA TUDO (0.130.0)',
      480, 56, 28, (250, 204, 21))
linhas = [
    ('toque (ponteiros/direções)', True),
    ('controle físico + analógico', True),
    ('buffer de golpe (8f)', True),
    ('janela do dash (toque duplo)', True),
    ('leitor do SUPER (passo/janela)', True),
    ('pausa dentro do jogo', False),
]
for i, (rot, zera) in enumerate(linhas):
    y = 120 + i * 56
    d.rounded_rectangle([150, y - 24, 810, y + 24], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 180, y, 21, (255, 255, 255), 'lm')
    texto(d, 'ZERA' if zera else 'FICA COMO SEMPRE',
          780, y, 20,
          (74, 222, 128) if zera else (250, 204, 21),
          'rm')
rodape(d, 'janela de fração de segundo não dura minutos')
im.save(RAIZ / 'renders/504-entrada-matriz.png')

# 505: antes/depois dedo + tecla na mesma acao
im, d = fundo()
hud(d, '▲ DARKNESS 100%', 1.0, '■ ALEX 100%', 1.0)
texto(d, 'DEDO + TECLA NA MESMA AÇÃO (0.130.0)',
      480, 112, 27, (250, 204, 21))
sprite(im, 'guigo', 'bloquear', 300, 470, 300)
sprite(im, 'alex', 'idle', 680, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
controles(d, aceso=True)
texto(d, 'antes: limpar o físico apagava a ação do dedo',
      480, 150, 19, (248, 113, 113))
rodape(d, 'agora: cada fonte só solta o que ela segurou')
im.save(RAIZ / 'renders/505-dedo-tecla-antes-agora.png')
print('renders 503-505 ok')
