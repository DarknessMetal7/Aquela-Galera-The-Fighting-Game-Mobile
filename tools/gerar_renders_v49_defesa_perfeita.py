#!/usr/bin/env python3
"""Spoilers novos 222-224 Mobile / 146-148 3DS / 101-103 R36S:
DEFESA PERFEITA (just defend) em paridade nas 3 versoes.
Renders-espelho com sprites reais (nao captura de aparelho):
golpe encostando na guarda, faisca limpa azul/branca no ponto
de contato (peito/guarda, longe do rosto), aviso DEFESA
PERFEITA!, HUD retrato Opcao A, sem borrao/respingo."""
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
    """Faisca limpa azul/branca: nucleo alongado + lascas finas,
    so no ponto de contato, sem respingo solto."""
    d = ImageDraw.Draw(img, 'RGBA')
    azul = (125, 211, 252, 255); branco = (255, 255, 255, 255)
    r = 30*escala
    # nucleo alongado (losango)
    d.polygon([(x-r*1.15, y), (x, y-r*0.34), (x+r*1.15, y),
               (x, y+r*0.34)], fill=azul)
    d.polygon([(x-r*0.62, y), (x, y-r*0.18), (x+r*0.62, y),
               (x, y+r*0.18)], fill=branco)
    # lascas finas em cone
    for dx, dy in [(1.5, -0.55), (1.7, 0.1), (1.45, 0.7),
                   (-1.3, -0.7), (-1.5, 0.35)]:
        d.line([x, y, x+dx*r, y+dy*r], fill=branco, width=3)
        d.line([x, y, x+dx*r*0.8, y+dy*r*0.8], fill=azul, width=5)

def cena(W, Hh, atk, dfn, pose, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.62)
    ia = spr(atk[0], pose, alt)
    ib = ImageOps.mirror(spr(dfn[0], 'bloquear', alt))
    ba, bb = ia.getbbox(), ib.getbbox()
    # defensor a direita; atacante encosta o membro na guarda
    xb = int(W*0.56) - bb[0]
    contato_x = xb + bb[0] + int((bb[2]-bb[0])*0.16)
    xa = contato_x - ba[2] + int(alt*0.05)
    d = ImageDraw.Draw(img, 'RGBA')
    for im, x in [(ia, xa), (ib, xb)]:
        d.ellipse([x+im.width//5, chao-6, x+4*im.width//5,
                   chao+7], fill=(0, 0, 0, 105))
    img.alpha_composite(ib, (xb, chao-ib.height))
    img.alpha_composite(ia, (xa, chao-ia.height))
    # contato no peito/guarda (longe do rosto)
    contato_y = chao - int(alt*(0.74 if pose=='chute' else 0.70))
    faisca(img, contato_x, contato_y, 1.0 if W >= 800 else 0.8)
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 150 if Hh >= 500 else 138), 'DEFESA PERFEITA!',
           font=font(40 if W >= 800 else 30),
           fill=(125, 211, 252, 255), anchor='mm',
           stroke_width=3, stroke_fill=(8, 47, 73, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    d.text((W//2, Hh-15), cap, font=font(15 if W >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'222-defesa-perfeita-soco-alex-nuscas.png',
  cena(960, 540, ('alex', 'ALEX'), ('nuscas', 'NUSCAS'), 'soco',
       'ESPELHO 0.35.0 — Nuscas defende perfeito o soco do Alex: sem chip — não é captura')),
 (M/'223-defesa-perfeita-chute-piu-alex.png',
  cena(960, 540, ('piu', 'PIU'), ('alex', 'ALEX'), 'chute',
       'ESPELHO 0.35.0 — Alex defende perfeito o chute do Piu, rosto limpo — não é captura')),
 (M/'224-defesa-perfeita-cpu-darkness-alex.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'), 'soco',
       'ESPELHO 0.35.0 — CPU (Alex) defende perfeito a garra do Darkness — não é captura')),
 (D/'146-defesa-perfeita-soco-mushi-piu.png',
  cena(800, 480, ('mushi', 'MUSHI'), ('piu', 'PIU'), 'soco',
       'ESPELHO 3DS 0.29.0 — Piu defende perfeito o soco do Mushi — não é captura')),
 (D/'147-defesa-perfeita-chute-nuscas-batuta.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('rodolpho', 'BATUTA'), 'chute',
       'ESPELHO 3DS 0.29.0 — Batuta defende perfeito o chute do Nuscas — não é captura')),
 (D/'148-defesa-perfeita-cpu-alex-darkness.png',
  cena(800, 480, ('alex', 'ALEX'), ('guigo', 'DARKNESS'), 'soco',
       'ESPELHO 3DS 0.29.0 — CPU (Darkness) defende perfeito o soco do Alex — não é captura')),
 (R/'101-defesa-perfeita-garra-darkness-mushi.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('mushi', 'MUSHI'), 'soco',
       'ESPELHO R36S v1.11.0 — Mushi defende perfeito a garra')),
 (R/'102-defesa-perfeita-chute-alex-nuscas.png',
  cena(640, 480, ('alex', 'ALEX'), ('nuscas', 'NUSCAS'), 'chute',
       'ESPELHO R36S v1.11.0 — Nuscas defende perfeito o chute')),
 (R/'103-defesa-perfeita-cpu-batuta-piu.png',
  cena(640, 480, ('rodolpho', 'BATUTA'), ('piu', 'PIU'), 'soco',
       'ESPELHO R36S v1.11.0 — CPU (Piu) defende perfeito o soco')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
