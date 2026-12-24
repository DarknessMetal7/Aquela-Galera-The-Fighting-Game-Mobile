#!/usr/bin/env python3
"""Spoilers novos 258-260 Mobile: EMPURRAO CD (blowback
KOF) 0.48.0. Renders-espelho com sprites reais (nao
captura): SOCO+CHUTE juntos no chao sem BAIXO, startup
14f/ativo 4f/recuperacao 20f, dano 9; acerto joga longe
(empurrao ~900) e derruba com aviso EMPURRAO!; defendido
empurra grande dos dois lados sem aviso; CPU usa de
perto contra encurralado. HUD retrato Opcao A + barra
GUARDA, sem borrao; sprites aprovados intocados,
Darkness magrinho e so garra, rosto do Alex limpo."""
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

def spr(pasta, pose, alt, espelho=False):
    im = Image.open(SPR / pasta / 'skin1' / f'{pose}.png').convert('RGBA')
    im = im.crop(im.getbbox())
    im = im.resize((round(im.width * alt / im.height), alt),
                   Image.LANCZOS)
    return ImageOps.mirror(im) if espelho else im

def hud(img, n1, n2, p1, p2, g1, g2):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([28, 16, 428, 56], fill=(52, 220, 110, 255),
                outline=(210, 216, 232, 255), width=3)
    d.rectangle([532, 16, 932, 56], fill=(52, 220, 110, 255),
                outline=(210, 216, 232, 255), width=3)
    d.rectangle([436, 8, 524, 82], fill=(8, 6, 20, 255),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 45), '60', font=font(42),
           fill=(255, 255, 255, 255), anchor='mm')
    for lado, g in [(0, g1), (1, g2)]:
        x0 = 114 if lado == 0 else 556
        larg = 290
        d.rectangle([x0, 61, x0 + larg, 70], fill=(8, 14, 30, 255))
        cor = ((239, 68, 68, 255) if g < 30 else
               (250, 204, 21, 255) if g < 55 else
               (56, 189, 248, 255))
        fw = round(larg * g / 100)
        if lado == 0:
            d.rectangle([x0, 61, x0 + fw, 70], fill=cor)
        else:
            d.rectangle([x0 + larg - fw, 61, x0 + larg, 70], fill=cor)
        d.rectangle([x0, 61, x0 + larg, 70],
                    outline=(160, 200, 235, 255), width=2)
        tx = x0 + 5 if lado == 0 else x0 + larg - 5
        d.text((tx, 65), 'GUARDA', font=font(10),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm',
               stroke_width=1, stroke_fill=(0, 0, 0, 255))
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

def cena(esq, dir_, g1, g2, cap, aviso=None, escudo=False):
    """esq/dir_: (pasta, nome, pose, centro_x, elevacao)"""
    W, Hh = 960, 540
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = 482
    alt = 290
    ia = spr(esq[0], esq[2], alt)
    ib = spr(dir_[0], dir_[2], alt, espelho=True)
    xa = esq[3] - ia.width // 2
    xb = dir_[3] - ib.width // 2
    d = ImageDraw.Draw(img, 'RGBA')
    for cx, elev, larg in [(esq[3], esq[4], ia.width),
                           (dir_[3], dir_[4], ib.width)]:
        d.ellipse([cx - larg // 2 + 16, chao - 6,
                   cx + larg // 2 - 16, chao + 7],
                  fill=(0, 0, 0, 110))
    # linhas de velocidade atras de quem voa/desliza
    # dir_ voa pra direita (linhas atras, a esquerda);
    # esq voa pra esquerda (linhas atras, a direita)
    for cx, elev, sinal in [(esq[3], esq[4], 1),
                            (dir_[3], dir_[4], -1)]:
        if elev > 0:
            for dy in (-70, -30, 15, 55):
                y = chao - elev - alt // 2 + dy
                d.line([cx + sinal * 70, y,
                        cx + sinal * 150, y],
                       fill=(255, 255, 255, 150), width=4)
    img.alpha_composite(ia, (xa, chao - alt - esq[4]))
    img.alpha_composite(ib, (xb, chao - alt - dir_[4]))
    d = ImageDraw.Draw(img, 'RGBA')
    if escudo:
        cx, cy = xb + 18, chao - alt // 2
        d.arc([cx - 70, cy - 130, cx + 70, cy + 130],
              start=110, end=250, fill=(56, 189, 248, 255),
              width=7)
        for dx in (-46, -20, 8):  # poeira do deslize
            d.ellipse([xb + dx, chao - 10, xb + dx + 34, chao + 4],
                      fill=(150, 135, 165, 38))
    hud(img, esq[1], dir_[1], esq[0], dir_[0], g1, g2)
    d = ImageDraw.Draw(img, 'RGBA')
    if aviso:
        d.text((480, 148), aviso, font=font(38),
               fill=(251, 191, 36, 255), anchor='mm',
               stroke_width=3, stroke_fill=(69, 26, 3, 255))
    d.rectangle([0, Hh - 30, W, Hh], fill=(12, 8, 20, 235))
    fs = 15
    while fs > 9 and d.textlength(cap, font=font(fs)) > W - 16:
        fs -= 1
    d.text((W // 2, Hh - 15), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB / 'renders'
saidas = [
    (M / '258-empurrao-cd-darkness-alex.png',
     cena(('guigo', 'DARKNESS', 'chute', 320, 0),
          ('alex', 'ALEX', 'hit', 700, 64), 100, 100,
          'ESPELHO 0.48.0 — Darkness acerta o EMPURRÃO CD (SOCO+CHUTE juntos): Alex voa longe e cai — não é captura',
          aviso='EMPURRÃO!')),
    (M / '259-empurrao-cd-batuta-nuscas.png',
     cena(('rodolpho', 'BATUTA', 'chute', 300, 0),
          ('nuscas', 'NUSCAS', 'bloquear', 720, 0), 100, 71,
          'ESPELHO 0.48.0 — CD do Batuta defendido: Nuscas desliza longe, blockstun 16f e a guarda drena — não é captura',
          escudo=True)),
    (M / '260-empurrao-cd-cpu-mushi-piu.png',
     cena(('piu', 'PIU', 'hit2', 215, 58),
          ('mushi', 'MUSHI', 'chute', 545, 0), 24, 100,
          'ESPELHO 0.48.0 — CPU (Mushi) usa o EMPURRÃO CD no Piu encurralado e de guarda baixa — não é captura',
          aviso='EMPURRÃO!')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
