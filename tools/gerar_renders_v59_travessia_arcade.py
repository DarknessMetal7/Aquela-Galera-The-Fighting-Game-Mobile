#!/usr/bin/env python3
"""Spoilers novos 252-253 Mobile: TRAVESSIA DO ARCADE
0.45.0. Renders-espelho com sprites reais (nao captura):
252 tela de vitoria do time campeao 3v3 depois do chefao
(botao FINAL, sem piscar o Assombrado), 253 ending do
lider + pontos antes da tabela de pontuacoes. Sprites
aprovados intocados, Darkness magrinho, sem raposa."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
SPR = MOB / 'app/src/main/assets/sprites'
CEN = MOB / 'app/src/main/assets/cenarios'


def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()


def spr(pasta, pose, alt):
    im = Image.open(SPR / pasta / 'skin1' / f'{pose}.png')
    im = im.convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * alt / im.height), alt),
                     Image.LANCZOS)


def fundo(nome):
    img = Image.open(CEN / nome).convert('RGBA')
    img = img.resize((960, 540), Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 0, 960, 540], fill=(5, 3, 12, 95))
    return img


def legenda(img, cap):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, 510, 960, 540], fill=(12, 8, 20, 235))
    fs = 15
    while fs > 9 and d.textlength(cap, font=font(fs)) > 944:
        fs -= 1
    d.text((480, 525), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img


def botao(d, r, texto, destaque=False, fs=26):
    d.rounded_rectangle(r, 12,
                        fill=(109, 40, 217, 255) if destaque
                        else (20, 10, 38, 230),
                        outline=(250, 204, 21, 255), width=3)
    d.text(((r[0] + r[2]) / 2, (r[1] + r[3]) / 2), texto,
           font=font(fs), fill=(255, 255, 255, 255), anchor='mm')


# 252: campeao 3v3 (venceu o chefao), time em pe, FINAL
img = fundo('bar.png')
d = ImageDraw.Draw(img, 'RGBA')
d.text((480, 52), 'CAMPEÃO!', font=font(44),
       fill=(250, 204, 21, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
d.text((480, 94), '3 CONTRA 3 · DARKNESS → BATUTA → PIU · '
       '020000 PTS', font=font(21), fill=(255, 255, 255, 255),
       anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0, 255))
for pasta, nome, x in [('guigo', 'DARKNESS', 240),
                       ('rodolpho', 'BATUTA', 480),
                       ('piu', 'PIU', 720)]:
    im = spr(pasta, 'vitoria', 225)
    d.ellipse([x - 78, 412, x + 78, 430], fill=(0, 0, 0, 140))
    img.alpha_composite(im, (x - im.width // 2, 420 - 225))
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((x, 442), nome, font=font(19),
           fill=(250, 204, 21, 255), anchor='mm',
           stroke_width=2, stroke_fill=(0, 0, 0, 255))
botao(d, [32, 458, 244, 502], 'TROCAR TIMES', fs=20)
botao(d, [280, 458, 680, 502], 'FINAL ▶', destaque=True)
botao(d, [716, 458, 928, 502], 'MENU')
img = legenda(img, 'ESPELHO 0.45.0 — campeão 3v3 depois do '
              'chefão Assombrado: FINAL, MENU e TROCAR TIMES '
              'levam ao ending — não é captura')
img.convert('RGB').save(MOB / 'renders/252-travessia-campeao-3v3.png')
print('252')

# 253: ending do lider + pontos (depois vem pontuacoes)
img = fundo('terror.png')
im = spr('guigo', 'vitoria', 330)
d = ImageDraw.Draw(img, 'RGBA')
d.ellipse([150, 478, 326, 496], fill=(0, 0, 0, 140))
img.alpha_composite(im, (238 - im.width // 2, 488 - 330))
d = ImageDraw.Draw(img, 'RGBA')
d.rounded_rectangle([416, 44, 932, 438], 18,
                    fill=(14, 7, 30, 232),
                    outline=(139, 92, 246, 255), width=3)
d.text((674, 88), 'FINAL', font=font(42),
       fill=(250, 204, 21, 255), anchor='mm')
d.text((674, 128), 'DARKNESS OF THE MOON', font=font(26),
       fill=(255, 255, 255, 255), anchor='mm')
linhas = ['Darkness Of The Moon, garras das trevas,',
          'cabelão cacheado roxo ao vento da arena.',
          'Estalou os dedos, ansioso até o fim,',
          'e venceu pelo sonho de dez anos atrás:',
          'os amigos todos juntos, no mesmo jogo.']
for i, linha in enumerate(linhas):
    d.text((452, 196 + i * 36), linha, font=font(20),
           fill=(255, 255, 255, 255), anchor='lm')
d.text((674, 406), 'PONTOS DO ARCADE: 029000', font=font(20),
       fill=(250, 204, 21, 255), anchor='mm')
d.text((480, 452), 'OBRIGADO POR JOGAR!', font=font(28),
       fill=(255, 255, 255, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
botao(d, [352, 466, 608, 504], 'CONTINUAR ▶', destaque=True)
img = legenda(img, 'ESPELHO 0.45.0 — ending do líder do time '
              'depois do chefão; CONTINUAR abre as pontuações '
              'e as iniciais do recorde — não é captura')
img.convert('RGB').save(MOB / 'renders/253-travessia-ending-pontos.png')
print('253')
