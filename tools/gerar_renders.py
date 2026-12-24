#!/usr/bin/env python3
"""Renders fieis das telas do Aquela Galera - The Fighting Game Mobile 0.12.0 (mesmo layout/
cores do Canvas do app, sprites das skins de assets/sprites). Rotulo honesto: render, nao captura do aparelho."""
import math, os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.join(os.path.dirname(__file__), "..")
RENDERS = os.path.join(BASE, "renders")
os.makedirs(RENDERS, exist_ok=True)
W, H, CHAO = 960, 540, 468  # 0.10.0: chao mais baixo
ALTURA_LUTADOR = 330  # 0.10.0: 61% da tela (antes 252/47%)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def fonte(tam, bold=True):
    return ImageFont.truetype(FB if bold else FR, tam)

def texto(d, s, x, y, tam, cor, anchor="mm", bold=True):
    d.text((x + 2, y + 2), s, font=fonte(tam, bold), fill=(0, 0, 0), anchor=anchor)
    d.text((x, y), s, font=fonte(tam, bold), fill=cor, anchor=anchor)

def grade(img):
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(24 - 16 * t), int(10 - 6 * t), int(44 - 26 * t)))
    for x in range(0, W + 1, 60):
        d.line([(x, 0), (x, CHAO)], fill=(139, 92, 246, 90), width=2)
    for y in range(0, CHAO + 1, 60):
        d.line([(0, y), (W, y)], fill=(139, 92, 246, 90), width=2)
    d.line([(0, CHAO), (W, CHAO)], fill=(168, 85, 247, 200), width=3)
    for i in range(-8, 9):
        d.line([(W / 2 + i * 60, CHAO), (W / 2 + i * 150, H)], fill=(168, 85, 247, 140), width=2)
    for j in (1, 2, 3):
        yy = CHAO + j * j * 9
        d.line([(0, yy), (W, yy)], fill=(168, 85, 247, 140), width=2)
    return d

PELE = (232, 190, 160); CABELO = (88, 28, 135); ROUPA = (18, 18, 24); CALCA = (38, 44, 66)
GUIGO = dict(pele=PELE, cabelo=CABELO, roupa=ROUPA, calca=CALCA, aura=(168, 85, 247))

def linha(d, a, b, larg, cor):
    d.line([a, b], fill=cor, width=int(larg))
    r = larg / 2
    for (x, y) in (a, b):
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor)

def lutador(d, x, base, f, s, pal, pose="idle"):
    quadril = base - 96 * s
    ombro_y = quadril - 62 * s
    ombro_x = x + 3 * s * f
    cab_x, cab_y = ombro_x + 4 * s * f, ombro_y - 30 * s
    # aura
    d.ellipse([x - 46 * s, cab_y - 34 * s, x + 46 * s, base], fill=(168, 85, 247, 55))
    # pernas finas
    if pose == "chute":
        pe_f = (x + 86 * s * f, quadril + 6 * s); pe_t = (x - 16 * s * f, base)
    else:
        pe_f = (x + 24 * s * f, base); pe_t = (x - 24 * s * f, base)
    for pe in (pe_t, pe_f):
        joelho = ((x + pe[0]) / 2 + 9 * s * f, (quadril + pe[1]) / 2)
        linha(d, (x, quadril), joelho, 15 * s, pal["calca"])
        linha(d, joelho, (pe[0], pe[1] - 6 * s), 13 * s, pal["calca"])
        linha(d, (pe[0] - 6 * s * f, pe[1] - 4 * s), (pe[0] + 14 * s * f, pe[1] - 4 * s), 10 * s, (24, 24, 30))
    # cabelao cacheado atras
    for i in range(7):
        yy = cab_y - 14 * s + i * 15 * s
        onda = math.sin(i * 1.7) * 4 * s
        for (cx, cy, r) in [(cab_x - 17 * s * f + onda, yy, 11), (cab_x - 8 * s * f - onda, yy + 6 * s, 10)]:
            d.ellipse([cx - r * s, cy - r * s, cx + r * s, cy + r * s], fill=pal["cabelo"])
        if i < 3:
            cx, cy = cab_x + 15 * s * f + onda, yy + 4 * s
            d.ellipse([cx - 9 * s, cy - 9 * s, cx + 9 * s, cy + 9 * s], fill=pal["cabelo"])
    # torso magrinho + colete
    linha(d, (x, quadril), (ombro_x, ombro_y), 30 * s, (28, 20, 40))
    linha(d, (x - 13 * s * f, quadril), (ombro_x - 14 * s * f, ombro_y), 13 * s, pal["roupa"])
    linha(d, (x + 13 * s * f, quadril), (ombro_x + 14 * s * f, ombro_y), 13 * s, pal["roupa"])
    texto(d, "DM", ombro_x + 2 * s * f, ombro_y + 22 * s, int(15 * s), pal["aura"])
    # bracos finos
    of = (ombro_x + 12 * s * f, ombro_y + 6 * s)
    ot = (ombro_x - 12 * s * f, ombro_y + 6 * s)
    if pose == "soco":
        linha(d, of, (of[0] + 62 * s * f, of[1] + 4 * s), 11 * s, pal["pele"])
        mx = of[0] + 68 * s * f
        d.ellipse([mx - 9 * s, of[1] - 5 * s, mx + 9 * s, of[1] + 13 * s], fill=pal["pele"])
        linha(d, ot, (ot[0] + 10 * s * f, ot[1] + 34 * s), 11 * s, pal["pele"])
    elif pose == "especial":
        linha(d, of, (of[0] + 44 * s * f, of[1] + 16 * s), 11 * s, pal["pele"])
        linha(d, ot, (ot[0] + 52 * s * f, ot[1] + 24 * s), 11 * s, pal["pele"])
        mx = of[0] + 56 * s * f
        d.ellipse([mx - 20 * s, of[1] - 2 * s, mx + 20 * s, of[1] + 38 * s], fill=(168, 85, 247, 140))
    else:  # idle bracos cruzados
        linha(d, ot, (ombro_x + 20 * s * f, ombro_y + 34 * s), 11 * s, pal["pele"])
        linha(d, of, (ombro_x - 16 * s * f, ombro_y + 40 * s), 11 * s, pal["pele"])
        d.ellipse([ombro_x - 26 * s, ombro_y + 14 * s, ombro_x + 30 * s, ombro_y + 50 * s], fill=(168, 85, 247, 90))
    # cabeca
    d.ellipse([cab_x - 19 * s, cab_y - 19 * s, cab_x + 19 * s, cab_y + 19 * s], fill=pal["pele"])
    ex = cab_x + 3 * s * f
    d.ellipse([ex - 11 * s, cab_y - 8 * s, ex + 11 * s, cab_y + 4 * s], fill=(30, 20, 50, 160))
    olho = (20, 16, 28)
    d.ellipse([cab_x + 9 * s * f - 3 * s, cab_y - 5 * s, cab_x + 9 * s * f + 3 * s, cab_y + 1 * s], fill=olho)
    linha(d, (cab_x + 2 * s * f, cab_y - 10 * s), (cab_x + 15 * s * f, cab_y - 8 * s), 3.5 * s, (24, 18, 30))
    d.ellipse([ex - 12 * s, cab_y + 6 * s, ex + 12 * s, cab_y + 13 * s], fill=(28, 20, 34))
    d.polygon([(cab_x - 6 * s, cab_y + 12 * s), (cab_x + 16 * s * f, cab_y + 12 * s),
               (cab_x + 6 * s * f, cab_y + 30 * s)], fill=(28, 20, 34))
    for i in range(-2, 3):
        cx, cy = cab_x + i * 9 * s + 3 * s * f, cab_y - 16 * s + abs(i) * 2.5 * s
        d.ellipse([cx - 9.5 * s, cy - 9.5 * s, cx + 9.5 * s, cy + 9.5 * s], fill=pal["cabelo"])

def caixa(d, r, fundo, borda, raio=12):
    d.rounded_rectangle(r, radius=raio, fill=fundo, outline=borda, width=3)

SPRITES = os.path.join(BASE, "app/src/main/assets/sprites")
FATOR = {"andar": .99, "soco": .92, "chute": .96, "especial": .97,
         "taunt": .98, "agachar": .72, "pular": .82, "hit": .94,
         "correr": .94, "bloquear": .97, "cair": .34, "levantar": .64}
# Proporcao de altura estilo KOF, igual ao alturaEscala do app:
# Batuta maior, Piu menor (sprite aprovado sem alteracao)
ALTURA = {"guigo": 1.02, "rodolpho": 1.12, "nuscas": 1.0, "piu": 0.88,
          "mushi": 1.06, "alex": 1.04}

def tratar_pixel_art(bmp):
    """Igual ao app v0.11: sprite ilustrado suave, saturacao
    leve, sem posterizar nem alfa duro."""
    from PIL import ImageEnhance
    alfa = bmp.getchannel("A")
    rgb = ImageEnhance.Color(bmp.convert("RGB")).enhance(1.10)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.05)
    saida = rgb.convert("RGBA"); saida.putalpha(alfa)
    return saida

def sprite(img, pose, x, base, f, s, personagem="guigo", skin=1,
           escala_x=1.0, escala_y=1.0, rotacao=0.0, alfa=1.0, fantasma_cor=None):
    """Sprite igual ao app (pixel-art SNK, contorno, ancorado embaixo),
    com squash/stretch, inclinacao do tronco (rotacao positiva = pra
    frente) e alfa do rastro/reacao da animacao 0.9.25."""
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", f"{pose}.png")).convert("RGBA"))
    base_alt = ALTURA_LUTADOR * s * ALTURA.get(personagem, 1.0) * FATOR.get(pose, 1.0)
    altura = int(base_alt * escala_y)
    largura = int(base_alt * bmp.width / bmp.height * escala_x)
    bmp = bmp.resize((max(1, largura), max(1, altura)), Image.LANCZOS)
    if f < 0:
        bmp = bmp.transpose(Image.FLIP_LEFT_RIGHT)
    if fantasma_cor is not None:
        # Silhueta solida na cor da aura, igual ao rastro do app
        solido = Image.new("RGBA", bmp.size, fantasma_cor + (0,))
        solido.putalpha(bmp.getchannel("A").point(lambda a: int(a * alfa)))
        bmp = solido
    elif alfa < 1.0:
        bmp.putalpha(bmp.getchannel("A").point(lambda a: int(a * alfa)))
    silhueta = Image.new("RGBA", bmp.size, (8, 4, 18, 0))
    silhueta.putalpha(bmp.getchannel("A").point(lambda a: int(a * 0.85)))
    ox, oy = int(x - largura / 2), int(base - altura)
    if rotacao:
        def girar(im):
            tela = Image.new("RGBA", (largura + 120, altura + 90), (0, 0, 0, 0))
            tela.alpha_composite(im, (60, 90))
            return tela.rotate(-rotacao * f, resample=Image.BICUBIC,
                               center=(60 + largura / 2, 90 + altura))
        silhueta, bmp = girar(silhueta), girar(bmp)
        ox, oy = ox - 60, oy - 90
    for dx, dy in [(-3,0),(3,0),(0,-3),(0,3),(-3,-3),(3,-3),(-3,3),(3,3)]:
        img.paste(silhueta, (ox + dx, oy + dy), silhueta)
    img.paste(bmp, (ox, oy), bmp)

def fundo_luta(nome, meio=480):
    """Cenario igual ao desenharCenario (0.10.0): zoom 1,12x
    ancorado no chao, parallax contra o meio dos lutadores,
    feixe/pocao de luz, brilho no piso, grade de perspectiva,
    vinheta e faixa escura atras do HUD."""
    bmp = Image.open(os.path.join(
        BASE, f"app/src/main/assets/cenarios/{nome}.png")).convert("RGB")
    dx = max(-26, min(26, (480 - meio) * 0.06))
    img = Image.new("RGB", (W, H))
    from PIL import ImageEnhance, ImageFilter
    bmp = bmp.filter(ImageFilter.GaussianBlur(3))
    bmp = ImageEnhance.Color(bmp).enhance(0.72)
    bmp = ImageEnhance.Brightness(bmp).enhance(0.84)
    img.paste(bmp.resize((1075, 605), Image.LANCZOS),
              (int(-58 + dx), -38))
    d = ImageDraw.Draw(img, "RGBA")
    cor_luz = {"bar": (250, 180, 90), "terror": (150, 190, 230)}.get(
        nome, (190, 140, 255))
    # feixe de luz suave (elipse pequena ampliada)
    feixe = Image.new("L", (96, 54), 0)
    ImageDraw.Draw(feixe).ellipse([10, 6, 86, 48], fill=52)
    feixe = feixe.resize((W, H), Image.BILINEAR)
    img.paste(Image.new("RGB", (W, H), cor_luz), (0, 0), feixe)
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([90 + dx, CHAO - 26, W - 90 + dx, CHAO + 58],
              fill=cor_luz + (34,))
    for y in range(CHAO, H):  # brilho do piso -> escuro embaixo
        t = (y - CHAO) / max(1, H - CHAO)
        if t < 0.4:
            d.line([(0, y), (W, y)],
                   fill=(255, 255, 255, int(46 * (1 - t / 0.4))))
        else:
            d.line([(0, y), (W, y)],
                   fill=(0, 0, 0, int(120 * (t - 0.4) / 0.6)))
    for gx in range(-7, 8):
        d.line([(480 + gx * 72 + dx * 1.8, CHAO),
                (480 + gx * 175 + dx * 1.8, H)],
               fill=(255, 255, 255, 58), width=2)
    for gy in (CHAO + 12, CHAO + 30, CHAO + 54):
        d.line([(0, gy), (W, gy)], fill=(255, 255, 255, 58), width=2)
    d.rectangle([0, CHAO + 8, W, CHAO + 12], fill=(0, 0, 0, 120))
    d.rectangle([0, CHAO + 6, W, CHAO + 8], fill=(255, 255, 255, 90))
    # vinheta radial: elipse pequena ampliada com blur do resize
    vinheta = Image.new("L", (96, 54), 150)
    vd = ImageDraw.Draw(vinheta)
    vd.ellipse([8, 4, 88, 50], fill=0)
    vinheta = vinheta.resize((W, H), Image.BILINEAR)
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), vinheta)
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(128):
        d.line([(0, y), (W, y)],
               fill=(4, 2, 12, int(150 * (1 - y / 128))))
    return img

