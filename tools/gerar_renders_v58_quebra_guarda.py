#!/usr/bin/env python3
"""Spoilers novos 249-251 Mobile: QUEBRA DE GUARDA (guard
crush) 0.44.0. Renders-espelho com sprites reais (nao
captura): HUD retrato Opcao A + barra fina GUARDA sob a
vida (azul cheia, vermelha baixa, 55 pos-quebra), aviso
GUARDA QUEBRADA!, tonto com estrelas acima da cabeca
(longe do rosto), defensor bloqueando com a guarda baixa
e CPU escapando com a guarda baixa. Sem borrao; sprites
aprovados intocados, Darkness magrinho e so garra."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
SPR = MOB / 'app/src/main/assets/sprites'
CEN = MOB / 'app/src/main/assets/cenarios/bar.png'

def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()

def spr(pasta, pose, alt):
    im = Image.open(SPR / pasta / 'skin1' / f'{pose}.png').convert('RGBA')
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * alt / im.height), alt),
                     Image.LANCZOS)

def hud(img, n1, n2, p1, p2, g1, g2, quebrada=None):
    d = ImageDraw.Draw(img, 'RGBA')
    # vida (y16-56) + timer, igual ao HUD do jogo
    d.rectangle([28, 16, 428, 56], fill=(52, 220, 110, 255),
                outline=(210, 216, 232, 255), width=3)
    d.rectangle([532, 16, 932, 56], fill=(52, 220, 110, 255),
                outline=(210, 216, 232, 255), width=3)
    d.rectangle([436, 8, 524, 82], fill=(8, 6, 20, 255),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 45), '60', font=font(42),
           fill=(255, 255, 255, 255), anchor='mm')
    # barra fina GUARDA (y61-70, x114-404 / 556-846)
    for lado, g in [(0, g1), (1, g2)]:
        x0 = 114 if lado == 0 else 556
        larg = 290
        d.rectangle([x0, 61, x0 + larg, 70],
                    fill=(8, 14, 30, 255))
        cor = ((239, 68, 68, 255) if g < 30 else
               (250, 204, 21, 255) if g < 55 else
               (56, 189, 248, 255))
        if quebrada == lado:
            cor = (251, 146, 60, 255)
        fw = round(larg * g / 100)
        if lado == 0:
            d.rectangle([x0, 61, x0 + fw, 70], fill=cor)
        else:
            d.rectangle([x0 + larg - fw, 61, x0 + larg, 70],
                        fill=cor)
        d.rectangle([x0, 61, x0 + larg, 70],
                    outline=(255, 255, 255, 255)
                    if quebrada == lado or g < 30
                    else (160, 200, 235, 255), width=2)
        tx = x0 + 5 if lado == 0 else x0 + larg - 5
        d.text((tx, 65), 'GUARDA', font=font(10),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm',
               stroke_width=1, stroke_fill=(0, 0, 0, 255))
    # retrato Opcao A (62-142) + nome ao lado (base 100)
    for nome, pasta, lado in [(n1, p1, 0), (n2, p2, 1)]:
        x = 24 if lado == 0 else 856
        d.rectangle([x, 62, x + 80, 142], fill=(26, 12, 48, 255),
                    outline=(250, 204, 21, 255) if lado == 0
                    else (248, 113, 113, 255), width=3)
        im = Image.open(SPR / pasta / 'skin1/idle.png').convert('RGBA')
        im = im.crop(im.getbbox())
        rosto = im.crop((int(im.width * 0.35), 0, im.width,
                         int(im.height * 0.30)))
        rosto = ImageOps.fit(rosto, (74, 74))
        if lado:
            rosto = ImageOps.mirror(rosto)
        img.alpha_composite(rosto, (x + 3, 65))
        tx = 114 if lado == 0 else 846
        d.text((tx, 100), nome, font=font(28),
               fill=(255, 255, 255, 255),
               anchor='lb' if lado == 0 else 'rb',
               stroke_width=2, stroke_fill=(0, 0, 0, 255))

def cena(esq, dir_, g1, g2, cap, aviso=None, quebrada=None,
         escudo=False):
    W, Hh = 960, 540
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = 482
    alt = 290
    ia = spr(esq[0], esq[2], alt)
    ib = ImageOps.mirror(spr(dir_[0], dir_[2], alt))
    xa = 340 - ia.width // 2
    xb = 620 - ib.width // 2
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([xa + 16, chao - 6, xa + ia.width - 16, chao + 7],
              fill=(0, 0, 0, 110))
    d.ellipse([xb + 16, chao - 6, xb + ib.width - 16, chao + 7],
              fill=(0, 0, 0, 110))
    img.alpha_composite(ia, (xa, chao - alt))
    img.alpha_composite(ib, (xb, chao - alt))
    d = ImageDraw.Draw(img, 'RGBA')
    if escudo:  # arco azul de defesa na frente do defensor
        cx, cy = xb + 18, chao - alt // 2
        d.arc([cx - 70, cy - 130, cx + 70, cy + 130],
              start=110, end=250, fill=(56, 189, 248, 255),
              width=7)
    if quebrada is not None:  # estrelas acima da cabeca
        cx = (340 if quebrada == 0 else 620)
        d.text((cx, chao - alt - 20), '✦ ✦ ✦', font=font(28),
               fill=(251, 191, 36, 255), anchor='mm',
               stroke_width=2, stroke_fill=(80, 20, 0, 255))
    hud(img, esq[1], dir_[1], esq[0], dir_[0], g1, g2, quebrada)
    d = ImageDraw.Draw(img, 'RGBA')
    if aviso:
        d.text((480, 148), aviso, font=font(36),
               fill=(251, 146, 60, 255), anchor='mm',
               stroke_width=3, stroke_fill=(80, 20, 0, 255))
    d.rectangle([0, Hh - 30, W, Hh], fill=(12, 8, 20, 235))
    fs = 15
    while fs > 9 and d.textlength(cap, font=font(fs)) > W - 16:
        fs -= 1
    d.text((W // 2, Hh - 15), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB / 'renders'
saidas = [
    (M / '249-quebra-guarda-darkness-alex.png',
     cena(('guigo', 'DARKNESS', 'soco'), ('alex', 'ALEX', 'hit'),
          100, 55,
          'ESPELHO 0.44.0 — Darkness pressiona a defesa e QUEBRA a guarda do Alex: tonto 1,15s, medidor volta a 55 — não é captura',
          aviso='GUARDA QUEBRADA!', quebrada=1)),
    (M / '250-quebra-guarda-batuta-nuscas.png',
     cena(('rodolpho', 'BATUTA', 'chute'),
          ('nuscas', 'NUSCAS', 'bloquear'),
          82, 18,
          'ESPELHO 0.44.0 — Nuscas defendendo com a barra GUARDA vermelha (18): mais pressão e ela quebra — não é captura',
          escudo=True)),
    (M / '251-quebra-guarda-cpu-mushi-piu.png',
     cena(('piu', 'PIU', 'chute'), ('mushi', 'MUSHI', 'andar'),
          90, 22,
          'ESPELHO 0.44.0 — CPU (Mushi) com a guarda baixa (22) tenta escapar pra trás em vez de defender até quebrar — não é captura')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
