#!/usr/bin/env python3
"""Spoilers novos 254-256 Mobile: MODO MAX (estilo KOF)
0.46.0. Renders-espelho com sprites reais (nao captura):
BAIXO+TAUNT com 50 de energia = 8s de dano +15%, aura
dourada/vermelha limpa ATRAS do sprite (rosto livre, sem
borrao), aviso MODO MAX!, pilha MAX+tempo ao lado da
energia (sem cobrir retrato/nome/chips), projetil/chip
bonificados e CPU ativando por chance. Sprites aprovados
intocados, Darkness magrinho e so garra, sem bola roxa."""
import math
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


def aura_max(img, cx, chao, alt, larg):
    """Aura espelho da do jogo: halo fino dourado/vermelho,
    linguas nas laterais e anel no chao, tudo ATRAS do
    sprite (quem chama compoe o sprite depois)."""
    camada = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada, 'RGBA')
    topo = chao - alt
    d.ellipse([cx - larg / 2 - 18, topo - 10,
               cx + larg / 2 + 18, chao + 5],
              fill=(250, 204, 21, 48))
    d.ellipse([cx - larg / 2 - 9, topo - 4,
               cx + larg / 2 + 9, chao + 3],
              fill=(239, 68, 68, 60))
    for i in range(6):
        base_y = chao - alt * (0.06 + (i / 5) * 0.76)
        tremula = math.sin(i * 1.7) * 6
        altura_lingua = 79 + (i % 3) * 14
        for lado in (-1, 1):
            bx = cx + lado * larg * 0.36
            cor = ((250, 204, 21, 150) if i % 2 == 0
                   else (249, 115, 22, 150))
            d.polygon([(bx - 10, base_y),
                       (bx + lado * 12 + tremula,
                        base_y - altura_lingua),
                       (bx + 10, base_y)], fill=cor)
    d.ellipse([cx - larg / 2 - 24, chao - 12,
               cx + larg / 2 + 24, chao + 10],
              outline=(239, 68, 68, 150), width=5)
    img.alpha_composite(camada)


def hud(img, n1, n2, p1, p2, vida1, vida2, energia1, energia2,
        max1=None, max2=None):
    d = ImageDraw.Draw(img, 'RGBA')
    for lado, vida in [(0, vida1), (1, vida2)]:
        x0 = 28 if lado == 0 else 532
        d.rectangle([x0, 16, x0 + 400, 56],
                    fill=(74, 12, 18, 255),
                    outline=(210, 216, 232, 255), width=3)
        fw = round(400 * vida / 100)
        if lado == 0:
            d.rectangle([x0, 16, x0 + fw, 56],
                        fill=(52, 220, 110, 255))
        else:
            d.rectangle([x0 + 400 - fw, 16, x0 + 400, 56],
                        fill=(52, 220, 110, 255))
    d.rectangle([436, 8, 524, 82], fill=(8, 6, 20, 255),
                outline=(250, 204, 21, 255), width=3)
    d.text((480, 45), '54', font=font(42),
           fill=(255, 255, 255, 255), anchor='mm')
    # barra fina GUARDA (y61-70), igual ao jogo
    for lado in (0, 1):
        x0 = 114 if lado == 0 else 556
        d.rectangle([x0, 61, x0 + 290, 70], fill=(56, 189, 248, 255),
                    outline=(160, 200, 235, 255), width=2)
        tx = x0 + 5 if lado == 0 else x0 + 285
        d.text((tx, 65), 'GUARDA', font=font(10),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm',
               stroke_width=1, stroke_fill=(0, 0, 0, 255))
    # retrato Opcao A + nome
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
        d = ImageDraw.Draw(img, 'RGBA')
        tx = 114 if lado == 0 else 846
        d.text((tx, 100), nome, font=font(28),
               fill=(255, 255, 255, 255),
               anchor='lb' if lado == 0 else 'rb',
               stroke_width=2, stroke_fill=(0, 0, 0, 255))
    # energia embaixo + pilha MAX ao lado (espelho das
    # posicoes do jogo, subidas pra caber a legenda)
    for lado, energia, max_t in [(0, energia1, max1),
                                  (1, energia2, max2)]:
        x0 = 28 if lado == 0 else 692
        d.rectangle([x0, 486, x0 + 240, 512],
                    fill=(8, 18, 34, 255),
                    outline=(190, 220, 245, 255), width=3)
        fw = round(240 * energia / 100)
        if lado == 0:
            d.rectangle([x0, 486, x0 + fw, 512],
                        fill=(56, 189, 248, 255))
        else:
            d.rectangle([x0 + 240 - fw, 486, x0 + 240, 512],
                        fill=(56, 189, 248, 255))
        tx = x0 + 8 if lado == 0 else x0 + 232
        d.text((tx, 499), 'ENERGIA', font=font(15),
               fill=(210, 240, 255, 255),
               anchor='lm' if lado == 0 else 'rm',
               stroke_width=1, stroke_fill=(0, 0, 0, 255))
        if max_t is not None:
            px = 276 if lado == 0 else 572
            d.rounded_rectangle([px, 484, px + 112, 514], 8,
                                fill=(40, 8, 8, 235),
                                outline=(239, 68, 68, 255), width=3)
            frac = max_t / 8
            fw2 = round(106 * frac)
            if lado == 0:
                d.rectangle([px + 3, 506, px + 3 + fw2, 511],
                            fill=(250, 204, 21, 255))
            else:
                d.rectangle([px + 109 - fw2, 506, px + 109, 511],
                            fill=(250, 204, 21, 255))
            txt = f'MAX {max_t:.1f}s'.replace('.', ',')
            d.text((px + 56, 497), txt, font=font(18),
                   fill=(254, 240, 138, 255), anchor='mm',
                   stroke_width=1, stroke_fill=(0, 0, 0, 255))