def ambiente(img, nome, frente=False, t=3.7):
    """Igual ao desenharAmbiente do app (0.10.0): brasas no bar,
    poeira fria no terror, motas roxas na pratica."""
    d = ImageDraw.Draw(img, "RGBA")
    n = 14 if frente else 22
    for i in range(n):
        semente = i * 173.3 + (57 if frente else 0)
        vel = 12 + (i % 5) * 5
        x = (semente * 3.7 + t * vel *
             (1.6 if nome == "terror" else 0.7)) % (W + 60) - 30
        y = (semente * 1.31) % 430 + 40 + \
            math.sin(t * (0.7 + (i % 4) * 0.23) + semente) * 14 - \
            ((t * 9 + semente) % 60 if nome == "bar" else 0)
        alfa = (46 if frente else 70) + int(
            34 * (0.5 + 0.5 * math.sin(t * 2.1 + i * 1.7)))
        cor = {"bar": (255, 190, 110),
               "terror": (175, 200, 230)}.get(nome, (200, 160, 255))
        r = (2.6 if frente else 1.8) + (i % 3) * 0.8
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor + (alfa,))
    if frente and nome == "terror":
        for i in range(6):
            x = ((i * 211 + t * 34) % (W + 320)) - 160
            d.ellipse([x, CHAO - 30 - (i % 3) * 12, x + 300,
                       CHAO + 26], fill=(180, 200, 230, 26))
    if frente and nome == "bar":
        for lado in (0, 1):
            for i in range(4):
                ciclo = (t * 0.10 + i * 0.27 + lado * 0.5) % 1
                x = 40 + i * 26 if lado == 0 else W - 40 - i * 26
                d.ellipse([x - 34 - ciclo * 30,
                           CHAO - 60 - ciclo * 300,
                           x + 34 + ciclo * 30,
                           CHAO - ciclo * 300],
                          fill=(255, 200, 150, int(40 * (1 - ciclo))))
    return ImageDraw.Draw(img, "RGBA")

def _poly_barra(x0, larg, y0, y1, incl, esquerda, margem=0):
    if esquerda:
        return [(x0 - margem, y0 - margem), (x0 + larg + margem, y0 - margem),
                (x0 + larg - incl + margem, y1 + margem),
                (x0 - margem, y1 + margem)]
    return [(x0 + incl - margem, y0 - margem), (x0 + larg + margem, y0 - margem),
            (x0 + larg + margem, y1 + margem), (x0 - margem, y1 + margem)]

def barra_vida(d, x0, frac, esquerda, atraso=None):
    """Barra de vida KOF 2002 (0.9.32), igual ao app."""
    larg, y0, y1, incl = 400, 18, 54, 24
    d.polygon([(x, y + 4) for x, y in
               _poly_barra(x0, larg, y0, y1, incl, esquerda, 4)],
              fill=(0, 0, 0, 160))
    d.polygon(_poly_barra(x0, larg, y0, y1, incl, esquerda, 4),
              fill=(38, 40, 52), outline=(210, 216, 232), width=3)
    d.polygon(_poly_barra(x0, larg, y0, y1, incl, esquerda),
              fill=(74, 12, 18))
    # recorte inclinado via mascara
    mascara = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mascara).polygon(
        _poly_barra(x0, larg, y0, y1, incl, esquerda), fill=255)
    camada = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(camada)
    if atraso is not None and atraso > frac:
        if esquerda:
            cd.rectangle([x0 + larg * frac, y0, x0 + larg * atraso, y1],
                         fill=(250, 240, 200))
            cd.rectangle([x0 + larg * atraso - 3, y0, x0 + larg * atraso, y1],
                         fill=(250, 204, 21))
        else:
            cd.rectangle([x0 + larg * (1 - atraso), y0,
                          x0 + larg * (1 - frac), y1], fill=(250, 240, 200))
            cd.rectangle([x0 + larg * (1 - atraso), y0,
                          x0 + larg * (1 - atraso) + 3, y1],
                         fill=(250, 204, 21))
    cor = (52, 220, 110) if frac > .5 else \
        (250, 204, 21) if frac > .25 else (239, 68, 68)
    for y in range(y0, y1):
        t = (y - y0) / (y1 - y0)
        c = tuple(int(cor[i] + ((16, 105, 52)[i] - cor[i]) * t)
                  for i in range(3))
        xa, xb = (x0, x0 + larg * frac) if esquerda else \
            (x0 + larg * (1 - frac), x0 + larg)
        cd.line([(xa, y), (xb, y)], fill=c)
    _fa = atraso if atraso is not None else frac
    if esquerda:
        cd.rectangle([x0, y0, x0 + larg * _fa, y0 + 7], fill=(255, 255, 255, 80))
    else:
        cd.rectangle([x0 + larg * (1 - _fa), y0, x0 + larg, y0 + 7],
                     fill=(255, 255, 255, 80))
    cd.rectangle([x0, y1 - 6, x0 + larg, y1], fill=(0, 0, 0, 60))
    for sx in range(int(x0 + 40), int(x0 + larg), 40):
        cd.rectangle([sx, y0, sx + 2, y1], fill=(0, 0, 0, 90))
    camada.putalpha(Image.composite(camada.getchannel("A"),
                                    Image.new("L", (W, H), 0), mascara))
    return camada

def colar_barra_vida(img, x0, frac, esquerda, atraso=None):
    d = ImageDraw.Draw(img, "RGBA")
    camada = barra_vida(d, x0, frac, esquerda, atraso)
    img.paste(camada, (0, 0), camada)
    return ImageDraw.Draw(img, "RGBA")

def barra_energia(d, x0, frac, esquerda):
    """Barra de energia com stocks (0.9.32), igual ao app.
    x0 antigo (30/690) e ajustado pra moldura nova (28/692)."""
    x0 = 28 if esquerda else 692
    larg, y0, y1, incl = 240, 500, 528, 14
    d.polygon([(x, y + 3) for x, y in
               _poly_barra(x0, larg, y0, y1, incl, esquerda, 3)],
              fill=(0, 0, 0, 150))
    d.polygon(_poly_barra(x0, larg, y0, y1, incl, esquerda, 3),
              fill=(30, 34, 48), outline=(190, 220, 245), width=3)
    d.polygon(_poly_barra(x0, larg, y0, y1, incl, esquerda),
              fill=(8, 18, 34))
    cor = (125, 211, 252) if frac >= .3 else (56, 130, 190)
    for y in range(y0, y1):
        t = (y - y0) / (y1 - y0)
        c = tuple(int(cor[i] + ((8, 60, 130)[i] - cor[i]) * t)
                  for i in range(3))
        xa, xb = (x0, x0 + larg * frac) if esquerda else \
            (x0 + larg * (1 - frac), x0 + larg)
        d.line([(xa, y), (xb, y)], fill=c)
    d.rectangle([x0, y0, x0 + larg, y0 + 7], fill=(255, 255, 255, 110))
    for stock in (.3, .6, .9):
        sx = x0 + larg * stock if esquerda else x0 + larg * (1 - stock)
        d.rectangle([sx - 2, y0, sx + 2, y1], fill=(4, 10, 24, 200))
    stocks = min(3, int(frac * 100 / 30))
    rotulo = "ENERGIA" + (f"  x{stocks}" if stocks else "")
    texto(d, rotulo, x0 + 8 if esquerda else x0 + larg - 8, 514, 15,
          (210, 240, 255), anchor="lm" if esquerda else "rm")

def timer_hud(d, valor):
    """Timer central grande com moldura dourada (0.9.32)."""
    d.rounded_rectangle([441, 14, 525, 82], radius=10, fill=(0, 0, 0, 150))
    caixa(d, [438, 10, 522, 78], (8, 6, 20, 245), (250, 204, 21), 10)
    d.rounded_rectangle([443, 15, 517, 73], radius=7,
                        outline=(120, 90, 30), width=2)
    texto_contorno(d, valor, 480, 44, 46, (255, 255, 255), (60, 30, 0)) \
        if 'texto_contorno' in globals() else \
        texto(d, valor, 480, 44, 46, (255, 255, 255))

def losangos_round(d, vitorias_esq, vitorias_dir):
    for i in range(2):
        for cx, venceu in [(398 + i * 28, vitorias_esq > i),
                           (562 - i * 28, vitorias_dir > i)]:
            pts = [(cx, 76), (cx + 11, 88), (cx, 100), (cx - 11, 88)]
            d.polygon(pts, fill=(250, 204, 21) if venceu else (20, 16, 36, 90),
                      outline=(255, 255, 255) if venceu
                      else (255, 255, 255, 160), width=2)

# ---- efeitos da animacao 0.9.25, iguais aos do app ----
def sombra(img, x, altura_pulo=0, esc=1.0, contato=1.0):
    d = ImageDraw.Draw(img, "RGBA")
    alt = min(1.0, altura_pulo / 240)
    larg = 98 * (1 - alt * 0.48) * contato * esc
    d.ellipse([x - larg, CHAO - 9, x + larg, CHAO + 11],
              fill=(0, 0, 0, int(150 - alt * 105)))
    d.ellipse([x - larg * .62, CHAO - 6, x + larg * .62, CHAO + 8],
              fill=(0, 0, 0, int(72 - alt * 52)))
    d.ellipse([x - larg * .38, CHAO - 4, x + larg * .38, CHAO + 6],
              fill=(0, 0, 0, int(175 - alt * 150)))

def poeira(d, x, forca=1.0, quantidade=9):
    for i in range(quantidade):
        lado = 1 if i % 2 == 0 else -1
        px = x + lado * (14 + (i * 37) % 46) * forca
        py = CHAO - 4 - (i * 23) % 16
        r = (12 + (i * 17) % 17) * forca
        d.ellipse([px - r, py - r * .62, px + r, py + r * .62],
                  fill=(203, 190, 220, 72))

def anel_chao(d, x, raio=76):
    d.ellipse([x - raio, CHAO + 2 - raio * .2, x + raio, CHAO + 2 + raio * .2],
              outline=(203, 190, 220, 130), width=3)

def impacto(d, x, y, dir_=1, cor=(250, 204, 21), forca=1.0):
    r = 52 * forca
    d.ellipse([x - r, y - r, x + r, y + r], outline=cor + (215,), width=5)
    d.ellipse([x - r * .62, y - r * .62, x + r * .62, y + r * .62],
              outline=(255, 255, 255, 190), width=3)
    for i in range(10):
        ang = (i / 9 - .5) * 1.7
        comp = (72 + (i * 37) % 58) * forca
        d.line([(x, y), (x + dir_ * math.cos(ang) * comp,
                         y + math.sin(ang) * comp)],
               fill=cor + (235,), width=3)
    for dy in (-34, -11, 16, 37):
        d.line([(x - 8 * dir_, y + dy * forca),
                (x + 58 * dir_, y + dy * forca)],
               fill=(255, 255, 255, 170), width=3)

def linhas_velocidade(d, x, y, dir_=1, cor=(168, 85, 247), n=5):
    for i in range(n):
        yy = y - 70 + i * 34
        comp = 58 + (i * 31) % 50
        d.line([(x - dir_ * comp, yy), (x, yy)], fill=cor + (150,), width=4)

def titulo_render(d, titulo, subtitulo):
    caixa(d, [60, 14, 900, 84], (10, 5, 24, 225), (250, 204, 21), 12)
    texto(d, titulo, 480, 38, 26 if len(titulo) > 30 else 27, (250, 204, 21))
    texto(d, subtitulo, 480, 66, 14, (216, 180, 254), bold=False)

def cor_olhos(skin):
    return {2: (192, 132, 252), 3: (74, 222, 128),
            4: (96, 165, 250), 5: (250, 204, 21)}.get(
                skin, (255, 60, 60))


def assombrado_forma(img, cx, base, altura, flip=1, olho=(255, 60, 60),
                     aura=True):
    """ASSOMBRADO (0.9.32): silhueta de pessoa de verdade - sprite
    idle do Darkness escurecido, contorno roxo, olhos em fenda.
    Igual ao desenharAssombradoForma do app."""
    d = ImageDraw.Draw(img, "RGBA")
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, "guigo", "skin1", "idle.png")).convert("RGBA"))
    largura = int(altura * bmp.width / bmp.height)
    bmp = bmp.resize((largura, int(altura)), Image.LANCZOS)
    if flip < 0:
        bmp = bmp.transpose(Image.FLIP_LEFT_RIGHT)
    if aura:
        d.ellipse([cx - largura / 2 - altura * .10, base - altura * 1.03,
                   cx + largura / 2 + altura * .10, base + altura * .02],
                  fill=(46, 8, 78, 90))
    contorno = Image.new("RGBA", bmp.size, (92, 40, 150, 0))
    contorno.putalpha(bmp.getchannel("A").point(lambda a: int(a * .8)))
    solido = Image.new("RGBA", bmp.size, (5, 3, 14, 0))
    solido.putalpha(bmp.getchannel("A"))
    ox, oy = int(cx - largura / 2), int(base - altura)
    passo = max(1, int(altura * .007))
    for dx, dy in [(-passo,0),(passo,0),(0,-passo),(0,passo)]:
        img.paste(contorno, (ox + dx, oy + dy), contorno)
    img.paste(solido, (ox, oy), solido)
    d = ImageDraw.Draw(img, "RGBA")
    olho_y = base - altura * .918
    olho_x = cx + flip * largura * .13
    sep = largura * .055
    raio = max(1.2, altura * .008)
    for ex in (olho_x - sep, olho_x + sep):
        d.ellipse([ex - raio*1.5, olho_y - raio*1.5,
                   ex + raio*1.5, olho_y + raio*1.5], fill=olho + (110,))
    d.line([(olho_x - sep - raio*1.8, olho_y - raio*.7),
            (olho_x - sep + raio*1.8, olho_y + raio*.4)],
           fill=olho, width=max(2, int(raio*1.15)))
    d.line([(olho_x + sep + raio*1.8, olho_y - raio*.7),
            (olho_x + sep - raio*1.8, olho_y + raio*.4)],
           fill=olho, width=max(2, int(raio*1.15)))
    return ImageDraw.Draw(img, "RGBA")

def celula_assombrado(img, skin, r):
    """Celula do Assombrado: silhueta de pessoa em guarda,
    corpo inteiro, igual ao app."""
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(r, fill=(24, 10, 46))
    assombrado_forma(img, (r[0] + r[2]) / 2, r[3] - 1,
                     (r[3] - r[1]) * 0.98, olho=cor_olhos(skin))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(r, outline=(220, 228, 255, 220), width=2)

