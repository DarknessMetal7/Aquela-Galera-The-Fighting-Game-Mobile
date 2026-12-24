#!/usr/bin/env python3
"""Renders-espelho 494-496 (0.127.0): attract
paridade defensiva. Espelho conferido, nao e captura
do aparelho. Sprites aprovados, sem redesenho."""
import math
import pathlib
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def fonte(tam, bold=True):
    return ImageFont.truetype(FB if bold else FR, tam)


def fundo():
    im = Image.new('RGB', (960, 540), (13, 6, 28))
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(540):
        c = (13 + y // 28, 6, 28 + y // 18)
        d.line([(0, y), (960, y)], fill=c)
    # lua crescente + estrelas
    d.ellipse([790, 36, 884, 130], fill=(226, 232, 240))
    d.ellipse([762, 24, 856, 118], fill=(16, 7, 32))
    for i in range(70):
        x = (i * 137) % 950 + 5
        y = (i * 89) % 300 + 8
        d.ellipse([x, y, x + 2, y + 2],
                  fill=(216, 180, 254, 150))
    # predios + chao
    for i, (x, h) in enumerate([(0, 190), (110, 250),
                                (640, 220), (790, 280),
                                (900, 180)]):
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


def onda(d, x0, x1, cy, cor, amp=26):
    pts = []
    for x in range(x0, x1):
        u = (x - x0) / max(1, x1 - x0)
        y = cy + math.sin(u * 22) * amp * math.sin(
            math.pi * u)
        pts.append((x, y))
    d.line(pts, fill=cor, width=4)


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



# 494: demo com defesa dos dois lados (esquiva/MAX)
im, d = fundo()
hud(d, '■ DARKNESS 72%', 0.72, '▲ BATUTA 64%', 0.64)
texto(d, 'DEMO: DEFESA DOS DOIS LADOS (0.127.0)',
      480, 112, 27, (250, 204, 21))
sprite(im, 'guigo', 'bloquear', 300, 470, 300)
sprite(im, 'rodolpho', 'especial', 680, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'DEMO · TOQUE PARA JOGAR', 480, 150, 18,
      (216, 180, 254))
texto(d, 'esquiva · MAX · reversal · escape',
      480, 360, 19, (216, 180, 254))
rodape(d, 'CPU da esquerda agora defende igual à da direita')
im.save(RAIZ / 'renders/494-attract-defesa-dois-lados.png')

# 495: matriz das 9 decisoes
im, d = fundo()
texto(d, 'AS 9 DECISÕES DEFENSIVAS DA CPU (0.127.0)',
      480, 44, 27, (250, 204, 21))
turma = [('guigo', 'DARKNESS'), ('rodolpho', 'BATUTA'),
         ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
         ('mushi', 'MUSHI'), ('alex', 'ALEX')]
for i, (pasta, nome) in enumerate(turma):
    cx = 95 + i * 155
    sprite(im, pasta, 'bloquear', cx, 430, 250)
    d = ImageDraw.Draw(im, 'RGBA')
    texto(d, nome, cx, 452, 17, (255, 255, 255))
texto(d, 'cancela-defesa · rec. aérea · esquiva · MAX',
      480, 92, 20, (216, 180, 254))
texto(d, 'rolamento · reversal · escape · cruzado · punição',
      480, 122, 20, (216, 180, 254))
rodape(d, 'antes só a direita sorteava — agora a demo inteira')
im.save(RAIZ / 'renders/495-attract-nove-decisoes.png')

# 496: antes/agora CPU 2x
im, d = fundo()
texto(d, 'ATTRACT: CPU DA DIREITA RODAVA 2x (0.127.0)',
      480, 40, 27, (250, 204, 21))
for x0, titulo, cor in [(36, 'ANTES', (216, 180, 254)),
                        (500, 'AGORA', (250, 204, 21))]:
    d.rounded_rectangle([x0, 76, x0 + 424, 462], 14,
                        fill=(20, 10, 40, 220),
                        outline=cor, width=2)
    texto(d, titulo, x0 + 212, 100, 24, cor)
sprite(im, 'piu', 'idle', 170, 400, 240)
sprite(im, 'nuscas', 'bloquear', 640, 400, 240)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'entradaCpu 2x por quadro', 248, 416, 18,
      (255, 255, 255))
texto(d, 'reação no dobro da velocidade', 248, 440,
      16, (248, 113, 113))
texto(d, 'entradaCpu 1x por quadro', 712, 416, 18,
      (255, 255, 255))
texto(d, 'demo no ritmo da luta de verdade', 712,
      440, 16, (250, 204, 21))
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 508, 17, (216, 180, 254))
im.save(RAIZ / 'renders/496-attract-cpu-antes-agora.png')
print('494-496 ok')
