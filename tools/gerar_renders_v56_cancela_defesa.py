#!/usr/bin/env python3
"""Spoilers novos 243-244 Mobile: CANCELA DEFESA (guard
cancel KOF) em paridade Mobile 0.42.0/3DS 0.36.0/R36S
v1.18.0. Renders-espelho com sprites reais (nao captura):
defensor em pose bloquear empurra o atacante pra longe
(pose hit2 recuando, sem dano), faisca azul dura na guarda
(longe do rosto), aviso CANCELA DEFESA!, HUD retrato
Opcao A. Sem borrao; rosto do Alex limpo; sprites
aprovados intocados, Darkness magrinho e so garra."""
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

def cena(W, Hh, dfn, atk, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.52)
    # defensor a esquerda na guarda; atacante a direita
    # recuando (hit2 espelhado), ja empurrado pra longe
    ia = spr(dfn[0], 'bloquear', alt)
    ib = ImageOps.mirror(spr(atk[0], 'hit2', alt))
    ba, bb = ia.getbbox(), ib.getbbox()
    xa = int(W*0.34) - ba[2]
    xb = int(W*0.58) - bb[0]
    d = ImageDraw.Draw(img, 'RGBA')
    for x, b in [(xa, ba), (xb, bb)]:
        d.ellipse([x+b[0]+6, chao-6, x+b[2]-6, chao+7],
                  fill=(0, 0, 0, 110))
    img.alpha_composite(ia, (xa, chao-ia.height))
    img.alpha_composite(ib, (xb, chao-ib.height))
    # faisca azul dura na guarda do defensor (altura do
    # tronco, longe dos rostos), sem borrao
    cx = xa + ba[2] + 14
    cy = chao - int(alt*0.58)
    d = ImageDraw.Draw(img, 'RGBA')
    for ang in range(0, 360, 45):
        r1, r2 = alt*0.045, alt*0.11
        d.line([cx+math.cos(math.radians(ang))*r1,
                cy+math.sin(math.radians(ang))*r1,
                cx+math.cos(math.radians(ang))*r2,
                cy+math.sin(math.radians(ang))*r2],
               fill=(96, 200, 250, 255), width=4)
    d.ellipse([cx-7, cy-7, cx+7, cy+7], fill=(255, 255, 255, 255),
              outline=(8, 47, 73, 255), width=2)
    hud(img, dfn[1], atk[1], dfn[0], atk[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 140 if Hh>=500 else 130), 'CANCELA DEFESA!', font=font(42 if W>=800 else 30),
           fill=(96, 200, 250, 255), anchor='mm',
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
 (M/'243-cancela-defesa-darkness-alex.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'),
       'ESPELHO 0.42.0 — Darkness no blockstun aperta ESPECIAL (30) e empurra o Alex pra longe: CANCELA DEFESA! — não é captura')),
 (M/'244-cancela-defesa-mushi-batuta.png',
  cena(960, 540, ('mushi', 'MUSHI'), ('rodolpho', 'BATUTA'),
       'ESPELHO 0.42.0 — Mushi cancela a defesa e sai da pressão do Batuta sem tomar dano — não é captura')),
 (M/'245-cancela-defesa-cpu-piu-nuscas.png',
  cena(960, 540, ('piu', 'PIU'), ('nuscas', 'NUSCAS'),
       'ESPELHO 0.42.0 — CPU (Piu) decide cancelar a defesa e empurra o Nuscas pra longe — não é captura')),
 (D/'167-cancela-defesa-alex-mushi.png',
  cena(800, 480, ('alex', 'ALEX'), ('mushi', 'MUSHI'),
       'ESPELHO 3DS 0.36.0 — Alex aperta X no blockstun e cancela a defesa: CANCELA DEFESA! — não é captura')),
 (D/'168-cancela-defesa-nuscas-piu.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
       'ESPELHO 3DS 0.36.0 — Nuscas empurra o Piu pra longe e sai do canto — não é captura')),
 (D/'169-cancela-defesa-cpu-batuta-darkness.png',
  cena(800, 480, ('rodolpho', 'BATUTA'), ('guigo', 'DARKNESS'),
       'ESPELHO 3DS 0.36.0 — CPU (Batuta) cancela a defesa contra a pressão do Darkness — não é captura')),
 (R/'122-cancela-defesa-alex-piu.png',
  cena(640, 480, ('alex', 'ALEX'), ('piu', 'PIU'),
       'ESPELHO R36S v1.18.0 — Alex cancela a defesa no blockstun (ESPECIAL, 30): CANCELA DEFESA!')),
 (R/'123-cancela-defesa-darkness-mushi.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('mushi', 'MUSHI'),
       'ESPELHO R36S v1.18.0 — Darkness empurra o Mushi pra longe e sai da pressão, sem dano')),
 (R/'124-cancela-defesa-cpu-batuta-nuscas.png',
  cena(640, 480, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'),
       'ESPELHO R36S v1.18.0 — CPU (Batuta) decide cancelar a defesa contra o Nuscas')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
