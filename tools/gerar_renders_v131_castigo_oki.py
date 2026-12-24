#!/usr/bin/env python3
"""Renders-espelho 506-508 (0.131.0): CPU le o
castigo e o oki. Espelho conferido, nao e
captura do aparelho. Sprites aprovados, sem
redesenho."""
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


# 506: castigo -- Piu tonto, Darkness cobra de garra
im, d = fundo()
hud(d, '▲ PIU 38%', 0.38, '■ DARKNESS 82%', 0.82)
texto(d, 'CASTIGO LIDO (0.131.0)', 480, 112, 27,
      (250, 204, 21))
sprite(im, 'piu', 'idle', 330, 470, 300)
sprite(im, 'guigo', 'especial', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
for cx, cy in [(292, 178), (330, 162), (362, 182)]:
    texto(d, '★', cx, cy, 24, (250, 204, 21))
texto(d, 'tonto/guarda quebrada: corre e cobra com o kit',
      480, 150, 19, (74, 222, 128))
rodape(d, 'conta de frames fecha? cobra. não fecha? guarda')
im.save(RAIZ / 'renders/506-castigo-lido.png')

# 507: oki -- Mushi caido, Batuta plantado na banda
im, d = fundo()
hud(d, '▲ MUSHI 55%', 0.55, '■ BATUTA 70%', 0.70)
texto(d, 'OKI PLANTADO (0.131.0)', 480, 112, 27,
      (250, 204, 21))
sprite(im, 'mushi', 'cair', 300, 470, 115)
sprite(im, 'rodolpho', 'bloquear', 610, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.line([(440, 462), (540, 462)], fill=(74, 222, 128),
       width=4)
texto(d, '155–180px', 490, 438, 18, (74, 222, 128))
texto(d, 'antes: atacava o caído no vazio e apanhava levantando',
      480, 150, 19, (248, 113, 113))
rodape(d, 'planta seguindo o rolamento, guarda no levantar')
im.save(RAIZ / 'renders/507-oki-plantado.png')

# 508: matriz das chances e regras
im, d = fundo()
texto(d, 'UMA DECISÃO POR EPISÓDIO (0.131.0)', 480, 56,
      28, (250, 204, 21))
linhas = [
    ('castigo (tonto/guarda quebrada)', '30 / 55 / 80%'),
    ('oki (caído/levantando)', '25 / 50 / 75%'),
    ('chefão', 'um degrau acima'),
    ('treino / desafios / PvP', 'não sorteia'),
    ('attract (dois lados)', 'lê igual'),
    ('não leu', 'IA normal de sempre'),
]
for i, (rot, val) in enumerate(linhas):
    y = 120 + i * 56
    d.rounded_rectangle([130, y - 24, 830, y + 24], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 160, y, 21, (255, 255, 255), 'lm')
    texto(d, val, 800, y, 20, (74, 222, 128), 'rm')
rodape(d, 'fácil / normal / difícil — nunca sempre')
im.save(RAIZ / 'renders/508-castigo-oki-matriz.png')
print('renders 506-508 ok')