def retrato(img, personagem, skin, r, silhueta=False, chefe=False):
    """Retrato da grade: recorte do rosto/ombros do sprite idle,
    igual ao desenharRetrato do app. Em silhueta: preto solido
    com olhos brilhantes (chefao/time da CPU)."""
    d = ImageDraw.Draw(img, "RGBA")
    caixa(d, r, (24, 10, 46, 255), (139, 92, 246), 10)
    if chefe:
        cx = (r[0] + r[2]) / 2
        assombrado_forma(img, cx, r[3] - 2, (r[3] - r[1]) * 0.98,
                         flip=-1 if cx > 480 else 1,
                         olho=cor_olhos(skin), aura=False)
        return
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", "idle.png")).convert("RGBA"))
    recorte = bmp.crop((int(bmp.width * 0.03), 0,
                        int(bmp.width * 0.97), int(bmp.height * 0.36)))
    recorte = recorte.resize((int(r[2] - r[0] - 8), int(r[3] - r[1] - 8)),
                             Image.LANCZOS)
    if silhueta:
        solido = Image.new("RGBA", recorte.size, (0, 0, 0, 0))
        solido.putalpha(recorte.getchannel("A"))
        recorte = solido
    img.paste(recorte, (int(r[0] + 4), int(r[1] + 4)), recorte)
    if silhueta:
        d = ImageDraw.Draw(img, "RGBA")
        olho_y = r[1] + 4 + (r[3] - r[1] - 8) * 0.30
        olho_x = (r[0] + r[2]) / 2
        sep = (r[2] - r[0] - 8) * 0.10
        for ex in (olho_x - sep, olho_x + sep):
            d.ellipse([ex - 6, olho_y - 6, ex + 6, olho_y + 6],
                      fill=(220, 38, 38, 110))
            d.ellipse([ex - 2.6, olho_y - 2.6, ex + 2.6, olho_y + 2.6],
                      fill=(255, 60, 60))

def chamas(d, forca=1.0, t=1.0):
    """Fogo pela tela toda igual ao desenharChamas do app (t fixo
    no render; no app anima pelo tempoGlobal)."""
    for i in range(26):
        x = i * (W / 25)
        onda = math.sin(t * 3.1 + i * 1.7) * 0.5 + math.sin(t * 5.3 + i * 0.9) * 0.5
        h = (52 + 34 * (0.5 + 0.5 * onda)) * forca
        larg = 34
        d.polygon([(x - larg, H), (x - larg * 0.4, H - h * 0.55),
                   (x + onda * 14, H - h), (x + larg * 0.4, H - h * 0.55),
                   (x + larg, H)], fill=(220, 38, 38, 120))
        d.polygon([(x - larg * 0.55, H), (x - larg * 0.2, H - h * 0.34),
                   (x + onda * 9, H - h * 0.62),
                   (x + larg * 0.2, H - h * 0.34), (x + larg * 0.55, H)],
                  fill=(249, 115, 22, 150))
    for i in range(26):
        x = i * (W / 25) + 18
        onda = math.sin(t * 3.6 + i * 2.2) * 0.5 + math.sin(t * 5.9 + i * 1.1) * 0.5
        h = (30 + 22 * (0.5 + 0.5 * onda)) * forca
        larg = 30
        d.polygon([(x - larg, 0), (x - larg * 0.4, h * 0.55),
                   (x + onda * 16, h), (x + larg * 0.4, h * 0.55),
                   (x + larg, 0)], fill=(220, 38, 38, 95))
        d.polygon([(x - larg * 0.55, 0), (x - larg * 0.2, h * 0.34),
                   (x + onda * 10, h * 0.62),
                   (x + larg * 0.2, h * 0.34), (x + larg * 0.55, 0)],
                  fill=(249, 115, 22, 120))
    for lado in (0, 1):
        for i in range(9):
            y = H - i * 62
            onda = math.sin(t * 2.7 + i * 1.3 + lado * 2.1)
            comp = (30 + 20 * (0.5 + 0.5 * onda)) * forca
            x0 = 0 if lado == 0 else W
            dir_ = 1 if lado == 0 else -1
            d.polygon([(x0, y - 30), (x0 + dir_ * comp * 0.6, y - 8),
                       (x0 + dir_ * comp, y - 26 + onda * 10),
                       (x0 + dir_ * comp * 0.5, y + 12), (x0, y + 30)],
                      fill=(234, 88, 12, 100))
    for i in range(46):
        semente = i * 137.5
        velocidade = 34 + (i % 7) * 9
        y = H - ((t * velocidade + semente) % (H + 40))
        x = (semente * 7.3) % W + math.sin(t * 1.8 + i) * 16
        raio = 1.6 + (i % 4) * 0.9
        alfa = int(90 + 120 * (0.5 + 0.5 * math.sin(t * 4 + i * 2.3)))
        cor = (250, 204, 21, alfa) if i % 5 == 0 else (249, 115, 22, alfa)
        d.ellipse([x - raio, y - raio, x + raio, y + raio], fill=cor)

def chamas_logo(d, centro_y, largura, altura, t=1.0):
    """Lavaredas em volta do logo igual ao desenharChamasLogo do app
    (t fixo no render; no app dancam pelo tempoGlobal)."""
    rx, ry = largura * 0.46, altura * 0.44
    for i in range(30):
        ang = i * (6.2832 / 30)
        onda = math.sin(t * 4.2 + i * 1.9) * 0.5 + math.sin(t * 6.7 + i * 0.8) * 0.5
        comp = altura * (0.10 + 0.07 * (0.5 + 0.5 * onda))
        bx, by = 480 + math.cos(ang) * rx, centro_y + math.sin(ang) * ry
        px = bx + math.cos(ang) * comp + onda * altura * 0.03
        py = by + math.sin(ang) * comp - comp * 0.55
        tx, ty = -math.sin(ang) * altura * 0.045, math.cos(ang) * altura * 0.045
        d.polygon([(bx - tx, by - ty),
                   (bx + (px - bx) * 0.4 - tx * 0.5, by + (py - by) * 0.4 - ty * 0.5),
                   (px, py),
                   (bx + (px - bx) * 0.4 + tx * 0.5, by + (py - by) * 0.4 + ty * 0.5),
                   (bx + tx, by + ty)], fill=(220, 38, 38, 110))
        d.polygon([(bx - tx * 0.55, by - ty * 0.55),
                   (bx + (px - bx) * 0.25, by + (py - by) * 0.25),
                   (bx + (px - bx) * 0.62, by + (py - by) * 0.62),
                   (bx + (px - bx) * 0.25 + tx * 0.3, by + (py - by) * 0.25 + ty * 0.3),
                   (bx + tx * 0.55, by + ty * 0.55)], fill=(249, 115, 22, 140))
    for i in range(18):
        semente = i * 61.7
        ciclo = (t * (0.14 + (i % 5) * 0.03) + semente) % 1
        x = 480 + math.sin(semente * 3.1) * rx + math.sin(t * 2.6 + i * 1.7) * altura * 0.04
        y = centro_y + ry - ciclo * altura * 1.05
        alfa = int(200 * (1 - ciclo))
        cor = (250, 204, 21, alfa) if i % 4 == 0 else (249, 115, 22, alfa)
        raio = altura * 0.008 + (i % 3) * 1.2
        d.ellipse([x - raio, y - raio, x + raio, y + raio], fill=cor)

def logo(img, centro_y, altura):
    """Logo oficial (assets/logo.png) igual ao desenharLogo do app."""
    bmp = Image.open(os.path.join(
        BASE, "app/src/main/assets/logo.png")).convert("RGBA")
    largura = int(altura * bmp.width / bmp.height)
    d = ImageDraw.Draw(img, "RGBA")
    pulso = 0.5 + 0.5 * math.sin(2.0)
    d.ellipse([480 - altura * 0.52, centro_y - altura * 0.52,
               480 + altura * 0.52, centro_y + altura * 0.52],
              fill=(249, 115, 22, int(36 + 30 * pulso)))
    chamas_logo(d, centro_y, largura, altura)
    bmp = bmp.resize((largura, int(altura)), Image.LANCZOS)
    img.paste(bmp, (int(480 - largura / 2), int(centro_y - altura / 2)), bmp)

# ---- TITULO (estilo arcade, arte original nossa) ----
img = Image.new("RGB", (W, H)); d = grade(img)
chamas(d)
logo(img, 222, 408)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "By DarknessMetal7", 480, 430, 22, (216, 180, 254), bold=False)
# TOQUE PARA COMECAR aceso (no app pisca)
texto(d, "TOQUE PARA COMEÇAR", 480, 472, 40, (250, 204, 21))
texto(d, "versão 0.12.0 · sem tocar, a demonstração começa sozinha",
      480, 516, 16, (150, 130, 185), bold=False)
img.save(os.path.join(RENDERS, "00-titulo.png"))

# ---- MENU ----
img = Image.new("RGB", (W, H)); d = grade(img)
chamas(d, 0.72)
logo(img, 70, 130)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "By DarknessMetal7", 480, 142, 17, (216, 180, 254), bold=False)
descricoes = ["vença todos + chefão", "times estilo KOF",
              "escolha o oponente", "contra um amigo",
              "aprenda os golpes", "recordes do fliperama",
              "tempo, som e cenário", "quem fez o jogo"]
for i, nome in enumerate(["ARCADE", "3 CONTRA 3", "VERSUS",
                          "2 JOGADORES", "TREINO", "PONTUAÇÕES",
                          "OPÇÕES", "CRÉDITOS"]):
    y = 158 + i * 41
    r = [232, y, 728, y + 36]
    painel = [(r[0] + 22, r[1]), (r[2], r[1]),
              (r[2] - 22, r[3]), (r[0], r[3])]
    d.polygon(painel, fill=(20, 10, 38, 215), outline=(139, 92, 246), width=3)
    d.rectangle([r[0] + 14, r[1] + 6, r[0] + 24, r[3] - 6], fill=(109, 40, 217))
    texto(d, "▶", r[0] + 52, y + 18, 22, (250, 204, 21))
    texto(d, nome, 345, y + 18, 25, (255, 255, 255), anchor="lm")
    texto(d, descricoes[i], r[2] - 30, y + 18, 14, (200, 180, 230),
          anchor="rm", bold=False)
texto(d, "versão 0.12.0 - toque numa opção", 480, 516, 16, (180, 160, 210), bold=False)
img.save(os.path.join(RENDERS, "01-menu.png"))

# ---- SELECAO (igualzinha ao layout da referencia, cores nossas) ----
def fundo_selecao(img):
    """Arena com trelica, holofotes e brilho roxo/azul, igual ao
    desenharFundoSelecao do app."""
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=(int(18 - 13 * t), int(14 - 11 * t), int(48 - 32 * t)))
    d.ellipse([225, 35, 735, 475], fill=(88, 28, 135, 64))
    for yy in (24, 54):
        d.line([(0, yy), (W, yy)], fill=(125, 211, 252, 90), width=2)
    x = -40
    while x < W:
        d.line([(x, 0), (x + 70, 58)], fill=(125, 211, 252, 90), width=2)
        d.line([(x + 70, 0), (x, 58)], fill=(125, 211, 252, 90), width=2)
        x += 80
    for hx in (300, 480, 660):
        d.polygon([(hx, 66), (hx - 115, 435), (hx + 115, 435)],
                  fill=(125, 211, 252, 26))
        d.ellipse([hx - 30, 52, hx + 30, 112], fill=(125, 211, 252, 70))
        d.ellipse([hx - 15, 67, hx + 15, 97], fill=(205, 242, 255, 205))
    d.rectangle([0, 452, W, H], fill=(10, 5, 26, 130))
    d.rectangle([0, 452, W, 455], fill=(168, 85, 247, 150))
    return d

def celula_selecao(img, personagem, skin, r):
    """Quadrinho da grade: rosto/ombros preenchendo a celula alta,
    igual ao desenharCelulaSelecao do app."""
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(r, fill=(24, 10, 46))
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", "idle.png")).convert("RGBA"))
    recorte = bmp.crop((int(bmp.width * 0.16), 0,
                        int(bmp.width * 0.84), int(bmp.height * 0.38)))
    recorte = recorte.resize((int(r[2] - r[0] - 2), int(r[3] - r[1] - 2)),
                             Image.LANCZOS)
    img.paste(recorte, (int(r[0] + 1), int(r[1] + 1)), recorte)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(r, outline=(220, 228, 255, 220), width=2)

def texto_contorno(d, s, x, y, tam, cor, contorno):
    for dx, dy in [(-3,0),(3,0),(0,-3),(0,3),(-3,-3),(3,-3),(-3,3),(3,3)]:
        texto(d, s, x + dx, y + dy, tam, contorno)
    texto(d, s, x, y, tam, cor)

img = Image.new("RGB", (W, H)); d = fundo_selecao(img)
# Imagem grande dos selecionados dos lados, atras da grade
d.ellipse([16, 66, 260, 524], fill=(168, 85, 247, 76))
d.ellipse([700, 66, 944, 524], fill=(239, 68, 68, 64))
d.ellipse([52, 516, 224, 538], fill=(0, 0, 0, 150))
d.ellipse([736, 516, 908, 538], fill=(0, 0, 0, 150))
# De frente um pro outro: Mushi olhando pra direita, Alex
# espelhado pra olhar pra esquerda (0.11.0: caracteristicas)
sprite(img, "idle", 138, 542, 1, 1.466 / ALTURA["mushi"], personagem="mushi", skin=1)
sprite(img, "idle", 822, 542, -1, 1.466 / ALTURA["alex"], personagem="alex", skin=1)
d = ImageDraw.Draw(img, "RGBA")
# Topo centro: menu/voltar e o infinito
caixa(d, [424, 8, 536, 38], (12, 6, 28, 245), (139, 92, 246), 6)
texto(d, "≡ VOLTAR", 480, 23, 17, (255, 255, 255))
d.ellipse([456, 56, 480, 76], outline=(165, 220, 255), width=4)
d.ellipse([480, 56, 504, 76], outline=(165, 220, 255), width=4)
texto(d, "ARCADE", 480, 94, 15, (216, 180, 254), bold=False)
# Costume no topo: jogador a esquerda, CPU a direita
texto(d, "COSTUME", 14, 16, 15, (250, 204, 21), anchor="lm")
texto(d, "Azul Cibernético", 250, 16, 13, (216, 180, 254),
      anchor="rm", bold=False)
d.rectangle([14, 30, 250, 52], fill=(250, 204, 21))
d.rectangle([14, 30, 52, 52], fill=(109, 40, 217))
d.rectangle([212, 30, 250, 52], fill=(109, 40, 217))
texto(d, "◀", 33, 41, 18, (255, 255, 255))
texto(d, "▶", 231, 41, 18, (255, 255, 255))
texto(d, "01 / 05", 132, 41, 18, (30, 16, 8))
texto(d, "Jeans Azul", 710, 16, 13, (216, 180, 254), anchor="lm", bold=False)
texto(d, "COSTUME CPU", 946, 16, 15, (248, 113, 113), anchor="rm")
d.rectangle([710, 30, 946, 52], fill=(220, 38, 38))
d.rectangle([710, 30, 748, 52], fill=(60, 16, 30))
d.rectangle([908, 30, 946, 52], fill=(60, 16, 30))
texto(d, "2P", 729, 41, 14, (255, 255, 255))
texto(d, "2P", 927, 41, 14, (255, 255, 255))
texto(d, "01 / 05", 828, 41, 18, (255, 255, 255))
# Nome grande embaixo, na direcao da canela de cada selecionado
for faixa, cor in [([6, 408, 270, 452], (250, 204, 21)),
                   ([690, 408, 954, 452], (248, 113, 113))]:
    d.rectangle(faixa, fill=(8, 4, 24, 185))
    d.rectangle([faixa[0], faixa[1], faixa[2], faixa[1] + 3], fill=cor)
    d.rectangle([faixa[0], faixa[3] - 3, faixa[2], faixa[3]], fill=cor)
