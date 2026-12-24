#!/usr/bin/env python3
"""Spoilers novos 228-230 Mobile / 152-154 3DS / 107-109 R36S:
ESCAPE DE AGARRÃO (throw tech) em paridade nas 3 versoes.
Renders-espelho com sprites reais (nao captura): quem agarra na
pose de especial/agarrão, defensor na guarda ja se afastando,
faisca verde/branca limpa entre os dois (longe do rosto),
aviso ESCAPOU DO AGARRÃO!, HUD retrato Opcao A."""
import pathlib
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

def faisca(img, x, y, escala=1.0):
    d = ImageDraw.Draw(img, 'RGBA')
    verde = (74, 222, 128, 255); branco = (255, 255, 255, 255)
    r = 28*escala
    d.polygon([(x-r*1.15, y), (x, y-r*0.34), (x+r*1.15, y),
               (x, y+r*0.34)], fill=verde)
    d.polygon([(x-r*0.62, y), (x, y-r*0.18), (x+r*0.62, y),
               (x, y+r*0.18)], fill=branco)
    for dx, dy in [(1.5, -0.55), (1.7, 0.1), (1.45, 0.7),
                   (-1.3, -0.7), (-1.5, 0.35)]:
        d.line([x, y, x+dx*r, y+dy*r], fill=branco, width=3)
        d.line([x, y, x+dx*r*0.8, y+dy*r*0.8], fill=verde, width=5)

def cena(W, Hh, atk, dfn, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.52)
    ia = spr(atk[0], 'soco', alt)           # alcance do agarrão, olha p/ direita
    ib = ImageOps.mirror(spr(dfn[0], 'bloquear', alt))  # guarda p/ esquerda
    ba, bb = ia.getbbox(), ib.getbbox()
    # contato no meio: mao do agarrão encosta na guarda e solta;
    # corpos ja afastados (escape empurra os dois pra fora)
    contato_x = W//2
    contato_y = chao - int(alt*0.72)
    xa = contato_x - ba[2] + int((ba[2]-ba[0])*0.06)
    xb = contato_x - bb[0] - int((bb[2]-bb[0])*0.06)
    d = ImageDraw.Draw(img, 'RGBA')
    for im, x in [(ia, xa), (ib, xb)]:
        d.ellipse([x+im.width//5, chao-6, x+4*im.width//5,
                   chao+7], fill=(0, 0, 0, 105))
    img.alpha_composite(ia, (xa, chao-ia.height))
    img.alpha_composite(ib, (xb, chao-ib.height))
    faisca(img, contato_x, contato_y, 0.8 if W >= 800 else 0.65)
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 140 if Hh >= 500 else 130), 'ESCAPOU DO AGARRÃO!',
           font=font(38 if W >= 800 else 27),
           fill=(74, 222, 128, 255), anchor='mm',
           stroke_width=3, stroke_fill=(5, 46, 22, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    d.text((W//2, Hh-15), cap, font=font(15 if W >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'228-escape-agarrao-mushi-alex.png',
  cena(960, 540, ('mushi', 'MUSHI'), ('alex', 'ALEX'),
       'ESPELHO 0.37.0 — Alex aperta SOCO defendendo e escapa do agarrão do Mushi — não é captura')),
 (M/'229-escape-agarrao-batuta-darkness.png',
  cena(960, 540, ('rodolpho', 'BATUTA'), ('guigo', 'DARKNESS'),
       'ESPELHO 0.37.0 — Darkness escapa do Agarrão Forte do Batuta, sem dano — não é captura')),
 (M/'230-escape-agarrao-cpu-nuscas-piu.png',
  cena(960, 540, ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
       'ESPELHO 0.37.0 — CPU (Piu) defendendo escapa do agarrão do Nuscas — não é captura')),
 (D/'152-escape-agarrao-mushi-piu.png',
  cena(800, 480, ('mushi', 'MUSHI'), ('piu', 'PIU'),
       'ESPELHO 3DS 0.31.0 — Piu aperta A defendendo e escapa do judô — não é captura')),
 (D/'153-escape-agarrao-batuta-nuscas.png',
  cena(800, 480, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'),
       'ESPELHO 3DS 0.31.0 — Nuscas escapa do Agarrão Potente, sem cair — não é captura')),
 (D/'154-escape-agarrao-cpu-nuscas-alex.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('alex', 'ALEX'),
       'ESPELHO 3DS 0.31.0 — CPU (Alex) defendendo escapa do giratório — não é captura')),
 (R/'107-escape-agarrao-mushi-darkness.png',
  cena(640, 480, ('mushi', 'MUSHI'), ('guigo', 'DARKNESS'),
       'ESPELHO R36S v1.13.0 — Darkness escapa do agarrão do Mushi')),
 (R/'108-escape-agarrao-mushi-batuta.png',
  cena(640, 480, ('mushi', 'MUSHI'), ('rodolpho', 'BATUTA'),
       'ESPELHO R36S v1.13.0 — Batuta escapa sem dano e sem cair')),
 (R/'109-escape-agarrao-cpu-mushi-alex.png',
  cena(640, 480, ('mushi', 'MUSHI'), ('alex', 'ALEX'),
       'ESPELHO R36S v1.13.0 — CPU (Alex) defendendo escapa')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