def cena(esq, dir_, vida1, vida2, en1, en2, cap, aviso=None,
         max_lado=None, max_t=None, projetil=False):
    W, Hh = 960, 540
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = 474
    alt = 300
    ia = spr(esq[0], esq[2], alt)
    ib = ImageOps.mirror(spr(dir_[0], dir_[2], alt))
    xa, xb = 330, 630
    d = ImageDraw.Draw(img, 'RGBA')
    for cx, im in [(xa, ia), (xb, ib)]:
        d.ellipse([cx - im.width // 2 + 16, chao - 6,
                   cx + im.width // 2 - 16, chao + 7],
                  fill=(0, 0, 0, 110))
    if max_lado == 0:
        aura_max(img, xa, chao, alt, ia.width)
    if max_lado == 1:
        aura_max(img, xb, chao, alt, ib.width)
    img.alpha_composite(ia, (xa - ia.width // 2, chao - alt))
    img.alpha_composite(ib, (xb - ib.width // 2, chao - alt))
    d = ImageDraw.Draw(img, 'RGBA')
    if projetil:
        # Punho Sismico: arcos laranja alongados, sem bola
        px, py = 505, chao - 215
        for i, (dx, dy, wdt) in enumerate(
                [(0, 0, 9), (-34, -16, 6), (-34, 16, 6),
                 (-64, -26, 4), (-64, 26, 4)]):
            d.arc([px + dx - 42, py + dy - 34,
                   px + dx + 42, py + dy + 34],
                  start=300, end=60,
                  fill=(249, 115, 22, 255) if i == 0
                  else (239, 68, 68, 220), width=wdt)
        d.polygon([(px + 30, py - 12), (px + 62, py),
                   (px + 30, py + 12)], fill=(254, 240, 138, 255))
    hud(img, esq[1], dir_[1], esq[0], dir_[0], vida1, vida2,
        en1, en2,
        max1=max_t if max_lado == 0 else None,
        max2=max_t if max_lado == 1 else None)
    d = ImageDraw.Draw(img, 'RGBA')
    if aviso:
        d.text((480, 150), aviso, font=font(38),
               fill=(250, 204, 21, 255), anchor='mm',
               stroke_width=3, stroke_fill=(127, 29, 29, 255))
    d.rectangle([0, 516, W, Hh], fill=(12, 8, 20, 240))
    fs = 15
    while fs > 9 and d.textlength(cap, font=font(fs)) > W - 16:
        fs -= 1
    d.text((W // 2, 528), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img


M = MOB / 'renders'
saidas = [
    (M / '254-modo-max-darkness-alex.png',
     cena(('guigo', 'DARKNESS', 'soco'), ('alex', 'ALEX', 'bloquear'),
          78, 64, 20, 45,
          'ESPELHO 0.46.0 — Darkness no MODO MAX (BAIXO+TAUNT, 50 de energia): aura dourada/vermelha atrás, garra +15% por 8s — não é captura',
          aviso='MODO MAX!', max_lado=0, max_t=7.2)),
    (M / '255-modo-max-batuta-nuscas.png',
     cena(('rodolpho', 'BATUTA', 'especial'),
          ('nuscas', 'NUSCAS', 'bloquear'),
          70, 58, 10, 35,
          'ESPELHO 0.46.0 — Batuta no MAX: Punho Sísmico e chip da defesa também ganham +15%; pilha MAX ao lado da energia — não é captura',
          max_lado=0, max_t=4.5)),
    (M / '256-modo-max-cpu-mushi-piu.png',
     cena(('piu', 'PIU', 'bloquear'), ('mushi', 'MUSHI', 'especial'),
          52, 41, 60, 15,
          'ESPELHO 0.46.0 — CPU (Mushi, vida menor) ativou o MAX por chance e pressiona: acaba sozinho, sem reativar — não é captura',
          aviso='MODO MAX!', max_lado=1, max_t=2.8)),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