texto_contorno(d, "MUSHI", 138, 430, 38, (255, 255, 255), (109, 40, 217))
texto_contorno(d, "ALEX", 822, 430, 38, (255, 255, 255), (185, 28, 28))
texto(d, "Sales Mushimba · Talento · Drama · Amigo", 138, 466, 11.5,
      (216, 180, 254), bold=False)
texto(d, "Freire · Dramático · Pavio Curto", 822, 466, 14, (216, 180, 254), bold=False)
# Grade grande no centro: 6 + 10 + 10 + 6; so os primeiros 6
# quadrinhos tem personagem, todos os outros ficam vazios
defs = [("guigo", 1), ("rodolpho", 1), ("nuscas", 1), ("piu", 1),
        ("mushi", 1), ("alex", 1), ("assombrado", 1)]
indice = 0
for linha, colunas in enumerate([6, 10, 10, 6]):
    largura_grade = colunas * 38 + (colunas - 1) * 2
    x0 = 480 - largura_grade / 2
    y0 = 150 + linha * 66
    for coluna in range(colunas):
        r = [x0 + coluna * 40, y0, x0 + coluna * 40 + 38, y0 + 64]
        if indice < len(defs):
            personagem, skin = defs[indice]
            celula_assombrado(img, skin, r) if personagem == "assombrado" else celula_selecao(img, personagem, skin, r)
            d = ImageDraw.Draw(img, "RGBA")
            if indice == 4:  # Mushi, escolha do jogador
                d.rectangle([r[0]-2, r[1]-2, r[2]+2, r[3]+2],
                            outline=(250, 204, 21), width=4)
                d.rectangle([r[0], r[1], r[0] + 20, r[1] + 16],
                            fill=(250, 204, 21))
                texto(d, "1P", r[0] + 10, r[1] + 8, 11, (30, 16, 8))
            elif indice == 5:  # Alex, CPU
                d.rectangle([r[0]-2, r[1]-2, r[2]+2, r[3]+2],
                            outline=(248, 113, 113), width=3)
                d.rectangle([r[2] - 20, r[1], r[2], r[1] + 16],
                            fill=(220, 38, 38))
                texto(d, "2P", r[2] - 10, r[1] + 8, 11, (255, 255, 255))
        else:
            d.rectangle(r, fill=(10, 8, 30, 225),
                        outline=(180, 190, 255, 140), width=2)
            d.rectangle([r[0] + 4, r[1] + 4, r[2] - 4, r[3] - 4],
                        outline=(139, 92, 246, 45), width=1)
            texto(d, "?", (r[0] + r[2]) / 2, (r[1] + r[3]) / 2,
                  30, (167, 139, 250, 200))
        indice += 1
# "?" preto/vermelho com chamas no centro da grade (roleta aleatoria):
# celula 2x2 preenchendo exatamente os quatro quadrinhos atras dela
import math
rc = [441, 216, 519, 346]
d.ellipse([rc[0] - 14, rc[1] - 14, rc[2] + 14, rc[3] + 14],
          fill=(220, 38, 38, 90))
caixa(d, rc, (5, 2, 2), (220, 38, 38), 6)
for camada, cor in enumerate([(185, 28, 28), (234, 88, 12), (250, 204, 21)]):
    altura_base = (rc[3] - rc[1]) * (0.78 - camada * 0.18)
    for i in range(7):
        cx = rc[0] + 8 + i * (rc[2] - rc[0] - 16) / 6
        tremula = math.sin(i * 1.7 + camada) * 7
        altura = altura_base + tremula - abs(i - 3) * 5
        largura = 11 - camada * 2.5
        base_y = rc[3] - 2
        d.polygon([(cx - largura, base_y),
                   (cx - largura, base_y - altura * 0.55),
                   (cx + tremula * 0.4, base_y - altura),
                   (cx + largura, base_y - altura * 0.55),
                   (cx + largura, base_y)], fill=cor)
texto_contorno(d, "?", 480, 272, 72, (0, 0, 0), (220, 38, 38))
texto(d, "ALEATÓRIO", 480, 330, 12, (255, 255, 255))
# Centro embaixo da grade: VS, oponentes e botao LUTAR no centro
# (sem quadro no canto; no Arcade tambem nao ha caixa no canto
# esquerdo, ela so existe no Versus/Treino pra trocar oponente)
texto_contorno(d, "VS", 480, 430, 28, (250, 204, 21), (109, 40, 217))
texto(d, "Oponentes: BATUTA → NUSCAS → PIU → MUSHI → ALEX → ???", 480, 454, 15,
      (200, 180, 230), bold=False)
caixa(d, [370, 472, 590, 518], (109, 40, 217), (250, 204, 21), 4)
texto(d, "LUTAR! ▶", 480, 495, 24, (255, 255, 255))
texto(d, "versão 0.12.0", 480, 528, 12, (150, 130, 185), bold=False)
# Player 1 / Player 2 nos cantos de baixo
caixa(d, [10, 490, 196, 534], (12, 6, 28, 255), (250, 204, 21), 6)
caixa(d, [764, 490, 950, 534], (12, 6, 28, 255), (248, 113, 113), 6)
texto(d, "PLAYER", 20, 500, 13, (255, 255, 255), anchor="lm")
texto(d, "1", 30, 520, 30, (250, 204, 21), anchor="lm")
retrato(img, "mushi", 1, [78, 495, 118, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "VOCÊ", 126, 514, 15, (250, 204, 21), anchor="lm")
texto(d, "PLAYER", 940, 500, 13, (255, 255, 255), anchor="rm")
texto(d, "2", 930, 520, 30, (248, 113, 113), anchor="rm")
retrato(img, "alex", 1, [842, 495, 882, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "CPU", 834, 514, 15, (248, 113, 113), anchor="rm")
img.save(os.path.join(RENDERS, "02-selecao.png"))

def controles(d, especial="ESPECIAL"):
    """Direcional em cruz + SOCO/CHUTE/ESPECIAL + TAUNT, igual ao
    desenharControles do app."""
    cruz = [(91,319),(149,319),(149,375),(205,375),(205,433),(149,433),
            (149,489),(91,489),(91,433),(35,433),(35,375),(91,375)]
    d.polygon([(x, y + 4) for x, y in cruz], fill=(0, 0, 0, 100))
    d.polygon(cruz, fill=(20, 10, 38, 118), outline=(168, 85, 247, 210), width=3)
    d.ellipse([96, 380, 144, 428], fill=(46, 16, 101, 200),
              outline=(216, 180, 254, 220), width=3)
    d.ellipse([105, 389, 119, 403], fill=(255, 255, 255, 160))
    texto(d, "▲", 120, 346, 30, (255, 255, 255))
    texto(d, "▼", 120, 462, 30, (255, 255, 255))
    texto(d, "◀", 63, 406, 30, (255, 255, 255))
    texto(d, "▶", 177, 406, 30, (255, 255, 255))
    def botao_redondo(cx, cy, raio, rot, cor):
        d.ellipse([cx-raio, cy-raio+4, cx+raio, cy+raio+4], fill=(0,0,0,100))
        d.ellipse([cx-raio, cy-raio, cx+raio, cy+raio],
                  fill=(20,10,38,118), outline=cor + (215,), width=4)
        br = raio * 0.34
        d.ellipse([cx-raio*0.32-br, cy-raio*0.36-br, cx-raio*0.32+br, cy-raio*0.36+br],
                  fill=(255,255,255,55))
        texto(d, rot, cx, cy, 14 if len(rot) > 5 else 16, (255, 255, 255))
    botao_redondo(690, 424, 40, "SOCO", (239, 68, 68))
    botao_redondo(795, 424, 40, "CHUTE", (56, 189, 248))
    botao_redondo(900, 424, 40, especial, (168, 85, 247))
    botao_redondo(480, 472, 34, "TAUNT", (250, 204, 21))

# ---- LUTA ----
img = fundo_luta("bar", meio=480)
d = ambiente(img, "bar")
# Camera dinamica (0.10.0): lutadores perto = zoom ~1,09x
for x, cor_aura in ((327, (249, 115, 22)), (654, (168, 85, 247))):
    d.ellipse([x - 160, CHAO - 14, x + 160, CHAO + 20],
              fill=cor_aura + (30,))
for x in (327, 654):
    d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11], fill=(0, 0, 0, 150))
    d.ellipse([x - 61, CHAO - 6, x + 61, CHAO + 8], fill=(0, 0, 0, 80))
    d.ellipse([x - 37, CHAO - 4, x + 37, CHAO + 6], fill=(0, 0, 0, 170))
# Alex no Dash Punch (SOCAO, sem projetil) avancando pro Darkness;
# linhas de velocidade laranja atras dele, igual ao espirito do golpe
for dy in (-60, -24, 16, 55):
    d.line([(130, CHAO - 196 + dy), (268, CHAO - 196 + dy)],
           fill=(249, 115, 22, 170), width=5)
sprite(img, "especial", 327, CHAO, 1, 1.09, personagem="alex", skin=1); d = ImageDraw.Draw(img, "RGBA")
# Darkness idle skin1 nasce pra esquerda: sem espelhar ele olha pra
# esquerda, de frente pro Alex (correcao centralizada no app)
sprite(img, "bloquear", 654, CHAO, -1, 1.09, personagem="guigo", skin=1)
d = ambiente(img, "bar", frente=True); d = ImageDraw.Draw(img, "RGBA")
texto(d, "SOCÃO!", 327, CHAO - ALTURA_LUTADOR * ALTURA["alex"] * 0.97 - 18, 22, (249, 115, 22))
# HUD
d = colar_barra_vida(img, 28, 96 / 110, True, atraso=1.0)
d = colar_barra_vida(img, 532, 0.82, False, atraso=0.93)
timer_hud(d, "47")
texto(d, "ARCADE 1/6 · 012340 PTS", 92, 114, 17, (250,204,21), anchor="lm")
texto_contorno(d, "3 HITS!", 150, 150, 36, (250, 204, 21), (120, 40, 0))
texto(d, "USINA DO METAL", 480, 522, 13, (255,255,255), bold=False)
retrato(img,"alex",1,[28,60,84,116]); retrato(img,"guigo",1,[876,60,932,116]); d=ImageDraw.Draw(img,"RGBA")
texto(d, "ALEX", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "DARKNESS", 868, 86, 24, (255, 255, 255), anchor="rm")
losangos_round(d, 1, 0)
for (x0, frac, esq) in [(30, 0.55, True), (690, 0.35, False)]:
    barra_energia(d, x0, frac, esq)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d, especial="SOCÃO")  # rotulo do Alex
img.save(os.path.join(RENDERS, "03-luta.png"))

# ---- VITORIA (Mushi: fala muito, birra, bom amigo) ----
img = fundo_luta("bar", meio=480); d=ImageDraw.Draw(img,"RGBA")
d.rectangle([0,0,W,H],fill=(0,0,0,150))
d.ellipse([406,322,554,342],fill=(0,0,0,140))
sprite(img,"vitoria",480,332,1,0.596,personagem="mushi",skin=1)  # pose de vitoria
d=ImageDraw.Draw(img,"RGBA")
texto(d,"VITÓRIA",480,100,40,(250,204,21))
texto(d,"MUSHI SALES MUSHIMBA",480,142,36,(255,255,255))
texto(d,"Inteligente e talentoso · hoje o drama não me fez desistir, amigo!",480,172,19,(216,180,254),bold=False)
caixa(d,[280,336,680,398],(109,40,217),(250,204,21),16); texto(d,"PRÓXIMO OPONENTE ▶",480,367,32,(255,255,255))
caixa(d,[340,412,620,466],(20,10,38,240),(139,92,246)); texto(d,"MENU",480,439,30,(255,255,255))
img.save(os.path.join(RENDERS,"04-vitoria.png"))

# ---- COMANDOS (pausa > COMANDOS) ----
img = Image.new("RGB", (W, H)); d = grade(img)
d.rectangle([0,0,W,H],fill=(0,0,0,150))
caixa(d,[60,36,900,512],(14,7,30,245),(250,204,21),18)
texto(d,"COMANDOS",480,62,40,(250,204,21))
linhas=[
 "Direcional arcade: ◀ ▶ andar · ▼ agachar · trás defende",
 "Toque duplo ▶▶ + segurar = corrida · ◀◀ = dash pra trás (KOF)",
 "Corrida + ▲ rápido = pulo baixo longo · segurar ▲ = pulo alto",
 "Pousar segurando ▶ retoma a corrida · dash + ▲ = pulo bem longo",
 "SOCO cancela em CHUTE/ESPECIAL · contra-ataque no startup +20%",
 "Defesa trava um pouco (blockstun) e empurra · pouso recupera",
 "Toque durante golpe/defesa/pouso fica no buffer e sai depois",
 "TREINO: OPÇÕES > Hitbox mostra quadros e tempos do golpe",
 "SOCO · CHUTE · ESPECIAL/BEAT do Piu (30) · TAUNT só provoca",
 "BAIXO+especial = forte (50) · TAUNT: Mushi blá-blá/birra, Alex pavio curto",
 "FRENTE+ESPECIAL / TRÁS+ESPECIAL (20; frente = pro oponente):",
 "DARKNESS — frente Garra das Trevas (11) · trás Passo Sombrio invulnerável",
 "BATUTA (death metal/punk) — frente Cabeçada do Riff (14) · trás Gutural de Guarda (6)",
 "NUSCAS (programação · faz o que pode no momento) — frente Teclado Voador (10 + lag) · trás Backup (+18)",
 "PIU (rap · preguiça e mordomia · quack) — frente Sample Giratório (8) · trás Beat de Recuo (5)",
 "MUSHI (talento · drama · programação) — frente Punho Voltaico (13) · trás Campo Magnético",
 "ALEX (dramático · inventa história) — frente Soco Avançando (12) · trás Guarda Recuada",
 "CIMA + ESPECIAL = golpe único de cada personagem:",
 "DARKNESS Teleporte (20) · BATUTA Agarrão/Ombrada Death Metal",
 "NUSCAS Lag carregando (25) · PIU Freestyle no Beat · MUSHI Escudo Overclock (25)",
 "ALEX (dramático, amigos concordam) Cabeçada/Upper (20) · SOCÃO sem magia (30)",
 "3 CONTRA 3: eliminação estilo KOF — quem vence fica em",
 "campo com a vida restante +15%; cai quem perder os 3",
 "ASSOMBRADO (7º): silhueta de pessoa em guarda; o ESPECIAL",
 "alterna a silhueta pro próximo lutador e usa o poder dele;",
 "também troca a cada ~8s ou ao perder 1/3 da vida"]
