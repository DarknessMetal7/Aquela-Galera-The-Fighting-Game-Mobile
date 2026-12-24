#!/usr/bin/env python3
"""Spoilers novos 217-220 Mobile / 142-144 3DS / 97-99 R36S:
RECUPERACAO EM 2 TEMPOS (ativo -> volta pelo preparo -> guarda),
em paridade nas 3 versoes. Renders-espelho com sprites reais
(nao captura de aparelho), contato membro x corpo no painel
ATIVO, sem faisca/impacto flutuante nem borrao."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H/'workspace/jogo-luta-3ds/mobile'
SPR = MOB/'app/src/main/assets/sprites'
CEN = MOB/'app/src/main/assets/cenarios/bar.png'
FATOR = {'soco': .92, 'soco2': .92, 'chute': .96, 'chute2': .96,
         'especial': .97, 'especial2': .97, 'bloquear': .97}

def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()

def spr(pasta, pose, alt):
    im = Image.open(SPR/pasta/'skin1'/f'{pose}.png').convert('RGBA')
    alt = round(alt * FATOR.get(pose, 1.0))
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

def legenda(img, txt):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, img.height-30, img.width, img.height],
                fill=(12, 8, 20, 235))
    d.text((img.width//2, img.height-15), txt,
           font=font(15 if img.width >= 900 else 12),
           fill=(230, 210, 255, 255), anchor='mm')

def cena(W, Hh, atk, dfn, poses, cap, dxd=0):
    """3 paineis: ATIVO (membro encostando no defensor) ->
    VOLTA pelo preparo -> GUARDA. Mesmo par, mesma distancia."""
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA')
    chao = Hh - 58
    alt = int(Hh * (0.54 if W >= 800 else 0.47))
    rotulos = ['ATIVO', 'VOLTA', 'GUARDA']
    for i, pose in enumerate(poses):
        cx = W * (i + 0.5) / 3
        if i:
            x = round(W * i / 3)
            d.line([x, 122, x, chao+14], fill=(255, 200, 40, 160),
                   width=3)
        # rotulo do painel
        tw = 92 if W >= 800 else 76
        d.rounded_rectangle([cx-tw/2, 120, cx+tw/2, 148], 8,
                            fill=(15, 10, 25, 225),
                            outline=(255, 200, 40, 255), width=2)
        d.text((cx, 134), rotulos[i], font=font(17 if W >= 800
                else 14), fill=(255, 255, 255, 255), anchor='mm')
        ia = spr(atk[0], pose, alt)
        ib = ImageOps.mirror(spr(dfn[0], 'bloquear', alt))
        xa = int(cx - W*0.045) - ia.width//2
        xb = int(cx + W*0.065) - ib.width//2 + dxd
        for im, x in [(ia, xa), (ib, xb)]:
            d.ellipse([x+im.width//5, chao-6, x+4*im.width//5,
                       chao+7], fill=(0, 0, 0, 105))
        img.alpha_composite(ib, (xb, chao-ib.height))
        img.alpha_composite(ia, (xa, chao-ia.height))
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    legenda(img, cap)
    return img

S = ('soco', 'soco2', 'idle2')
C = ('chute', 'chute2', 'idle2')
saidas = [
 (MOB/'renders/217-recuperacao-garra-darkness-alex.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'), S,
       'ESPELHO 0.34.0 — garra do Darkness: ativo, volta pelo preparo e guarda — não é captura')),
 (MOB/'renders/218-recuperacao-chute-piu-mushi.png',
  cena(960, 540, ('piu', 'PIU'), ('mushi', 'MUSHI'), C,
       'ESPELHO 0.34.0 — chute do Piu volta em 2 tempos, sem teleportar a perna — não é captura')),
 (MOB/'renders/219-recuperacao-soco-batuta-nuscas.png',
  cena(960, 540, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'), S,
       'ESPELHO 0.34.0 — Batuta recolhe o punho pelo preparo até a guarda — não é captura')),
 (MOB/'renders/220-recuperacao-chute-alex-piu.png',
  cena(960, 540, ('alex', 'ALEX'), ('piu', 'PIU'), C,
       'ESPELHO 0.34.0 — chute do Alex: ativo, volta e guarda fluidos — não é captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/142-recuperacao-soco-mushi-nuscas.png',
  cena(800, 480, ('mushi', 'MUSHI'), ('nuscas', 'NUSCAS'), S,
       'ESPELHO 3DS 0.28.0 — Mushi recolhe pelo preparo até a guarda — não é captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/143-recuperacao-chute-nuscas-batuta.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('rodolpho', 'BATUTA'), C,
       'ESPELHO 3DS 0.28.0 — chute do Nuscas volta em 2 tempos — não é captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/144-recuperacao-soco-piu-alex.png',
  cena(800, 480, ('piu', 'PIU'), ('alex', 'ALEX'), S,
       'ESPELHO 3DS 0.28.0 — Piu: ativo, volta pelo preparo e guarda — não é captura')),
 (H/'workspace/r36s-ports/aquela-galera/renders/97-recuperacao-garra-darkness-mushi.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('mushi', 'MUSHI'), S,
       'ESPELHO R36S v1.10.0 — garra volta em 2 tempos')),
 (H/'workspace/r36s-ports/aquela-galera/renders/98-recuperacao-soco-alex-nuscas.png',
  cena(640, 480, ('alex', 'ALEX'), ('nuscas', 'NUSCAS'), S,
       'ESPELHO R36S v1.10.0 — Alex recolhe até a guarda')),
 (H/'workspace/r36s-ports/aquela-galera/renders/99-recuperacao-chute-batuta-piu.png',
  cena(640, 480, ('rodolpho', 'BATUTA'), ('piu', 'PIU'), C,
       'ESPELHO R36S v1.10.0 — chute do Batuta volta fluido')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
