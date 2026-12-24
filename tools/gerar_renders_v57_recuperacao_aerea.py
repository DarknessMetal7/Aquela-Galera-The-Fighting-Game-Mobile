#!/usr/bin/env python3
"""Spoilers novos 246-248 Mobile / 170-172 3DS / 125-127
R36S: RECUPERACAO AEREA (air tech) em paridade Mobile
0.43.0/3DS 0.37.0/R36S v1.19.0. Renders-espelho com
sprites reais (nao captura): lutador lancado recupera no
ar (pose pular, alto, cambalhota pra longe) com anel azul
limpo ao redor do corpo (longe do rosto), atacante no
chao em pose chute, aviso RECUPERAÇÃO AÉREA!, HUD retrato
Opcao A. Sem borrao; sprites aprovados intocados,
Darkness magrinho e so garra."""
import pathlib, math
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H/'workspace/jogo-luta-3ds/mobile'
SPR = MOB/'app/src/main/assets/sprites'
CEN = MOB/'app/src/main/assets/cenarios/bar.png'

def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()

def spr(pasta, pose, alt):
    im = Image.open(SPR/pasta/'skin1'/f'{pose}.png').convert('RGBA')
    return im.resize((round(im.width*alt/im.height), alt),
                     Image.LANCZOS)

def hud(img, n1, n2, p1, p2):
    d = ImageDraw.Draw(img, 'RGBA'); W = img.width
    d.rectangle([24, 18, W//2-46, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W//2+46, 18, W-24, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W//2-38, 12, W//2+38, 58], fill=(15, 10, 25, 255),
                outline=(255, 200, 40, 255), width=3)
    d.text((W//2, 35), '60', font=font(26), fill=(255, 255, 255, 255),
           anchor='mm')
    for nome, pasta, lado in [(n1, p1, 0), (n2, p2, 1)]:
        x = 24 if lado == 0 else W-88
        d.rectangle([x, 48, x+64, 112], fill=(26, 12, 48, 255),
                    outline=(255, 200, 40, 255) if lado == 0
                    else (240, 60, 60, 255), width=3)
        im = Image.open(SPR/pasta/'skin1/idle.png').convert('RGBA')
        im = im.crop(im.getbbox())
        rosto = im.crop((int(im.width*0.35), 0, im.width,
                         int(im.height*0.30)))
        rosto = ImageOps.fit(rosto, (58, 58))
        if lado:
            rosto = ImageOps.mirror(rosto)
        img.alpha_composite(rosto, (x+3, 51))
        tx = 96 if lado == 0 else W-96
        d.text((tx, 62), nome, font=font(24),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm', stroke_width=2,
               stroke_fill=(0, 0, 0, 255))

def cena(W, Hh, rec, atk, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.50)
    # quem recupera: alto no ar, pose pular, ja virando pra
    # longe; atacante no chao em pose chute (lancou)
    ia = spr(rec[0], 'pular', alt)
    ib = ImageOps.mirror(spr(atk[0], 'chute', alt))
    ba, bb = ia.getbbox(), ib.getbbox()
    xa = int(W*0.36) - ba[2]
    xb = int(W*0.60) - bb[0]
    alto = int(Hh*0.30)
    d = ImageDraw.Draw(img, 'RGBA')
    # sombras no chao (a de quem esta no ar, menor/clara)
    d.ellipse([xa+ba[0]+16, chao-4, xa+ba[2]-16, chao+5],
              fill=(0, 0, 0, 70))
    d.ellipse([xb+bb[0]+6, chao-6, xb+bb[2]-6, chao+7],
              fill=(0, 0, 0, 110))
    img.alpha_composite(ib, (xb, chao-ib.height))
    img.alpha_composite(ia, (xa, chao-alto-ia.height))
    # anel azul limpo ao redor do corpo de quem recuperou
    # (elipse fina, sem borrao e sem cobrir o rosto)
    cx = xa + (ba[0]+ba[2])//2
    cy = chao - alto - int(alt*0.42)
    rx, ry = int(alt*0.34), int(alt*0.30)
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry],
              outline=(125, 211, 252, 255), width=5)
    d.ellipse([cx-rx-9, cy-ry-9, cx+rx+9, cy+ry+9],
              outline=(255, 255, 255, 160), width=2)
    # riscos curtos de cambalhota pra longe (esquerda)
    for k in range(3):
        yy = cy - ry//2 + k*int(ry*0.55)
        d.line([cx-rx-46, yy, cx-rx-14, yy],
               fill=(125, 211, 252, 255), width=4)
    hud(img, rec[1], atk[1], rec[0], atk[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, int(Hh*0.62)),
           'RECUPERAÇÃO AÉREA!',
           font=font(42 if W>=800 else 30),
           fill=(125, 211, 252, 255), anchor='mm',
           stroke_width=3, stroke_fill=(8, 47, 73, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    fs = 15 if W>=900 else 12
    while fs > 9 and d.textlength(cap, font=font(fs)) > W-16:
        fs -= 1
    d.text((W//2, Hh-15), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'246-recuperacao-aerea-darkness-alex.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'),
       'ESPELHO 0.43.0 — Darkness lançado aperta CHUTE caindo e recupera no ar: RECUPERAÇÃO AÉREA! — não é captura')),
 (M/'247-recuperacao-aerea-batuta-nuscas.png',
  cena(960, 540, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'),
       'ESPELHO 0.43.0 — Batuta recupera no ar e sai do juggle do Nuscas, sem atacar até pousar — não é captura')),
 (M/'248-recuperacao-aerea-cpu-mushi-piu.png',
  cena(960, 540, ('mushi', 'MUSHI'), ('piu', 'PIU'),
       'ESPELHO 0.43.0 — CPU (Mushi) decide recuperar no ar e escapa da queda contra o Piu — não é captura')),
 (D/'170-recuperacao-aerea-alex-batuta.png',
  cena(800, 480, ('alex', 'ALEX'), ('rodolpho', 'BATUTA'),
       'ESPELHO 3DS 0.37.0 — Alex aperta B caindo e recupera no ar: RECUPERAÇÃO AÉREA! — não é captura')),
 (D/'171-recuperacao-aerea-piu-darkness.png',
  cena(800, 480, ('piu', 'PIU'), ('guigo', 'DARKNESS'),
       'ESPELHO 3DS 0.37.0 — Piu recupera no ar e sai do lançamento do Darkness — não é captura')),
 (D/'172-recuperacao-aerea-cpu-nuscas-mushi.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('mushi', 'MUSHI'),
       'ESPELHO 3DS 0.37.0 — CPU (Nuscas) decide recuperar no ar contra o Mushi — não é captura')),
 (R/'125-recuperacao-aerea-mushi-alex.png',
  cena(640, 480, ('mushi', 'MUSHI'), ('alex', 'ALEX'),
       'ESPELHO R36S v1.19.0 — Mushi aperta CHUTE caindo e recupera no ar: RECUPERAÇÃO AÉREA!')),
 (R/'126-recuperacao-aerea-piu-batuta.png',
  cena(640, 480, ('piu', 'PIU'), ('rodolpho', 'BATUTA'),
       'ESPELHO R36S v1.19.0 — Piu recupera no ar e sai do juggle do Batuta')),
 (R/'127-recuperacao-aerea-cpu-darkness-nuscas.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('nuscas', 'NUSCAS'),
       'ESPELHO R36S v1.19.0 — CPU (Darkness) decide recuperar no ar contra o Nuscas')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