for i,linha_txt in enumerate(linhas):
    cabecalho = i in (10, 17)
    cor=(250,204,21) if cabecalho else (216,180,254) if (11 <= i <= 16 or i >= 18) else (255,255,255)
    texto(d,linha_txt,480,80+i*13.8,16 if cabecalho else 14.5,cor,bold=cabecalho)
caixa(d,[380,448,580,496],(109,40,217),(250,204,21),12)
texto(d,"VOLTAR",480,467,26,(255,255,255))
img.save(os.path.join(RENDERS,"05-comandos.png"))

# ---- TREINO COM HITBOX LIGADA (0.9.25) ----
# Darkness no soco (frame ativo) contra Batuta parado; quadros
# iguais aos do app: verde corpo (+-42 x 213..23 da base, vezes
# escala), azul empurrao (+-28 x 150..0), vermelho ataque
# (alcance real do soco 92*(0.9+0.1*1.02)=92,8 a partir do centro)
img = fundo_luta("treino", meio=357)
d = ImageDraw.Draw(img, "RGBA")
for x, esc in ((300, 1.02), (415, 1.12)):
    larg = 98 * esc
    d.ellipse([x - larg, CHAO - 9, x + larg, CHAO + 11], fill=(0, 0, 0, 150))
    d.ellipse([x - larg * 0.38, CHAO - 4, x + larg * 0.38, CHAO + 6], fill=(0, 0, 0, 170))
# Darkness a esquerda socando pra direita (pose de soco nasce
# pra direita); Batuta a direita de frente pra ele
sprite(img, "soco", 300, CHAO, 1, 1.0, personagem="guigo", skin=1)
sprite(img, "idle", 415, CHAO, -1, 1.0, personagem="rodolpho", skin=1)
d = ImageDraw.Draw(img, "RGBA")
def quadro_hitbox(r, fundo, borda):
    d.rectangle(r, fill=fundo, outline=borda, width=3)
for x, esc in ((300, 1.02), (415, 1.12)):
    quadro_hitbox([x - 42 * esc, CHAO - 213 * esc, x + 42 * esc, CHAO - 23 * esc],
                  (34, 197, 94, 70), (34, 197, 94))
    quadro_hitbox([x - 28 * esc, CHAO - 150 * esc, x + 28 * esc, CHAO],
                  (56, 189, 248, 55), (56, 189, 248))
    d.ellipse([x - 3.5, CHAO - 118 * esc - 3.5, x + 3.5, CHAO - 118 * esc + 3.5],
              fill=(250, 204, 21))
alcance_soco = 92 * (0.9 + 0.1 * 1.02)
centro_y = CHAO - 118 * 1.02
quadro_hitbox([300, centro_y - 44, 300 + alcance_soco, centro_y + 44],
              (220, 38, 38, 95), (239, 68, 68))
# HUD do treino: barras cheias, timer infinito, legenda da hitbox
for x0, esq in ((30, True), (530, False)):
    d.polygon([(x0, 22), (x0 + 400, 22), (x0 + 378, 52), (x0, 52)] if esq
              else [(x0 + 22, 22), (x0 + 400, 22), (x0 + 400, 52), (x0, 52)],
              fill=(74, 222, 128), outline=(255, 255, 255), width=3)
timer_hud(d, "∞")
retrato(img, "guigo", 1, [28, 60, 84, 116])
retrato(img, "rodolpho", 1, [876, 60, 932, 116])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "DARKNESS", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "BATUTA", 868, 86, 24, (255, 255, 255), anchor="rm")
caixa(d, [252, 120, 708, 150], (10, 5, 24, 205), (34, 197, 94), 8)
texto(d, "HITBOX: verde corpo · azul empurrão · vermelho ataque",
      480, 135, 16, (255, 255, 255), bold=False)
caixa(d, [222, 154, 738, 182], (10, 5, 24, 205), (250, 204, 21), 8)
texto(d, "DARKNESS ATIVO · startup 0,05s · ativo 0,05s · recuperação 0,09s",
      480, 168, 15, (255, 255, 255), bold=False)
for x0, esq in ((30, True), (690, False)):
    barra_energia(d, x0, 0.3, esq)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d, especial="ESPECIAL")
img.save(os.path.join(RENDERS, "06-treino-hitbox.png"))

# ---- PULO: ARCO E FASES (0.9.25) ----
img = fundo_luta("treino", meio=480)
d = ImageDraw.Draw(img, "RGBA")
for x in range(110, 821, 14):
    if x < 520:
        y = CHAO - 153 * (1 - ((520 - x) / 410) ** 2)
    else:
        y = CHAO - 153 * (1 - ((x - 520) / 300) ** 2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(250, 204, 21, 220))
fases = [
    (110, 0, "agachar", 1.13, 0.82, 4, "1 AGACHA"),
    (215, 52, "pular", 0.94, 1.08, 2, "2 IMPULSO"),
    (375, 128, "pular", 0.96, 1.04, 2, "3 SUBIDA"),
    (520, 153, "pular", 1.0, 1.0, 4.5, "4 ÁPICE"),
    (665, 112, "pular", 0.96, 1.04, 8, "5 QUEDA RÁPIDA"),
    (820, 0, "agachar", 1.12, 0.84, 3, "6 POUSO"),
]
for x, alt, pose, ex, ey, rot, rotulo in fases:
    sombra(img, x, alt, esc=1.02, contato=1.14 if alt == 0 else 1.0)
d = ImageDraw.Draw(img, "RGBA")
poeira(d, 110, 0.8, 7); poeira(d, 215, 0.9, 8); poeira(d, 820, 1.15, 12)
anel_chao(d, 820, 66)
for x, alt, pose, ex, ey, rot, rotulo in fases:
    sprite(img, pose, x, CHAO - alt, 1, 0.55, personagem="guigo", skin=1,
           escala_x=ex, escala_y=ey, rotacao=rot)
d = ImageDraw.Draw(img, "RGBA")
for x, alt, pose, ex, ey, rot, rotulo in fases:
    caixa(d, [x - 68, 478, x + 68, 508], (10, 5, 24, 215), (139, 92, 246), 8)
    texto(d, rotulo, x, 493, 14, (255, 255, 255))
titulo_render(d, "PULO ESTILO KOF — 0.9.26",
              "agacha e impulsiona · queda mais rápida que a subida · sombra encolhe · pouso com poeira")
img.save(os.path.join(RENDERS, "07-pulo-arco.png"))

# ---- CORRIDA KOF/IORI + DEFESA (0.9.25) ----
img = fundo_luta("bar", meio=480)
sombra(img, 455, 0, esc=1.02); sombra(img, 745, 0, esc=1.12, contato=1.1)
for gx, alfa in ((215, 0.12), (295, 0.20), (375, 0.30)):
    sprite(img, "andar", gx, CHAO, 1, 1.0, personagem="guigo", skin=1,
           rotacao=8, alfa=alfa, fantasma_cor=(168, 85, 247))
d = ImageDraw.Draw(img, "RGBA")
linhas_velocidade(d, 400, CHAO - 157, 1, (168, 85, 247), 6)
poeira(d, 420, 1.0, 10)
sprite(img, "andar", 455, CHAO, 1, 1.0, personagem="guigo", skin=1, rotacao=8)
d = ImageDraw.Draw(img, "RGBA")
for i in range(3):
    yy = CHAO - 155 - i * 42
    d.line([(380 + i * 12, yy), (432 + i * 12, yy - 9)],
           fill=(168, 85, 247, 120), width=4)
sprite(img, "agachar", 745, CHAO, -1, 1.0, personagem="rodolpho", skin=1,
       escala_x=1.05, escala_y=0.95, rotacao=-5)
d = ImageDraw.Draw(img, "RGBA")
d.arc([745 - 94, CHAO - 312, 745 + 94, CHAO - 24], start=105, end=255,
      fill=(56, 189, 248, 235), width=10)
impacto(d, 640, CHAO - 184, 1, (56, 189, 248), 0.65)
caixa(d, [205, 478, 565, 512], (10, 5, 24, 220), (168, 85, 247), 9)
texto(d, "CORRIDA: inclinado, poeira e rastro", 385, 495, 16, (255, 255, 255))
caixa(d, [600, 478, 900, 512], (10, 5, 24, 220), (56, 189, 248), 9)
texto(d, "DEFESA: escudo pulsa, corpo cede", 750, 495, 16, (255, 255, 255))
titulo_render(d, "CORRIDA ESTILO KOF — 0.9.26",
              "pernas alternando rápido, braços balançando, poeira nos pés e fantasma do rastro")
img.save(os.path.join(RENDERS, "08-corrida-kof.png"))

# ---- REACOES: SOCO/CHUTE/PODER (0.9.25) ----
img = fundo_luta("treino", meio=480)
cenas = [
    (175, "soco", -9, 145, "SOCO", "cabeça e tronco estalam"),
    (480, "chute", -16, 95, "CHUTE", "corpo dobra pra trás"),
    (785, "especial", -12, 125, "PODER", "aura empurra + flash"),
]
for cx, pose_atk, rot_alvo, alt_imp, rotulo, detalhe in cenas:
    sombra(img, cx - 78, 0, esc=0.55); sombra(img, cx + 72, 0, esc=0.61)
for cx, pose_atk, rot_alvo, alt_imp, rotulo, detalhe in cenas:
    sprite(img, pose_atk, cx - 78, CHAO, 1, 0.55, personagem="guigo", skin=1,
           rotacao=5)
    sprite(img, "hit", cx + 42, CHAO, -1, 0.55, personagem="rodolpho", skin=1,
           rotacao=rot_alvo, alfa=0.4,
           fantasma_cor=(168, 85, 247) if pose_atk == "especial" else (250, 204, 21))
    sprite(img, "hit", cx + 72, CHAO, -1, 0.55, personagem="rodolpho", skin=1,
           rotacao=rot_alvo)
    d = ImageDraw.Draw(img, "RGBA")
    if pose_atk == "chute":
        d.arc([cx - 88, CHAO - 190, cx + 88, CHAO - 14], start=300, end=40,
              fill=(168, 85, 247, 150), width=14)
    elif pose_atk == "soco":
        d.polygon([(cx - 52, CHAO - 158), (cx + 38, CHAO - 148),
                   (cx + 38, CHAO - 136), (cx - 52, CHAO - 128)],
                  fill=(255, 255, 255, 115))
    else:
        d.ellipse([cx - 8, CHAO - 162, cx + 52, CHAO - 102],
                  fill=(168, 85, 247, 150))
        d.ellipse([cx + 8, CHAO - 146, cx + 36, CHAO - 118],
                  fill=(216, 180, 254, 220))
    impacto(d, cx + 34, CHAO - alt_imp, 1,
            (168, 85, 247) if pose_atk == "especial" else (250, 204, 21), 0.8)
    caixa(d, [cx - 128, 462, cx + 128, 512], (10, 5, 24, 220),
          (250, 204, 21), 9)
    texto(d, rotulo, cx, 479, 19, (250, 204, 21))
    texto(d, detalhe, cx, 500, 14, (255, 255, 255), bold=False)
d = ImageDraw.Draw(img, "RGBA")
titulo_render(d, "REAÇÕES AOS GOLPES — 0.9.26",
              "antecipação, arco de movimento, faísca/anel no impacto, hitstop e recuo suave")
img.save(os.path.join(RENDERS, "09-reacoes.png"))

