#!/usr/bin/env python3
"""Renders-espelho 569-571 (0.152.0): SOMBRA bloqueado
na selecao, desbloqueio na vitoria do Arcade e
selecao liberada com contador. Espelho com sprites
reais do jogo (silhueta do chefao = idle do Darkness
escurecido + olhos vermelhos, igual ao motor), nao e
captura do aparelho. Guardados, nao mostrar ainda
(Regra das 3 imagens/3h e sono 00:00-06:40)."""
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def fonte(tam, negrito=True):
    return ImageFont.truetype(FB if negrito else FR, tam)


def fundo():
    im = Image.new('RGB', (960, 540), (13, 6, 28))
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(540):
        d.line([(0, y), (960, y)],
               fill=(13 + y // 28, 6, 28 + y // 18))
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
    d.text((480, 512), 'render-espelho, não é captura '
           'do aparelho', font=fonte(15, False),
           fill=(200, 180, 230), anchor='mm')
    return im, d


def sprite(pasta, pose, altura):
    im = Image.open(SPR / pasta / 'skin1' /
                    (pose + '.png')).convert('RGBA')
    esc = altura / im.height
    return im.resize((int(im.width * esc), altura),
                     Image.NEAREST)


def silhueta(altura):
    base = sprite('guigo', 'idle', altura)
    alfa = base.getchannel('A')
    corpo = Image.new('RGBA', base.size, (6, 3, 14, 0))
    corpo.putalpha(alfa)
    cont = Image.new('RGBA', base.size, (92, 40, 150, 0))
    cont.putalpha(alfa)
    tela = Image.new('RGBA',
                     (base.width + 8, base.height + 8),
                     (0, 0, 0, 0))
    for dx, dy in [(0, 4), (8, 4), (4, 0), (4, 8)]:
        tela.paste(cont, (dx, dy), cont)
    tela.paste(corpo, (4, 4), corpo)
    d = ImageDraw.Draw(tela)
    ey = 4 + altura * (1 - 0.918)
    ex = 4 + base.width * 0.63
    for sgn in (-1, 1):
        d.line([ex + sgn * 13 - 10, ey - 3,
                ex + sgn * 13 + 10, ey + 4],
               fill=(255, 60, 60, 255), width=6)
    return tela


def colar(im, figura, cx, base):
    im.paste(figura, (int(cx - figura.width / 2),
                      int(base - figura.height)), figura)


# 569: selecao com Sombra bloqueado
im, d = fundo()
d.text((480, 44), 'ARCADE SOLO · ESCOLHA O 1º DO SEU TIME',
       font=fonte(17), fill=(216, 180, 254), anchor='mm')
d.text((480, 74), 'Arcade zerado: 0 vezes · SOMBRA '
       'bloqueado: zere o Arcade', font=fonte(16, False),
       fill=(200, 180, 230), anchor='mm')
colar(im, silhueta(330), 250, 468)
d.rounded_rectangle([132, 250, 368, 302], 10,
                    fill=(26, 4, 10), outline=(239, 68, 68),
                    width=3)
d.text((250, 270), 'BLOQUEADO', font=fonte(23),
       fill=(248, 113, 113), anchor='mm')
d.text((250, 292), 'zere o Arcade pra liberar',
       font=fonte(14, False), fill=(255, 255, 255),
       anchor='mm')
d.text((250, 428), 'SOMBRA', font=fonte(36),
       fill=(255, 255, 255), anchor='mm')
d.text((250, 456), 'bloqueado até zerar o Arcade',
       font=fonte(14, False), fill=(216, 180, 254),
       anchor='mm')
# gradezinha com celula travada
pastas = ['guigo', 'rodolpho', 'nuscas', 'piu',
          'mushi', 'alex']
for i, pasta in enumerate(pastas):
    x = 520 + (i % 3) * 110
    y = 130 + (i // 3) * 150
    d.rectangle([x, y, x + 96, y + 136],
                fill=(24, 10, 46), outline=(220, 228, 255),
                width=2)
    colar(im, sprite(pasta, 'idle', 130), x + 48, y + 134)
x, y = 520, 430
d.rectangle([x, y, x + 96, y + 36], fill=(24, 10, 46),
            outline=(250, 204, 21), width=3)
d.text((x + 48, y + 18), 'SOMBRA (travado)', font=fonte(16),
       fill=(250, 204, 21), anchor='mm')
im.save(RAIZ / 'renders/569-sombra-bloqueado-selecao.png')

# 570: vitoria do Arcade desbloqueando
im, d = fundo()
d.text((480, 60), 'CAMPEÃO!', font=fonte(42),
       fill=(250, 204, 21), anchor='mm')
d.text((480, 104), '1 VS 1 · SOLO · DARKNESS · 012345 PTS',
       font=fonte(19), fill=(255, 255, 255), anchor='mm')
d.text((480, 140), 'SOMBRA LIBERADO! Agora ele é '
       'jogável nos modos.', font=fonte(22),
       fill=(134, 239, 172), anchor='mm')
colar(im, sprite('guigo', 'vitoria', 300), 330, 468)
colar(im, silhueta(300), 640, 468)
d.text((330, 440), 'DARKNESS', font=fonte(19),
       fill=(250, 204, 21), anchor='mm')
d.text((640, 440), 'SOMBRA', font=fonte(19),
       fill=(134, 239, 172), anchor='mm')
im.save(RAIZ / 'renders/570-sombra-desbloqueado-vitoria.png')

# 571: selecao depois de zerar (liberado + contador)
im, d = fundo()
d.text((480, 44), 'ARCADE SOLO · ESCOLHA O 1º DO SEU TIME',
       font=fonte(17), fill=(216, 180, 254), anchor='mm')
d.text((480, 74), 'Arcade zerado: 1 vez · SOMBRA '
       'jogável liberado', font=fonte(16, False),
       fill=(200, 180, 230), anchor='mm')
colar(im, silhueta(330), 480, 468)
d.text((480, 428), 'SOMBRA', font=fonte(36),
       fill=(255, 255, 255), anchor='mm')
d.text((480, 456), 'O Chefão · Sombra que Copia',
       font=fonte(14, False), fill=(216, 180, 254),
       anchor='mm')
im.save(RAIZ / 'renders/571-sombra-liberado-selecao.png')
print('renders 569-571 ok')
