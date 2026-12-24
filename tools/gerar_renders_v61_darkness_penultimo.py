#!/usr/bin/env python3
"""Spoiler novo 257 Mobile: DARKNESS PENULTIMO DO ARCADE
0.47.0. Render-espelho com sprites reais (nao captura):
ordem final do Arcade -- penultima luta Darkness (garra)
-> chefao Assombrado (silhueta de olhos vermelhos).
Sprites aprovados intocados, Darkness magrinho e so
garra, sem raposa/bola roxa."""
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


def silhueta_assombrado(im):
    """Espelho do jogo: silhueta preta com contorno roxo e
    olho vermelho em fenda (sem sprite novo)."""
    alfa = im.split()[3]
    contorno = Image.new('RGBA', im.size, (139, 92, 246, 255))
    contorno.putalpha(alfa)
    corpo = Image.new('RGBA', im.size, (8, 4, 16, 255))
    corpo.putalpha(alfa)
    saida = Image.new('RGBA', (im.width + 8, im.height + 8),
                      (0, 0, 0, 0))
    for dx, dy in [(-3, 0), (3, 0), (0, -3), (0, 3),
                   (-2, -2), (2, -2), (-2, 2), (2, 2)]:
        saida.alpha_composite(contorno, (4 + dx, 4 + dy))
    saida.alpha_composite(corpo, (4, 4))
    d = ImageDraw.Draw(saida, 'RGBA')
    # rosto de perfil ja espelhado: olho em fenda vermelha
    ex, ey = round(im.width * 0.52) + 4, round(im.height * 0.125) + 4
    d.line([ex - 7, ey, ex + 7, ey - 2],
           fill=(255, 60, 60, 255), width=4)
    return saida


img = Image.open(CEN / 'terror.png').convert('RGBA')
img = img.resize((960, 540), Image.LANCZOS)
d = ImageDraw.Draw(img, 'RGBA')
d.rectangle([0, 0, 960, 540], fill=(5, 3, 12, 110))

d.text((480, 42), 'ARCADE — ORDEM FINAL', font=font(40),
       fill=(250, 204, 21, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
d.text((480, 82), 'amigos embaralhados  →  DARKNESS  →  ASSOMBRADO',
       font=font(20), fill=(255, 255, 255, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))

# cartoes: penultima (Darkness) -> chefao (Assombrado)
for x0, x1, cor in [(64, 424, (167, 139, 250, 255)),
                    (536, 896, (248, 113, 113, 255))]:
    d.rounded_rectangle([x0, 112, x1, 470], 18,
                        fill=(14, 7, 30, 225), outline=cor, width=4)

darkness = spr('guigo', 'soco', 258)
d.ellipse([166, 414, 322, 432], fill=(0, 0, 0, 150))
img.alpha_composite(darkness, (244 - darkness.width // 2, 424 - 258))

assombrado = silhueta_assombrado(
    ImageOps.mirror(spr('guigo', 'soco', 258)))
d = ImageDraw.Draw(img, 'RGBA')
d.ellipse([638, 414, 794, 432], fill=(0, 0, 0, 150))
img.alpha_composite(assombrado,
                    (716 - assombrado.width // 2, 424 - 262))
d = ImageDraw.Draw(img, 'RGBA')

# seta da ordem entre os cartoes
d.polygon([(440, 272), (492, 272), (492, 252), (526, 286),
           (492, 320), (492, 300), (440, 300)],
          fill=(250, 204, 21, 255), outline=(0, 0, 0, 255))

d.text((244, 142), 'PENÚLTIMA LUTA', font=font(27),
       fill=(196, 181, 253, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
d.text((244, 450), 'DARKNESS', font=font(30),
       fill=(255, 255, 255, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
d.text((716, 142), 'CHEFÃO FINAL', font=font(27),
       fill=(252, 165, 165, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))
d.text((716, 450), 'ASSOMBRADO', font=font(30),
       fill=(255, 255, 255, 255), anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0, 255))

cap = ('ESPELHO 0.47.0 — Arcade: Darkness é o penúltimo '
       'adversário, imediatamente antes do chefão Assombrado '
       '— não é captura')
d.rectangle([0, 510, 960, 540], fill=(12, 8, 20, 240))
fs = 15
while fs > 9 and d.textlength(cap, font=font(fs)) > 944:
    fs -= 1
d.text((480, 525), cap, font=font(fs),
       fill=(230, 210, 255, 255), anchor='mm')

saida = MOB / 'renders/257-darkness-penultimo-arcade.png'
img.convert('RGB').save(saida)
print(saida)