# ---- MOVIMENTACAO DE CADA PERSONAGEM (0.9.25) ----
img = Image.new("RGB", (W, H)); d = grade(img)
personagens = [
    ("guigo", "DARKNESS", "elegante e sombrio", "andar", 7, (168, 85, 247)),
    ("rodolpho", "BATUTA", "tank death metal/punk pesado", "andar", 10, (239, 68, 68)),
    ("nuscas", "NUSCAS", "programação, no tempo dele", "idle", 0, (74, 222, 128)),
    ("piu", "PIU", "rap · preguiça e mordomia", "pular", 6, (56, 189, 248)),
    ("mushi", "MUSHI", "talento · drama · programação", "andar", 8, (34, 211, 238)),
    ("alex", "ALEX", "dramático · inventa história", "idle", 5, (249, 115, 22)),
]
for i, (pasta, nome, traco, pose, rot, cor) in enumerate(personagens):
    cx = 165 + (i % 3) * 315
    base = 292 if i < 3 else 508
    caixa(d, [cx - 148, base - 196, cx + 148, base + 22],
          (14, 7, 30, 205), cor, 12)
    d.ellipse([cx - 58, base - 8, cx + 58, base + 10], fill=(0, 0, 0, 150))
    if pasta == "mushi":
        sprite(img, pose, cx - 62, base, 1, 0.44, personagem=pasta, skin=1,
               rotacao=rot, alfa=0.38, fantasma_cor=(34, 211, 238))
    if pasta == "rodolpho":
        poeira(ImageDraw.Draw(img, "RGBA"), cx - 34, 1.3, 9)
    sprite(img, pose, cx, base - (26 if pasta == "piu" else 0), 1, 0.44,
           personagem=pasta, skin=1, rotacao=rot,
           escala_y=1.05 if pasta == "piu" else 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    texto(d, nome, cx, base - 178, 21, cor)
    texto(d, traco, cx, base + 10, 14, (255, 255, 255), bold=False)
titulo_render(d, "CADA UM SE MEXE DO SEU JEITO — 0.9.26",
              "idle, andar, correr, pular, apanhar e cair com a personalidade de cada lutador")
img.save(os.path.join(RENDERS, "10-movimentacao-personagens.png"))

# ---- CAIR E LEVANTAR (0.9.25) ----
img = fundo_luta("treino", meio=480)
sombra(img, 300, 0, esc=1.12, contato=1.15); sombra(img, 660, 0, esc=1.02, contato=1.1)
d = ImageDraw.Draw(img, "RGBA")
poeira(d, 300, 1.35, 13); anel_chao(d, 300, 78)
sprite(img, "cair", 300, CHAO, -1, 0.73, personagem="rodolpho", skin=1)
sprite(img, "levantar", 610, CHAO, 1, 0.73, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "▶", 712, CHAO - 110, 44, (250, 204, 21))
sprite(img, "idle", 800, CHAO, 1, 0.73, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
caixa(d, [130, 478, 470, 512], (10, 5, 24, 220), (239, 68, 68), 9)
texto(d, "CAIR: gira, deita, quique e poeira", 300, 495, 16, (255, 255, 255))
caixa(d, [520, 478, 900, 512], (10, 5, 24, 220), (168, 85, 247), 9)
texto(d, "LEVANTAR: agachado, depois guarda", 710, 495, 16, (255, 255, 255))
titulo_render(d, "CAIR E LEVANTAR — 0.9.26",
              "queda animada no K.O. e levantada com squash no começo do round")
img.save(os.path.join(RENDERS, "11-cair-levantar.png"))


# ---- MECANICA ESTILO KOF 2002 (0.9.25): frame data, cancel, hop ----
img = fundo_luta("treino", meio=480)
d = ImageDraw.Draw(img, "RGBA")
# Painel 1: barras de tempos do Darkness (startup/ativo/recuperacao)
caixa(d, [36, 100, 452, 286], (10, 5, 24, 225), (168, 85, 247), 12)
texto(d, "TEMPOS DO GOLPE — DARKNESS", 244, 124, 18, (250, 204, 21))
golpes = [("SOCO", .050, .050, .090), ("CHUTE", .080, .060, .150),
          ("ESPECIAL", .110, .060, .180)]
for i, (nome, st, at, rc) in enumerate(golpes):
    y = 152 + i * 48
    texto(d, nome, 56, y + 11, 15, (255, 255, 255), anchor="lm")
    x = 150
    for valor, cor, rotulo in [(st, (56, 189, 248), "startup"),
                               (at, (239, 68, 68), "ativo"),
                               (rc, (139, 92, 246), "recuperação")]:
        larg = valor * 780
        d.rectangle([x, y, x + larg, y + 22], fill=cor)
        texto(d, f"{valor:.2f}".replace(".", ","), x + larg / 2, y + 11,
              12, (255, 255, 255))
        if i == 0:
            texto(d, rotulo, x + larg / 2, y - 12, 12, cor, bold=False)
        x += larg
texto(d, "só acerta no ATIVO · errou, fica na recuperação",
      244, 279, 13, (216, 180, 254), bold=False)
# Painel 2: combo com cancelamento soco -> chute -> especial
caixa(d, [508, 100, 924, 286], (10, 5, 24, 225), (250, 204, 21), 12)
texto(d, "CANCELAMENTO AO ACERTAR", 716, 124, 18, (250, 204, 21))
for cx, pose, rotulo in [(590, "soco", "SOCO"), (716, "chute", "CHUTE"),
                         (842, "especial", "ESPECIAL")]:
    sombra(img, cx, 0, esc=0.35)
    sprite(img, pose, cx, 260, 1, 0.35, personagem="guigo", skin=1)
    d = ImageDraw.Draw(img, "RGBA")
    texto(d, rotulo, cx, 274, 14, (255, 255, 255))
for cx in (653, 779):
    texto(d, "▶", cx, 200, 30, (250, 204, 21))
# Painel 3: hop x pulo alto, corrida e dash tras invulneravel
caixa(d, [36, 300, 924, 516], (10, 5, 24, 225), (56, 189, 248), 12)
texto(d, "PULO BAIXO (HOP) × PULO ALTO · CORRIDA · DASH PRA TRÁS",
      480, 322, 18, (250, 204, 21))
for x in range(90, 441, 12):  # arco do hop (baixo e longo)
    y = 500 - 44 * (1 - ((265 - x) / 175) ** 2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(56, 189, 248, 230))
for x in range(520, 871, 12):  # arco do pulo alto
    y = 500 - 84 * (1 - ((695 - x) / 175) ** 2)
    d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(250, 204, 21, 230))
sombra(img, 265, 44, esc=0.31); sombra(img, 695, 84, esc=0.31)
sprite(img, "pular", 265, 500 - 44, 1, 0.31, personagem="guigo", skin=1)
sprite(img, "pular", 695, 500 - 84, 1, 0.31, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
poeira(d, 110, 0.8, 7); poeira(d, 850, 0.9, 8)
texto(d, "▲ rápido = hop (pouso recupera rapidinho)", 265, 506, 14,
      (165, 220, 255), bold=False)
texto(d, "segurar ▲ = pulo alto · ◀◀ dash invulnerável", 695, 506, 14,
      (250, 204, 21), bold=False)
titulo_render(d, "MECÂNICA ESTILO KOF 2002 — 0.9.26",
              "startup/ativo/recuperação por golpe · hitstun e blockstun · pushback · buffer")
img.save(os.path.join(RENDERS, "12-mecanica-kof.png"))


# ---- PVP 2 JOGADORES (0.9.28): LOCAL/BLUETOOTH/ONLINE ----
img = Image.new("RGB", (W, H)); d = grade(img)
chamas(d, 0.6)
logo(img, 74, 134)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "2 JOGADORES", 480, 168, 44, (255, 255, 255))
texto(d, "jogue contra um amigo, cada um no seu celular",
      480, 198, 18, (200, 180, 230), bold=False)
for y, titulo, descricao, destaque in [
        (214, "LOCAL SEM INTERNET",
         "Wi-Fi Direct, lado a lado, sem roteador", True),
        (284, "BLUETOOTH",
         "lado a lado pelo Bluetooth, sem internet", False),
        (354, "ONLINE",
         "pela rede Wi-Fi ou pela internet (porta 7777)", False),
        (424, "VOLTAR", "", False)]:
    caixa(d, [212, y, 748, y + 62],
          (109, 40, 217, 255) if destaque else (20, 10, 38, 225),
          (250, 204, 21) if destaque else (139, 92, 246), 14)
    texto(d, titulo, 480, y + 23, 30, (255, 255, 255))
    if descricao:
        texto(d, descricao, 480, y + 47, 16, (216, 180, 254),
              bold=False)
img.save(os.path.join(RENDERS, "13-pvp.png"))

# ---- PVP: selecao com os dois prontos (sobre a selecao 02) ----
img = Image.open(os.path.join(RENDERS, "02-selecao.png")).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")
# Rotulo do modo no topo centro
d.rectangle([330, 84, 630, 106], fill=(14, 10, 38, 235))
texto(d, "2 JOGADORES · VOCÊ É O PLAYER 1", 480, 95, 15,
      (216, 180, 254), bold=False)
# Costume do amigo no topo direito
d.rectangle([800, 2, 952, 28], fill=(14, 10, 38, 235))
texto(d, "COSTUME AMIGO", 946, 15, 15, (248, 113, 113), anchor="rm")
# Instrucao + botao PRONTO verde (os dois prontos)
d.rectangle([240, 442, 720, 466], fill=(8, 4, 22, 255))
texto(d, "os dois prontos, começando...", 480, 454, 15,
      (200, 180, 230), bold=False)
caixa(d, [370, 472, 590, 518], (22, 101, 52, 255),
      (250, 204, 21), 4)
texto(d, "PRONTO ✓", 480, 495, 24, (255, 255, 255))
# Caixa PLAYER 2 vira AMIGO pronto
caixa(d, [764, 490, 950, 534], (12, 6, 28, 255), (248, 113, 113), 6)
texto(d, "PLAYER", 940, 500, 13, (255, 255, 255), anchor="rm")
texto(d, "2", 930, 520, 30, (248, 113, 113), anchor="rm")
retrato(img, "alex", 1, [842, 495, 882, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "AMIGO ✓", 838, 514, 13, (248, 113, 113), anchor="rm")
img.save(os.path.join(RENDERS, "14-pvp-selecao.png"))

# ---- 3 CONTRA 3 + CHEFAO SILHUETA ----
def aura_silhueta(d, x, base, altura, largura):
    """Aura escura pulsante atras da silhueta, igual ao app."""
    d.ellipse([x - largura / 2 - 20, base - altura - 10,
               x + largura / 2 + 20, base + 4],
              fill=(8, 3, 18, 130))
    d.ellipse([x - largura / 2 - 10, base - altura - 4,
               x + largura / 2 + 10, base + 2],
              fill=(70, 8, 20, 70))

def olhos_silhueta(d, x, base, altura, largura, s=1.0):
    """Olhos em fenda na silhueta (0.9.32), igual ao app."""
    olho_y = base - altura + altura * 0.082
    ex = x - largura * 0.08
    sep = largura * 0.05
    for ox in (ex - sep, ex + sep):
        d.ellipse([ox - 6*s, olho_y - 6*s, ox + 6*s, olho_y + 6*s],
                  fill=(255, 60, 60, 120))
    d.line([(ex - sep - 6*s, olho_y - 3.5*s),
            (ex - sep + 6*s, olho_y + 1.5*s)],
           fill=(255, 60, 60), width=max(2, int(3.2*s)))
    d.line([(ex + sep + 6*s, olho_y - 3.5*s),
            (ex + sep - 6*s, olho_y + 1.5*s)],
           fill=(255, 60, 60), width=max(2, int(3.2*s)))

def sombra_padrao(img, x, base, altura=343):
    """Forma padrao: silhueta de pessoa (0.9.32)."""
    aura_silhueta(img and ImageDraw.Draw(img, "RGBA"), x, base, altura, 104)
    return assombrado_forma(img, x, base, altura)

# Selecao do time: Darkness 1o e Piu 2o ja escolhidos (selos na
# grade), escolhendo o 3o (Nuscas); direita = silhueta do time
# da CPU ainda nao sorteado
img = Image.new("RGB", (W, H)); d = fundo_selecao(img)
d.ellipse([16, 66, 260, 524], fill=(168, 85, 247, 76))
d.ellipse([700, 66, 944, 524], fill=(239, 68, 68, 64))
d.ellipse([52, 516, 224, 538], fill=(0, 0, 0, 150))
d.ellipse([736, 516, 908, 538], fill=(0, 0, 0, 150))
sprite(img, "idle", 138, 542, 1, 1.466 / ALTURA["nuscas"],
       personagem="nuscas", skin=1)
d = ImageDraw.Draw(img, "RGBA")
aura_silhueta(d, 822, 542, 484, 199)
sprite(img, "idle", 822, 542, -1, 1.466 / ALTURA["rodolpho"],
       personagem="rodolpho", skin=1, fantasma_cor=(0, 0, 0))
d = ImageDraw.Draw(img, "RGBA")
olhos_silhueta(d, 822, 542, 484, 199, s=1.9)
caixa(d, [424, 8, 536, 38], (12, 6, 28, 245), (139, 92, 246), 6)
texto(d, "≡ VOLTAR", 480, 23, 17, (255, 255, 255))
d.ellipse([456, 56, 480, 76], outline=(165, 220, 255), width=4)
d.ellipse([480, 56, 504, 76], outline=(165, 220, 255), width=4)
texto(d, "3 CONTRA 3 · ESCOLHA O 3º LUTADOR", 480, 94, 15,
      (216, 180, 254), bold=False)
texto(d, "COSTUME", 14, 16, 15, (250, 204, 21), anchor="lm")
texto(d, "Camiseta Verde", 250, 16, 13, (216, 180, 254),
      anchor="rm", bold=False)
d.rectangle([14, 30, 250, 52], fill=(250, 204, 21))
d.rectangle([14, 30, 52, 52], fill=(109, 40, 217))
d.rectangle([212, 30, 250, 52], fill=(109, 40, 217))
texto(d, "◀", 33, 41, 18, (255, 255, 255))
texto(d, "▶", 231, 41, 18, (255, 255, 255))
texto(d, "01 / 05", 132, 41, 18, (30, 16, 8))
texto(d, "sorteada", 710, 16, 13, (216, 180, 254), anchor="lm",
      bold=False)
texto(d, "TIME DA CPU", 946, 16, 15, (248, 113, 113), anchor="rm")
d.rectangle([710, 30, 946, 52], fill=(220, 38, 38))
d.rectangle([710, 30, 748, 52], fill=(60, 16, 30))
d.rectangle([908, 30, 946, 52], fill=(60, 16, 30))
texto(d, "2P", 729, 41, 14, (255, 255, 255))
texto(d, "2P", 927, 41, 14, (255, 255, 255))
texto(d, "? / ?", 828, 41, 18, (255, 255, 255))
for faixa, cor in [([6, 408, 270, 452], (250, 204, 21)),
                   ([690, 408, 954, 452], (248, 113, 113))]:
    d.rectangle(faixa, fill=(8, 4, 24, 185))
    d.rectangle([faixa[0], faixa[1], faixa[2], faixa[1] + 3], fill=cor)
    d.rectangle([faixa[0], faixa[3] - 3, faixa[2], faixa[3]], fill=cor)
texto_contorno(d, "NUSCAS", 138, 430, 38, (255, 255, 255),
               (109, 40, 217))
texto_contorno(d, "TIME DA CPU", 822, 430, 30, (255, 255, 255),
               (185, 28, 28))
texto(d, "Samambaia · Sério · PC Lerdo", 138, 466, 14,
      (216, 180, 254), bold=False)
texto(d, "3 sorteados dos que sobrarem", 822, 466, 14,
      (216, 180, 254), bold=False)
defs = [("guigo", 1), ("rodolpho", 1), ("nuscas", 1), ("piu", 1),
        ("mushi", 1), ("alex", 1), ("assombrado", 1)]
selos = {0: "1º", 3: "2º"}  # Darkness e Piu ja no time
indice = 0
for linha, colunas in enumerate([6, 10, 10, 6]):
    largura_grade = colunas * 38 + (colunas - 1) * 2
    x0 = 480 - largura_grade / 2
    y0 = 150 + linha * 66
    for coluna in range(colunas):
        r = [x0 + coluna * 40, y0, x0 + coluna * 40 + 38, y0 + 64]
        if indice < len(defs):
            personagem, skin = defs[indice]
            celula_assombrado(img, skin, r) if personagem == "assombrado" else celula_selecao(img, personagem, skin, r)
            d = ImageDraw.Draw(img, "RGBA")
            if indice in selos:
                d.rectangle(r, fill=(0, 0, 0, 135))
                d.rectangle([r[0], r[1], r[0] + 22, r[1] + 17],
                            fill=(250, 204, 21))
                texto(d, selos[indice], r[0] + 11, r[1] + 8, 12,
                      (30, 16, 8))
            elif indice == 2:  # Nuscas, escolha atual
                d.rectangle([r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2],
                            outline=(250, 204, 21), width=4)
                d.rectangle([r[0], r[1], r[0] + 20, r[1] + 16],
                            fill=(250, 204, 21))
                texto(d, "1P", r[0] + 10, r[1] + 8, 11, (30, 16, 8))
        else:
            d.rectangle(r, fill=(10, 8, 30, 225),
                        outline=(180, 190, 255, 140), width=2)
            d.rectangle([r[0] + 4, r[1] + 4, r[2] - 4, r[3] - 4],
                        outline=(139, 92, 246, 45), width=1)
            texto(d, "?", (r[0] + r[2]) / 2, (r[1] + r[3]) / 2,
                  30, (167, 139, 250, 200))
        indice += 1
rc = [441, 216, 519, 346]
d.ellipse([rc[0] - 14, rc[1] - 14, rc[2] + 14, rc[3] + 14],
          fill=(220, 38, 38, 90))
caixa(d, rc, (5, 2, 2), (220, 38, 38), 6)
for camada, cor in enumerate([(185, 28, 28), (234, 88, 12),
                              (250, 204, 21)]):
    altura_base = (rc[3] - rc[1]) * (0.78 - camada * 0.18)
    for i in range(7):
        cx = rc[0] + 8 + i * (rc[2] - rc[0] - 16) / 6
        tremula = math.sin(i * 1.7 + camada) * 7
        altura = altura_base + tremula - abs(i - 3) * 5
        largura = 11 - camada * 2.5
        base_y = rc[3] - 2
        d.polygon([(cx - largura, base_y),
                   (cx - largura, base_y - altura * 0.55),
                   (cx + tremula * 0.4, base_y - altura),
                   (cx + largura, base_y - altura * 0.55),
                   (cx + largura, base_y)], fill=cor)
texto_contorno(d, "?", 480, 272, 72, (0, 0, 0), (220, 38, 38))
texto(d, "ALEATÓRIO", 480, 330, 12, (255, 255, 255))
caixa(d, [281, 348, 353, 412], (12, 6, 28, 245), (250, 204, 21), 4)
texto(d, "DESFAZER", 317, 362, 12, (250, 204, 21))
texto(d, "PIU", 317, 382, 14, (255, 255, 255))
texto(d, "◀ TIRAR", 317, 399, 11, (216, 180, 254), bold=False)
texto_contorno(d, "VS", 480, 430, 28, (250, 204, 21), (109, 40, 217))
texto(d, "Seu time: DARKNESS → PIU → ?", 480, 454, 15,
      (200, 180, 230), bold=False)
caixa(d, [370, 472, 590, 518], (109, 40, 217), (250, 204, 21), 4)
texto(d, "CONFIRMAR 3º ▶", 480, 495, 21, (255, 255, 255))
texto(d, "versão 0.12.0", 480, 528, 12, (150, 130, 185), bold=False)
caixa(d, [10, 490, 196, 534], (12, 6, 28, 255), (250, 204, 21), 6)
caixa(d, [764, 490, 950, 534], (12, 6, 28, 255), (248, 113, 113), 6)
texto(d, "PLAYER", 20, 500, 13, (255, 255, 255), anchor="lm")
texto(d, "1", 30, 520, 30, (250, 204, 21), anchor="lm")
retrato(img, "nuscas", 1, [78, 495, 118, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "VOCÊ", 126, 514, 15, (250, 204, 21), anchor="lm")
texto(d, "PLAYER", 940, 500, 13, (255, 255, 255), anchor="rm")
texto(d, "2", 930, 520, 30, (248, 113, 113), anchor="rm")
retrato(img, "rodolpho", 1, [842, 495, 882, 529], silhueta=True)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "CPU", 834, 514, 15, (248, 113, 113), anchor="rm")
img.save(os.path.join(RENDERS, "15-selecao-3-contra-3.png"))

# Luta 3 contra 3: HUD com os times (quem caiu apagado/riscado,
# quem esta em campo com a borda acesa)
img = fundo_luta("bar", meio=470)
d = ImageDraw.Draw(img, "RGBA")
for x in (300, 640):
    d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11],
              fill=(0, 0, 0, 150))
    d.ellipse([x - 37, CHAO - 4, x + 37, CHAO + 6],
              fill=(0, 0, 0, 170))
