#!/usr/bin/env python3
"""Spoilers 221 Mobile / 100 R36S: RESPINGO ROXO LIMPO
(Mobile 0.34.1 / R36S v1.10.1).

Bug do Guigo no render 217 (painel ATIVO): particulas roxas
soltas do sprite guigo/soco respingavam sobre o rosto do Alex
(bloquear espelhado). Aqui, com os sprites limpos
(tools/limpar_respingo_roxo_guigo.py): painel 1, garra ativa
encostando na GUARDA (antebracos cruzados) do Alex, rosto
inteiro livre, sem respingo; painel 2, especial com o arco
das garras limpo (sem particula solta) chegando na guarda,
rosto livre tambem. Renders-espelho com sprites reais, nao
captura de aparelho, sem faisca flutuante nem borrao."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
SPR = MOB / 'app/src/main/assets/sprites'
CEN = MOB / 'app/src/main/assets/cenarios/bar.png'
FATOR = {'soco': .92, 'especial': .97, 'bloquear': .97}


def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()


def spr(pasta, pose, alt):
    im = Image.open(SPR / pasta / 'skin1' / f'{pose}.png').convert('RGBA')
    alt = round(alt * FATOR.get(pose, 1.0))
    return im.resize((round(im.width * alt / im.height), alt),
                     Image.LANCZOS)


def hud(img):
    d = ImageDraw.Draw(img, 'RGBA')
    W = img.width
    d.rectangle([24, 18, W // 2 - 46, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W // 2 + 46, 18, W - 24, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W // 2 - 38, 12, W // 2 + 38, 58],
                fill=(15, 10, 25, 255),
                outline=(255, 200, 40, 255), width=3)
    d.text((W // 2, 35), '60', font=font(26),
           fill=(255, 255, 255, 255), anchor='mm')
    for nome, pasta, lado in [('DARKNESS', 'guigo', 0),
                              ('ALEX', 'alex', 1)]:
        x = 24 if lado == 0 else W - 88
        d.rectangle([x, 48, x + 64, 112], fill=(26, 12, 48, 255),
                    outline=(255, 200, 40, 255) if lado == 0
                    else (240, 60, 60, 255), width=3)
        im = Image.open(SPR / pasta / 'skin1/idle.png').convert('RGBA')
        im = im.crop(im.getbbox())
        rosto = im.crop((int(im.width * 0.35), 0, im.width,
                         int(im.height * 0.30)))
        rosto = ImageOps.fit(rosto, (58, 58))
        if lado:
            rosto = ImageOps.mirror(rosto)
        img.alpha_composite(rosto, (x + 3, 51))
        tx = 96 if lado == 0 else W - 96
        d.text((tx, 62), nome, font=font(24),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm', stroke_width=2,
               stroke_fill=(0, 0, 0, 255))


def cena(W, Hh, cap):
    """2 paineis: GARRA ATIVA na guarda -> ESPECIAL arco limpo.
    Alex de bloquear espelhado nos dois, rosto livre."""
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA')
    chao = Hh - 58
    alt = int(Hh * (0.56 if W >= 800 else 0.50))
    paineis = [('GARRA ATIVA', 'soco'), ('ESPECIAL', 'especial')]
    for i, (rotulo, pose) in enumerate(paineis):
        cx = W * (i + 0.5) / 2
        if i:
            x = W // 2
            d.line([x, 122, x, chao + 14],
                   fill=(255, 200, 40, 160), width=3)
        tw = 150 if W >= 800 else 124
        d.rounded_rectangle([cx - tw / 2, 120, cx + tw / 2, 148], 8,
                            fill=(15, 10, 25, 225),
                            outline=(255, 200, 40, 255), width=2)
        d.text((cx, 134), rotulo, font=font(17 if W >= 800 else 14),
               fill=(255, 255, 255, 255), anchor='mm')
        ia = spr('guigo', pose, alt)
        ib = ImageOps.mirror(spr('alex', 'bloquear', alt))
        # contato na guarda: ponta da garra/arco encosta nos
        # antebracos cruzados do Alex, longe do rosto dele
        if W >= 800:  # Mobile 960: encosta na guarda, rosto livre
            dxa, dxb = ((0.100, 0.090) if pose == 'soco'
                        else (0.107, 0.097))
        else:         # R36S 640: idem, escala menor
            dxa, dxb = ((0.115, 0.105) if pose == 'soco'
                        else (0.125, 0.115))
        xa = int(cx - W * dxa) - ia.width // 2
        xb = int(cx + W * dxb) - ib.width // 2
        for im, x in [(ia, xa), (ib, xb)]:
            d.ellipse([x + im.width // 5, chao - 6,
                       x + 4 * im.width // 5, chao + 7],
                      fill=(0, 0, 0, 105))
        img.alpha_composite(ib, (xb, chao - ib.height))
        img.alpha_composite(ia, (xa, chao - ia.height))
    hud(img)
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, Hh - 30, W, Hh], fill=(12, 8, 20, 235))
    d.text((W // 2, Hh - 15), cap,
           font=font(15 if W >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')
    return img


saidas = [
    (MOB / 'renders/221-garra-darkness-alex-rosto-limpo.png',
     cena(960, 540,
          'ESPELHO 0.34.1 — garra na guarda do Alex, rosto limpo '
          'sem respingo roxo — não é captura')),
    (H / 'workspace/r36s-ports/aquela-galera/renders/'
         '100-garra-darkness-alex-rosto-limpo.png',
     cena(640, 480,
          'ESPELHO R36S v1.10.1 — garra na guarda, rosto limpo')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p, im.size)
