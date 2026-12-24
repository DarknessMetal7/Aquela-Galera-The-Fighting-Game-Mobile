#!/usr/bin/env python3
"""Spoilers novos 225-227 Mobile / 149-151 3DS / 104-106 R36S:
ATAQUE CRUZADO (crossup) em paridade nas 3 versoes.
Renders-espelho com sprites reais (nao captura): atacante no ar
ja tendo cruzado o centro do defensor, membro encostando nas
costas/guarda trocada, faisca limpa amarela/branca no contato
(longe do rosto), aviso ATAQUE CRUZADO!, HUD retrato Opcao A."""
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
    amarelo = (250, 204, 21, 255); branco = (255, 255, 255, 255)
    r = 28*escala
    d.polygon([(x-r*1.15, y), (x, y-r*0.34), (x+r*1.15, y),
               (x, y+r*0.34)], fill=amarelo)
    d.polygon([(x-r*0.62, y), (x, y-r*0.18), (x+r*0.62, y),
               (x, y+r*0.18)], fill=branco)
    for dx, dy in [(1.5, -0.55), (1.7, 0.1), (1.45, 0.7),
                   (-1.3, -0.7), (-1.5, 0.35)]:
        d.line([x, y, x+dx*r, y+dy*r], fill=branco, width=3)
        d.line([x, y, x+dx*r*0.8, y+dy*r*0.8], fill=amarelo, width=5)

def cena(W, Hh, atk, dfn, pose, defendeu, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.52)
    ia = spr(atk[0], pose, alt)          # atacante olha p/ direita
    ib = spr(dfn[0], 'bloquear' if defendeu else 'hit', alt)
    if not defendeu:
        ib = ImageOps.mirror(ib)         # defensor olhava p/ esquerda
    ba, bb = ia.getbbox(), ib.getbbox()
    # defensor no centro; atacante ja cruzou: corpo a direita
    # dele, no ar, membro traseiro encostando nas costas/guarda
    xb = int(W*0.40) - bb[0]
    contato_x = xb + bb[2] - int((bb[2]-bb[0])*0.10)
    contato_y = chao - int(alt*0.55)
    # ancora pelo pe traseiro do atacante (membro que encosta
    # nas costas/guarda ao cruzar), nao pelo centro do sprite
    pe_x = ba[0] + int((ba[2]-ba[0])*(0.30 if pose=='chute' else 0.16))
    pe_y = ba[3] - 4
    xa = contato_x - pe_x
    ya = contato_y - pe_y
    d = ImageDraw.Draw(img, 'RGBA')
    for im, x in [(ib, xb), (ia, xa)]:
        d.ellipse([x+im.width//5, chao-6, x+4*im.width//5,
                   chao+7], fill=(0, 0, 0, 105))
    img.alpha_composite(ib, (xb, chao-ib.height))
    img.alpha_composite(ia, (xa, ya))
    faisca(img, contato_x, contato_y, 1.0 if W >= 800 else 0.8)
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 150 if Hh >= 500 else 138), 'ATAQUE CRUZADO!',
           font=font(40 if W >= 800 else 30),
           fill=(250, 204, 21, 255), anchor='mm',
           stroke_width=3, stroke_fill=(59, 7, 100, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    d.text((W//2, Hh-15), cap, font=font(15 if W >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'225-cruzado-chute-piu-alex.png',
  cena(960, 540, ('piu', 'PIU'), ('alex', 'ALEX'), 'chute', False,
       'ESPELHO 0.36.0 — Piu cruza por cima e acerta o Alex pelas costas — não é captura')),
 (M/'226-cruzado-garra-darkness-nuscas.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('nuscas', 'NUSCAS'), 'soco', True,
       'ESPELHO 0.36.0 — Nuscas troca a guarda e defende a garra cruzada — não é captura')),
 (M/'227-cruzado-cpu-batuta-piu.png',
  cena(960, 540, ('rodolpho', 'BATUTA'), ('piu', 'PIU'), 'chute', False,
       'ESPELHO 0.36.0 — CPU (Batuta) cruza por cima do Piu — não é captura')),
 (D/'149-cruzado-soco-mushi-piu.png',
  cena(800, 480, ('mushi', 'MUSHI'), ('piu', 'PIU'), 'soco', True,
       'ESPELHO 3DS 0.30.0 — Piu troca a guarda no cruzado do Mushi — não é captura')),
 (D/'150-cruzado-chute-alex-darkness.png',
  cena(800, 480, ('alex', 'ALEX'), ('guigo', 'DARKNESS'), 'chute', False,
       'ESPELHO 3DS 0.30.0 — Alex cruza e acerta o Darkness pelas costas — não é captura')),
 (D/'151-cruzado-cpu-nuscas-batuta.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('rodolpho', 'BATUTA'), 'chute', True,
       'ESPELHO 3DS 0.30.0 — Batuta defende o cruzado da CPU (Nuscas) — não é captura')),
 (R/'104-cruzado-garra-darkness-alex.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('alex', 'ALEX'), 'soco', False,
       'ESPELHO R36S v1.12.0 — garra cruzada nas costas do Alex, rosto limpo')),
 (R/'105-cruzado-chute-piu-mushi.png',
  cena(640, 480, ('piu', 'PIU'), ('mushi', 'MUSHI'), 'chute', True,
       'ESPELHO R36S v1.12.0 — Mushi troca a guarda e defende')),
 (R/'106-cruzado-cpu-alex-nuscas.png',
  cena(640, 480, ('alex', 'ALEX'), ('nuscas', 'NUSCAS'), 'chute', False,
       'ESPELHO R36S v1.12.0 — CPU (Alex) cruza por cima do Nuscas')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