sprite(img, "idle", 300, CHAO, 1, 1.0, personagem="piu", skin=1)
sprite(img, "idle", 640, CHAO, -1, 1.0, personagem="mushi", skin=1)
d = ImageDraw.Draw(img, "RGBA")
d = colar_barra_vida(img, 28, 0.58, True, atraso=0.72)
d = colar_barra_vida(img, 532, 0.81, False)
timer_hud(d, "41")
texto(d, "3 CONTRA 3 · LUTA 3", 480, 88, 17, (250, 204, 21))
retrato(img, "piu", 1, [28, 60, 84, 116])
retrato(img, "mushi", 1, [876, 60, 932, 116])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "PIU", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "MUSHI", 868, 86, 24, (255, 255, 255), anchor="rm")
def chip_time(personagem, nome, x, caiu, em_campo, cor_borda):
    global d
    caixa(d, [x, 126, x + 92, 164], (12, 6, 28, 220),
          cor_borda if em_campo else (90, 70, 130), 7)
    retrato(img, personagem, 1, [x + 3, 129, x + 33, 161])
    d = ImageDraw.Draw(img, "RGBA")
    if caiu:
        d.rectangle([x, 126, x + 92, 164], fill=(0, 0, 0, 150))
    texto(d, nome, x + 36, 145, 9.5 if len(nome) > 8 else 10 if len(nome) == 8 else 12,
          (170, 160, 180) if caiu else (255, 255, 255), anchor="lm")
    if caiu:
        d.line([(x + 35, 145), (x + 89, 145)],
               fill=(239, 68, 68), width=3)
        texto(d, "✕", x + 18, 145, 24, (239, 68, 68))
chip_time("guigo", "DARKNESS", 92, True, False, (250, 204, 21))
chip_time("piu", "PIU", 188, False, True, (250, 204, 21))
chip_time("nuscas", "NUSCAS", 284, False, False, (250, 204, 21))
chip_time("alex", "ALEX", 584, True, False, (248, 113, 113))
chip_time("mushi", "MUSHI", 680, False, True, (248, 113, 113))
chip_time("rodolpho", "BATUTA", 776, False, False, (248, 113, 113))
for (x0, frac, esq) in [(30, 0.65, True), (690, 0.45, False)]:
    barra_energia(d, x0, frac, esq)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d, especial="BEAT")  # Piu em campo: botao do beat
img.save(os.path.join(RENDERS, "16-luta-3-contra-3.png"))

# Chefao ASSOMBRADO nos dois estados: forma padrao = silhueta
# de pessoa de verdade (centro, sprite escurecido); o ESPECIAL alterna a
# silhueta pro proximo lutador e usa o poder dele; no golpe,
# vira a silhueta do dono do golpe (Batuta, direita)
img = fundo_luta("terror", meio=475)
d = ImageDraw.Draw(img, "RGBA")
for x in (205, 475, 745):
    d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11],
              fill=(0, 0, 0, 150))
    d.ellipse([x - 37, CHAO - 4, x + 37, CHAO + 6],
              fill=(0, 0, 0, 170))
sprite(img, "idle", 205, CHAO, 1, 1.0, personagem="guigo", skin=1)
d = assombrado_forma(img, 475, CHAO, 343, flip=-1)
aura_silhueta(d, 745, CHAO, 339, 160)
sprite(img, "soco", 745, CHAO, -1, 1.0, personagem="rodolpho",
       skin=1, fantasma_cor=(0, 0, 0))
d = ImageDraw.Draw(img, "RGBA")
olhos_silhueta(d, 745, CHAO, 339, 160)
d = colar_barra_vida(img, 28, 0.62, True, atraso=0.80)
d = colar_barra_vida(img, 532, 0.78, False, atraso=0.90)
timer_hud(d, "38")
texto(d, "ARCADE 6/6 · CHEFÃO", 92, 114, 18, (250, 204, 21),
      anchor="lm")
retrato(img, "guigo", 1, [28, 60, 84, 116])
retrato(img, "rodolpho", 1, [876, 60, 932, 116], silhueta=True,
        chefe=True)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "DARKNESS", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "ASSOMBRADO", 868, 86, 24, (255, 255, 255), anchor="rm")
texto(d, "O Chefão · estilo BATUTA", 868, 114, 16,
      (248, 113, 113), anchor="rm", bold=False)
caixa(d, [355, 100, 595, 130], (12, 4, 28, 235), (239, 68, 68), 9)
texto(d, "PADRÃO: EM GUARDA", 475, 115, 17, (255, 255, 255))
caixa(d, [615, 100, 875, 130], (12, 4, 28, 235), (250, 204, 21), 9)
texto(d, "GOLPE: VIRA O BATUTA!", 745, 115, 17, (250, 204, 21))
for (x0, frac, esq) in [(30, 0.55, True), (690, 0.80, False)]:
    barra_energia(d, x0, frac, esq)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d)
img.save(os.path.join(RENDERS, "17-chefao-silhueta.png"))

# ---- 18 VISUAL KOF: antes/depois (0.9.32) ----
# Esquerda: como era (boneco vetorial do Assombrado desenhado aqui
# so pra comparacao, HUD antigo sem dano atrasado). Direita: como
# ficou (silhueta de pessoa, HUD KOF com dano atrasado, Alex sem
# o artefato que parecia 3o braco).
img = fundo_luta("bar", meio=480)
d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 480, H], fill=(0, 0, 0, 90))
d.line([(480, 0), (480, H)], fill=(250, 204, 21), width=3)
for x in (150, 330, 620, 800):
    sombra(img, x)
# ANTES: Alex especial (artefato ja corrigido no asset; a cunha
# azul e redesenhada aqui so pra mostrar o defeito) + boneco
sprite(img, "especial", 150, CHAO, 1, 0.92, personagem="alex", skin=1)
d = ImageDraw.Draw(img, "RGBA")
d.polygon([(185, CHAO - 205), (265, CHAO - 195), (255, CHAO - 178),
           (190, CHAO - 188)], fill=(50, 105, 200, 220))
# boneco vetorial antigo, simplificado pra comparacao
bx, bb = 350, CHAO
d.polygon([(bx-28,bb-222),(bx+16,bb-228),(bx+34,bb-200),(bx+28,bb-160),
           (bx+16,bb-130),(bx-20,bb-130),(bx-34,bb-196)],
          fill=(8, 5, 16), outline=(168, 96, 235), width=3)
d.line([(bx-6,bb-132),(bx-34,bb-78),(bx-54,bb-18)], fill=(16,9,30), width=24)
d.line([(bx+14,bb-130),(bx+44,bb-82),(bx+38,bb-18)], fill=(8,5,16), width=26)
d.line([(bx+24,bb-212),(bx+48,bb-178),(bx+58,bb-202)], fill=(8,5,16), width=21)
d.polygon([(bx-20,bb-254),(bx-38,bb-246),(bx-14,bb-218),(bx+10,bb-216),
           (bx+26,bb-242),(bx+14,bb-256)], fill=(8,5,16),
          outline=(168,96,235), width=3)
d.ellipse([bx+4,bb-248,bx+24,bb-236], fill=(255,60,60,160))
# DEPOIS: Alex limpo + Assombrado silhueta de pessoa
sprite(img, "especial", 620, CHAO, 1, 0.92, personagem="alex", skin=1)
d = assombrado_forma(img, 800, CHAO, 330, flip=-1)
d = colar_barra_vida(img, 28, 0.62, True, atraso=0.85)
d = colar_barra_vida(img, 532, 0.78, False, atraso=0.92)
timer_hud(d, "47")
losangos_round(d, 1, 0)
barra_energia(d, 30, 0.65, True)
barra_energia(d, 690, 0.35, False)
caixa(d, [40, 96, 440, 140], (12, 4, 28, 235), (239, 68, 68), 9)
texto(d, "ANTES: cunha no Alex + boneco", 240, 118, 19, (255, 255, 255))
caixa(d, [520, 96, 920, 140], (12, 4, 28, 235), (74, 222, 128), 9)
texto(d, "DEPOIS: Alex limpo + silhueta", 720, 118, 19, (255, 255, 255))
texto(d, "HUD KOF: dano branco atrasado · stocks · losangos",
      720, 162, 16, (250, 204, 21))
img.save(os.path.join(RENDERS, "18-visual-kof.png"))

# ---- 19 FOLHA DE FRAMES (0.10.0) ----
# Quadros discretos de cada animacao, nas tabelas do app
# (idle 8, andar 10, correr 8, golpe 6) + movimento
# secundario em faixas no jogo (cabelo/roupa atrasando).
img = Image.new("RGB", (W, H)); d = grade(img)
titulo_render(d, "ANIMAÇÃO QUADRO A QUADRO (0.11.0)",
              "poses desenhadas novas · guarda, andar, correr e golpe no ritmo de cada um")
def folha(rotulo, y, quadros, personagem="guigo", skin=1, escala=0.27):
    texto(d, rotulo, 24, y - 46, 16, (250, 204, 21), anchor="lm")
    n = len(quadros)
    for i, (pose, dx, dy, esc_x, esc_y, rot) in enumerate(quadros):
        x = 150 + i * (770 / max(1, n - 1))
        d.ellipse([x - 36, y - 5, x + 36, y + 5], fill=(0, 0, 0, 150))
        sprite(img, pose, x + dx * escala, y + dy * escala, 1, escala,
               personagem=personagem, skin=skin,
               escala_x=esc_x, escala_y=esc_y, rotacao=rot)
        dd = ImageDraw.Draw(img, "RGBA")
        texto(dd, str(i + 1), x, y + 14, 12, (216, 180, 254))
    return ImageDraw.Draw(img, "RGBA")
d = folha("IDLE 8", 198, [("idle",0,0,1,1,0), ("idle",0,-2,1,1.01,0),
    ("andar",0,-3,1,1,1), ("andar",0,-2,1,1,1.5),
    ("idle",0,-2,1,1.01,0), ("idle",0,0,1,.99,0),
    ("andar",0,-1,1,1,-1), ("idle",0,-1,1,1,-0.5)])
d = folha("ANDAR 10", 302, [("andar",0,0,1,1,2), ("andar",0,-3,1,1,2.5),
    ("andar",0,-5,1,1,3), ("idle",0,-6,1,1,2), ("idle",0,-3,1,1,1),
    ("andar",0,0,1,1,2), ("andar",0,-3,1,1,2.5),
    ("andar",0,-5,1,1,3), ("idle",0,-6,1,1,2), ("idle",0,-3,1,1,1)],
    personagem="rodolpho")
d = folha("CORRER 6", 406, [("correr",0,0,1,1,3),
    ("correr",0,-6,1,1,4), ("andar",0,-8,1,1,3),
    ("correr",0,-4,1,1,4), ("correr",0,0,1,1,3),
    ("andar",0,-6,1,1,2)], personagem="alex")
