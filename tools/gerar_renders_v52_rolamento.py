#!/usr/bin/env python3
"""Spoilers novos 231-233 Mobile / 155-157 3DS / 110-112 R36S:
ROLAMENTO DE RECUPERACAO em paridade nas 3 versoes.
Renders-espelho com sprites reais (nao captura): atacante em
guarda no oki, defensor caido (pose cair rente ao chao)
rolando pra longe com rastro de copias duras e poeira no
chao atras dele, aviso ROLAMENTO!, HUD retrato Opcao A.
Sem impacto flutuante: nao ha contato, ele saiu rolando."""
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

def cena(W, Hh, atk, dfn, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.52)
    ia = spr(atk[0], 'idle', alt)              # oki, olha p/ direita
    # defensor caido rente ao chao, rolando pra longe (direita)
    bruto = Image.open(SPR/dfn[0]/'skin1/cair.png').convert('RGBA')
    larg = int(alt * 1.02)
    ib = bruto.resize((larg, round(bruto.height*larg/bruto.width)),
                      Image.LANCZOS)
    xa = int(W*0.30) - ia.width//2
    xb = int(W*0.68) - ib.width//2
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([xa+ia.width//5, chao-6, xa+4*ia.width//5, chao+7],
              fill=(0, 0, 0, 105))
    d.ellipse([xb+8, chao-5, xb+ib.width-8, chao+7],
              fill=(0, 0, 0, 115))
    # rastro duro do rolamento: copias atras, sem borrao
    for dx, alfa in [(int(W*0.085), 46), (int(W*0.045), 84)]:
        copia = ib.copy()
        copia.putalpha(copia.getchannel('A').point(
            lambda a, k=alfa: a*k//255))
        img.alpha_composite(copia, (xb-dx, chao-ib.height))
    # poeira no chao atras de quem rola (lado do atacante)
    for i, (dx, r) in enumerate([(6, 15), (30, 11), (52, 8)]):
        cx, cy = xb-dx, chao-4-i*3
        d.ellipse([cx-r, cy-r//2, cx+r, cy+r//2],
                  fill=(203, 190, 220, 120-i*28))
    img.alpha_composite(ia, (xa, chao-ia.height))
    img.alpha_composite(ib, (xb, chao-ib.height))
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 140 if Hh >= 500 else 130), 'ROLAMENTO!',
           font=font(38 if W >= 800 else 27),
           fill=(251, 191, 36, 255), anchor='mm',
           stroke_width=3, stroke_fill=(69, 26, 3, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    d.text((W//2, Hh-15), cap, font=font(15 if W >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'231-rolamento-alex-darkness.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'),
       'ESPELHO 0.38.0 — Alex aperta CHUTE caído e rola pra longe do Darkness — não é captura')),
 (M/'232-rolamento-mushi-batuta.png',
  cena(960, 540, ('rodolpho', 'BATUTA'), ('mushi', 'MUSHI'),
       'ESPELHO 0.38.0 — Mushi rola pra longe e levanta antes do oki do Batuta — não é captura')),
 (M/'233-rolamento-cpu-piu-nuscas.png',
  cena(960, 540, ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
       'ESPELHO 0.38.0 — CPU (Piu) caída rola pra longe da pressão do Nuscas — não é captura')),
 (D/'155-rolamento-darkness-mushi.png',
  cena(800, 480, ('mushi', 'MUSHI'), ('guigo', 'DARKNESS'),
       'ESPELHO 3DS 0.32.0 — Darkness aperta B caído e rola pra longe — não é captura')),
 (D/'156-rolamento-nuscas-alex.png',
  cena(800, 480, ('alex', 'ALEX'), ('nuscas', 'NUSCAS'),
       'ESPELHO 3DS 0.32.0 — Nuscas rola pra longe e levanta antes — não é captura')),
 (D/'157-rolamento-cpu-batuta-piu.png',
  cena(800, 480, ('piu', 'PIU'), ('rodolpho', 'BATUTA'),
       'ESPELHO 3DS 0.32.0 — CPU (Batuta) caída rola pra longe do Piu — não é captura')),
 (R/'110-rolamento-alex-mushi.png',
  cena(640, 480, ('mushi', 'MUSHI'), ('alex', 'ALEX'),
       'ESPELHO R36S v1.14.0 — Alex aperta CHUTE caído e rola pra longe')),
 (R/'111-rolamento-piu-darkness.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('piu', 'PIU'),
       'ESPELHO R36S v1.14.0 — Piu rola pra longe e levanta antes')),
 (R/'112-rolamento-cpu-nuscas-batuta.png',
  cena(640, 480, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'),
       'ESPELHO R36S v1.14.0 — CPU (Nuscas) caída rola pra longe')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