d = folha("GOLPE 6", 505, [("idle",-4,1,1.01,.98,-2),
    ("idle",-8,2,1.02,.96,-4), ("soco",11,0,1.04,.99,4),
    ("soco",8,0,1.02,1,3), ("soco",3,0,1,1,1), ("idle",1,0,1,1,0)],
    escala=0.24)
img.save(os.path.join(RENDERS, "19-frames.png"))

# ---- 20 COMPARATIVO DE TAMANHO (0.10.0) ----
# Mesmo Darkness, mesmo cenario/HUD/controles: esquerda no
# tamanho antigo (252px = 47% da tela), direita no novo
# (330px = 61%). Render honesto, nao captura do aparelho.
img = fundo_luta("bar", meio=480)
d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, 480, H], fill=(0, 0, 0, 70))
for x, esc in ((240, 0.764), (720, 1.0)):
    larg = 98 * esc * ALTURA["guigo"]
    d.ellipse([x - larg, CHAO - 9, x + larg, CHAO + 11],
              fill=(0, 0, 0, 150))
    d.ellipse([x - larg * 0.38, CHAO - 4, x + larg * 0.38, CHAO + 6],
              fill=(0, 0, 0, 170))
sprite(img, "idle", 240, CHAO, 1, 0.764, personagem="guigo", skin=1)
sprite(img, "idle", 720, CHAO, 1, 1.0, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
d.line([(480, 0), (480, H)], fill=(250, 204, 21), width=3)
# Guias de altura no topo da cabeca de cada um
for x, alt in ((240, 252 * ALTURA["guigo"]), (720, 330 * ALTURA["guigo"])):
    y = CHAO - alt
    for gx in range(x - 110, x + 111, 16):
        d.line([(gx, y), (gx + 9, y)], fill=(250, 204, 21, 220), width=2)
d = colar_barra_vida(img, 28, 0.87, True, atraso=0.95)
d = colar_barra_vida(img, 532, 0.87, False, atraso=0.95)
timer_hud(d, "47")
retrato(img, "guigo", 1, [28, 60, 84, 116])
retrato(img, "guigo", 1, [876, 60, 932, 116])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "DARKNESS", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "DARKNESS", 868, 86, 24, (255, 255, 255), anchor="rm")
losangos_round(d, 1, 0)
barra_energia(d, 30, 0.55, True)
barra_energia(d, 690, 0.55, False)
caixa(d, [70, 150, 410, 196], (12, 4, 28, 235), (239, 68, 68), 9)
texto(d, "ANTES: 252px · 47% da tela", 240, 173, 20, (255, 255, 255))
caixa(d, [752, 148, 944, 194], (12, 4, 28, 235), (74, 222, 128), 9)
texto(d, "AGORA 330px · 61%", 848, 171, 19, (255, 255, 255))
controles(d)
img.save(os.path.join(RENDERS, "20-comparativo-tamanho.png"))

# ---- 21 EDICAO PROFISSIONAL (0.10.0) ----
# Luta perto com camera dinamica (zoom ~1,12x), ambiente vivo
# em camadas, contra-ataque e HUD/controles fora da camera.
img = fundo_luta("terror", meio=480)
d = ambiente(img, "terror")
for x, cor_aura in ((398, (168, 85, 247)), (602, (250, 204, 21))):
    d.ellipse([x - 165, CHAO - 14, x + 165, CHAO + 20],
              fill=cor_aura + (32,))
    d.ellipse([x - 110, CHAO - 9, x + 110, CHAO + 11],
              fill=(0, 0, 0, 150))
    d.ellipse([x - 42, CHAO - 4, x + 42, CHAO + 6],
              fill=(0, 0, 0, 170))
# Darkness (magrinho, cabelao roxo) no soco; Batuta levando
sprite(img, "soco", 398, CHAO, 1, 1.12, personagem="guigo", skin=1)
sprite(img, "hit", 602, CHAO, -1, 1.12, personagem="rodolpho", skin=1)
d = ambiente(img, "terror", frente=True)
impacto(d, 522, CHAO - 228, 1, cor=(248, 113, 113), forca=0.9)
texto_contorno(d, "CONTRA-ATAQUE!", 480, 172, 38,
               (248, 113, 113), (80, 0, 0))
texto_contorno(d, "3 HITS!", 150, 158, 42, (250, 204, 21),
               (120, 40, 0))
d = colar_barra_vida(img, 28, 0.78, True, atraso=0.88)
d = colar_barra_vida(img, 532, 0.64, False, atraso=0.80)
timer_hud(d, "38")
retrato(img, "guigo", 1, [28, 60, 84, 116])
retrato(img, "rodolpho", 1, [876, 60, 932, 116])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "DARKNESS", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "BATUTA", 868, 86, 24, (255, 255, 255), anchor="rm")
losangos_round(d, 1, 1)
barra_energia(d, 30, 0.62, True)
barra_energia(d, 690, 0.45, False)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d)
img.save(os.path.join(RENDERS, "21-profissional.png"))

# ---- 22 FOLHAS NOVAS v0.11: todas as poses desenhadas ----
img = Image.new("RGB", (W, H)); d = grade(img)
titulo_render(d, "POSES NOVAS DESENHADAS (0.11.0)",
              "idle · andar · correr · pular · soco · chute · especial · apanhar · bloquear · agachar · cair · levantar · taunt · vitória")
personagens22 = [("guigo","DARKNESS"),("rodolpho","BATUTA"),("nuscas","NUSCAS"),
                 ("piu","PIU"),("mushi","MUSHI"),("alex","ALEX")]
poses22 = ["idle","correr","soco","chute","especial","bloquear","cair","taunt"]
for i,(pasta,nome) in enumerate(personagens22):
    base = 255 + (i//3)*240; cx0 = 165 + (i%3)*315
    texto(d, nome, cx0, base-150, 20, (250,204,21))
    for j,pose in enumerate(poses22):
        x = cx0 - 133 + j*38
        sprite(img, pose, x, base, 1, 0.32, personagem=pasta, skin=1)
    d = ImageDraw.Draw(img, "RGBA")
img.save(os.path.join(RENDERS, "22-poses-novas.png"))

# Icones do launcher: tools/gerar_logo.py (logo oficial)
print("renders ok")


# ---- 0.12.0: SPLASH / INTRO / ATTRACT / PONTUACOES / ENDING ----
# Mesmo layout/cores do Canvas novo; rotulo honesto: render.

# SPLASH da DarknessMetal7 (fade, silencio no app)
img = Image.new("RGB", (W, H), (3, 2, 8)); d = ImageDraw.Draw(img, "RGBA")
chamas(d, 0.35)
texto(d, "DARKNESSMETAL7", 480, 230, 62, (216, 180, 254))
d.rectangle([220, 270, 740, 274], fill=(139, 92, 246))
texto(d, "A P R E S E N T A", 480, 306, 30, (250, 204, 21))
texto(d, "um jogo de amigos, pra amigos", 480, 346, 20,
      (230, 220, 250), bold=False)
texto(d, "toque para pular", 480, 504, 15, (180, 160, 210), bold=False)
img.save(os.path.join(RENDERS, "23-splash.png"))

# INTRO/abertura: os 6 amigos em cena, Assombrado espreitando,
# logo com chamas (quadro final da animacao)
img = Image.new("RGB", (W, H)); d = grade(img); chamas(d, 0.8)
d.ellipse([408, 26, 552, 196], fill=(8, 4, 16, 105))
for ex in (452, 508):
    d.ellipse([ex - 16, 80, ex + 16, 112], fill=(255, 60, 60, 50))
    d.ellipse([ex - 7, 89, ex + 7, 103], fill=(255, 60, 60, 140))
turma = [("guigo", "DARKNESS", "Of The Moon", 105, -1, "taunt"),
         ("rodolpho", "BATUTA", "O Barbudo", 252, 1, "idle"),
         ("nuscas", "NUSCAS", "Samambaia", 398, 1, "taunt"),
         ("piu", "PIU", "Pói Pangua", 562, -1, "idle"),
         ("mushi", "MUSHI", "Sales Mushimba", 708, -1, "taunt"),
         ("alex", "ALEX", "Freire", 855, -1, "idle")]
for pers, nome, apelido, x, f, pose in turma:
    d.ellipse([x - 58, CHAO - 6, x + 58, CHAO + 10], fill=(0, 0, 0, 130))
    sprite(img, pose, x, CHAO + 4, f, 0.68, personagem=pers, skin=1)
    d = ImageDraw.Draw(img, "RGBA")
logo(img, 138, 252); d = ImageDraw.Draw(img, "RGBA")
texto(d, "toque para pular a abertura", 480, 16, 14,
      (200, 180, 230), bold=False)
texto(d, "TOQUE PARA COMEÇAR", 480, 508, 30, (250, 204, 21))
img.save(os.path.join(RENDERS, "24-intro.png"))

# ATTRACT/demonstracao: CPU x CPU sem controles, aviso piscando
img = fundo_luta("bar", meio=480); d = ambiente(img, "bar")
for x in (330, 630):
    d.ellipse([x - 98, CHAO - 9, x + 98, CHAO + 11], fill=(0, 0, 0, 150))
sprite(img, "soco", 330, CHAO, 1, 1.0, personagem="rodolpho", skin=1)
sprite(img, "bloquear", 630, CHAO, -1, 1.0, personagem="mushi", skin=1)
d = ambiente(img, "bar", frente=True); d = ImageDraw.Draw(img, "RGBA")
d = colar_barra_vida(img, 28, 0.78, True, atraso=0.85)
d = colar_barra_vida(img, 532, 0.64, False, atraso=0.72)
timer_hud(d, "38")
retrato(img, "rodolpho", 1, [28, 60, 84, 116])
retrato(img, "mushi", 1, [876, 60, 932, 116])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "BATUTA", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "MUSHI", 868, 86, 24, (255, 255, 255), anchor="rm")
texto(d, "DEMONSTRAÇÃO", 480, 120, 16, (216, 180, 254), bold=False)
losangos_round(d, 1, 0)
for (x0, frac, esq) in [(30, 0.45, True), (690, 0.60, False)]:
    barra_energia(d, x0, frac, esq)
caixa(d, [290, 476, 670, 524], (12, 4, 28, 225), (250, 204, 21), 12)
texto(d, "DEMO · TOQUE PARA JOGAR", 480, 500, 26, (250, 204, 21))
img.save(os.path.join(RENDERS, "25-attract.png"))

# PONTUACOES com entrada de iniciais do recorde novo
img = Image.new("RGB", (W, H)); d = grade(img); chamas(d, 0.6)
logo(img, 42, 74); d = ImageDraw.Draw(img, "RGBA")
texto(d, "MELHORES PONTUAÇÕES", 480, 102, 34, (250, 204, 21))
recordes_render = [("DAR", 30000, "DARKNESS"), ("BAT", 26400, "BATUTA"),
                   ("NUS", 22800, "NUSCAS"), ("PIU", 19200, "PIU"),
                   ("MUS", 15600, "MUSHI"), ("ALE", 12000, "ALEX"),
                   ("DAR", 9000, "DARKNESS"), ("BAT", 6600, "BATUTA"),
                   ("NUS", 4200, "NUSCAS"), ("PIU", 2400, "PIU")]
for i, (ini, pts, lut) in enumerate(recordes_render):
    y = 142 + i * 26
    if i == 0:
        d.rounded_rectangle([252, y - 21, 708, y + 7], radius=8,
                            fill=(139, 92, 246, 55))
    cor = (255, 236, 170) if i == 0 else (255, 255, 255)
    texto(d, f"{i + 1}º", 292, y - 8, 22, cor, anchor="rm")
    texto(d, ini, 330, y - 8, 24, cor, anchor="lm")
    texto(d, lut, 448, y - 8, 19, (216, 180, 254), anchor="lm",
          bold=False)
    texto(d, f"{pts:06d}", 692, y - 8, 24, cor, anchor="rm")
caixa(d, [196, 424, 764, 530], (14, 7, 30, 240), (250, 204, 21), 14)
texto(d, "NOVO RECORDE! 031250 PTS · SUAS INICIAIS", 480, 442, 21,
      (250, 204, 21))
for i, letra in enumerate("DAR"):
    cx = 352 + i * 72
    caixa(d, [cx - 30, 480, cx + 30, 510],
          (109, 40, 217) if i == 0 else (20, 10, 38, 230),
          (250, 204, 21) if i == 0 else (139, 92, 246), 8)
    texto(d, "▲", cx, 468, 20, (250, 204, 21))
    texto(d, letra, cx, 495, 30, (255, 255, 255))
    texto(d, "▼", cx, 520, 18, (250, 204, 21))
caixa(d, [212, 462, 300, 512], (20, 10, 38, 230), (139, 92, 246), 12)
texto(d, "PULAR", 256, 487, 20, (255, 255, 255))
caixa(d, [580, 462, 756, 512], (109, 40, 217), (250, 204, 21), 12)
texto(d, "CONFIRMAR", 668, 487, 21, (255, 255, 255))
img.save(os.path.join(RENDERS, "26-pontuacoes.png"))

# ENDING do Darkness (cada personagem tem o seu no app)
img = fundo_luta("bar", meio=480); d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 0, W, H], fill=(5, 3, 12, 150))
chamas(d, 0.5)
d.ellipse([150, CHAO - 4, 326, CHAO + 14], fill=(0, 0, 0, 140))
sprite(img, "vitoria", 238, CHAO + 6, -1, 0.96, personagem="guigo",
       skin=1)
d = ImageDraw.Draw(img, "RGBA")
caixa(d, [416, 44, 932, 438], (12, 6, 28, 215), (139, 92, 246), 16)
texto(d, "FINAL", 674, 84, 42, (250, 204, 21))
texto(d, "DARKNESS OF THE MOON", 674, 124, 27, (255, 255, 255))
texto(d, "Magia das Trevas", 674, 152, 18, (216, 180, 254),
      bold=False)
for i, linha in enumerate([
        "Darkness Of The Moon, magia das trevas,",
        "cabelão cacheado roxo ao vento da arena.",
        "Estalou os dedos, ansioso até o fim,",
        "e venceu pelo sonho de dez anos atrás:",
        "os amigos todos juntos, no mesmo jogo."]):
    texto(d, linha, 452, 200 + i * 36, 21, (255, 255, 255),
          anchor="lm", bold=False)
texto(d, "PONTOS DO ARCADE: 031250", 674, 404, 20, (250, 204, 21))
texto(d, "OBRIGADO POR JOGAR!", 480, 482, 30, (255, 255, 255))
caixa(d, [352, 502, 608, 536], (109, 40, 217), (250, 204, 21), 12)
texto(d, "CONTINUAR ▶", 480, 519, 22, (255, 255, 255))
img.save(os.path.join(RENDERS, "27-ending.png"))
