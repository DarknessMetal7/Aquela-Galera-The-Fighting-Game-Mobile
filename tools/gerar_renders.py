#!/usr/bin/env python3
"""Renders fieis das telas do Real Fighters Mobile 0.9.25 (mesmo layout/
cores do Canvas do app, sprites das skins de assets/sprites). Rotulo honesto: render, nao captura do aparelho."""
import math, os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.join(os.path.dirname(__file__), "..")
RENDERS = os.path.join(BASE, "renders")
os.makedirs(RENDERS, exist_ok=True)
W, H, CHAO = 960, 540, 452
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
         "taunt": .98, "agachar": .86, "pular": .8, "hit": .92}
# Proporcao de altura estilo KOF, igual ao alturaEscala do app:
# Batuta maior, Piu menor (sprite aprovado sem alteracao)
ALTURA = {"guigo": 1.02, "rodolpho": 1.12, "nuscas": 1.0, "piu": 0.88,
          "mushi": 1.06, "alex": 1.04}

def tratar_pixel_art(bmp):
    """Igual ao tratarPixelArt do app: metade da altura nearest,
    paleta reduzida em degraus, contraste e alfa duro (sem halo)."""
    largura = max(1, bmp.width * 170 // bmp.height)
    bmp = bmp.resize((largura, 170), Image.NEAREST)
    px = bmp.load()
    def canal(v):
        contraste = max(0, min(255, int((v - 128) * 1.18 + 128)))
        return max(0, min(255, ((contraste + 18) // 36) * 36))
    for yy in range(bmp.height):
        for xx in range(bmp.width):
            r, g, b, a = px[xx, yy]
            px[xx, yy] = (0, 0, 0, 0) if a < 128 else \
                (canal(r), canal(g), canal(b), 255)
    return bmp

def sprite(img, pose, x, base, f, s, personagem="guigo", skin=1,
           escala_x=1.0, escala_y=1.0, rotacao=0.0, alfa=1.0, fantasma_cor=None):
    """Sprite igual ao app (pixel-art SNK, contorno, ancorado embaixo),
    com squash/stretch, inclinacao do tronco (rotacao positiva = pra
    frente) e alfa do rastro/reacao da animacao 0.9.25."""
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", f"{pose}.png")).convert("RGBA"))
    base_alt = 252 * s * ALTURA.get(personagem, 1.0) * FATOR.get(pose, 1.0)
    altura = int(base_alt * escala_y)
    largura = int(base_alt * bmp.width / bmp.height * escala_x)
    bmp = bmp.resize((max(1, largura), max(1, altura)), Image.NEAREST)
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
    silhueta.putalpha(bmp.getchannel("A").point(lambda a: int(a * 0.62)))
    ox, oy = int(x - largura / 2), int(base - altura)
    if rotacao:
        def girar(im):
            tela = Image.new("RGBA", (largura + 120, altura + 90), (0, 0, 0, 0))
            tela.alpha_composite(im, (60, 90))
            return tela.rotate(-rotacao * f, resample=Image.NEAREST,
                               center=(60 + largura / 2, 90 + altura))
        silhueta, bmp = girar(silhueta), girar(bmp)
        ox, oy = ox - 60, oy - 90
    for dx, dy in [(-2,0),(2,0),(0,-2),(0,2),(-2,-2),(2,-2),(-2,2),(2,2)]:
        img.paste(silhueta, (ox + dx, oy + dy), silhueta)
    img.paste(bmp, (ox, oy), bmp)

# ---- efeitos da animacao 0.9.25, iguais aos do app ----
def sombra(img, x, altura_pulo=0, esc=1.0, contato=1.0):
    d = ImageDraw.Draw(img, "RGBA")
    alt = min(1.0, altura_pulo / 190)
    larg = 74 * (1 - alt * 0.48) * contato * esc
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
        r = (9 + (i * 13) % 13) * forca
        d.ellipse([px - r, py - r * .62, px + r, py + r * .62],
                  fill=(203, 190, 220, 72))

def anel_chao(d, x, raio=58):
    d.ellipse([x - raio, CHAO + 2 - raio * .2, x + raio, CHAO + 2 + raio * .2],
              outline=(203, 190, 220, 130), width=3)

def impacto(d, x, y, dir_=1, cor=(250, 204, 21), forca=1.0):
    r = 34 * forca
    d.ellipse([x - r, y - r, x + r, y + r], outline=cor + (215,), width=5)
    d.ellipse([x - r * .62, y - r * .62, x + r * .62, y + r * .62],
              outline=(255, 255, 255, 190), width=3)
    for i in range(10):
        ang = (i / 9 - .5) * 1.7
        comp = (52 + (i * 29) % 44) * forca
        d.line([(x, y), (x + dir_ * math.cos(ang) * comp,
                         y + math.sin(ang) * comp)],
               fill=cor + (235,), width=3)
    for dy in (-26, -8, 12, 28):
        d.line([(x - 8 * dir_, y + dy * forca),
                (x + 44 * dir_, y + dy * forca)],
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

def retrato(img, personagem, skin, r):
    """Retrato da grade: recorte do rosto/ombros do sprite idle,
    igual ao desenharRetrato do app."""
    d = ImageDraw.Draw(img, "RGBA")
    caixa(d, r, (24, 10, 46, 255), (139, 92, 246), 10)
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", "idle.png")).convert("RGBA"))
    recorte = bmp.crop((int(bmp.width * 0.03), 0,
                        int(bmp.width * 0.97), int(bmp.height * 0.36)))
    recorte = recorte.resize((int(r[2] - r[0] - 8), int(r[3] - r[1] - 8)),
                             Image.NEAREST)
    img.paste(recorte, (int(r[0] + 4), int(r[1] + 4)), recorte)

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
texto(d, "versão 0.9.25", 480, 516, 17, (150, 130, 185), bold=False)
img.save(os.path.join(RENDERS, "00-titulo.png"))

# ---- MENU ----
img = Image.new("RGB", (W, H)); d = grade(img)
chamas(d, 0.72)
logo(img, 94, 172)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "By DarknessMetal7", 480, 188, 19, (216, 180, 254), bold=False)
descricoes = ["escada: vença todos", "escolha o oponente",
              "aprenda os golpes", "tempo, som e cenário", "quem fez o jogo"]
for i, nome in enumerate(["ARCADE", "VERSUS", "TREINO", "OPÇÕES", "CRÉDITOS"]):
    y = 212 + i * 58
    r = [262, y, 698, y + 50]
    painel = [(r[0] + 22, r[1]), (r[2], r[1]),
              (r[2] - 22, r[3]), (r[0], r[3])]
    d.polygon(painel, fill=(20, 10, 38, 215), outline=(139, 92, 246), width=3)
    d.rectangle([r[0] + 14, r[1] + 6, r[0] + 24, r[3] - 6], fill=(109, 40, 217))
    texto(d, "▶", r[0] + 52, y + 28, 26, (250, 204, 21))
    texto(d, nome, 345, y + 28, 34, (255, 255, 255), anchor="lm")
    texto(d, descricoes[i], r[2] - 30, y + 28, 16, (200, 180, 230),
          anchor="rm", bold=False)
texto(d, "versão 0.9.25 - toque numa opção", 480, 516, 17, (180, 160, 210), bold=False)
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
                             Image.NEAREST)
    img.paste(recorte, (int(r[0] + 1), int(r[1] + 1)), recorte)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle(r, outline=(220, 228, 255, 220), width=2)

def texto_contorno(d, s, x, y, tam, cor, contorno):
    for dx, dy in [(-2,0),(2,0),(0,-2),(0,2),(-2,-2),(2,-2),(-2,2),(2,2)]:
        texto(d, s, x + dx, y + dy, tam, contorno)
    texto(d, s, x, y, tam, cor)

img = Image.new("RGB", (W, H)); d = fundo_selecao(img)
# Imagem grande dos selecionados dos lados, atras da grade
d.ellipse([16, 66, 260, 524], fill=(168, 85, 247, 76))
d.ellipse([700, 66, 944, 524], fill=(239, 68, 68, 64))
d.ellipse([52, 516, 224, 538], fill=(0, 0, 0, 150))
d.ellipse([736, 516, 908, 538], fill=(0, 0, 0, 150))
# De frente um pro outro: Darkness (idle nasce pra esquerda)
# espelhado pra olhar pra direita; Batuta espelhado pra esquerda
sprite(img, "idle", 138, 542, -1, 1.92 / ALTURA["guigo"], personagem="guigo", skin=1)
sprite(img, "idle", 822, 542, -1, 1.92 / ALTURA["rodolpho"], personagem="rodolpho", skin=1)
d = ImageDraw.Draw(img, "RGBA")
# Topo centro: menu/voltar e o infinito
caixa(d, [424, 8, 536, 38], (12, 6, 28, 245), (139, 92, 246), 6)
texto(d, "≡ VOLTAR", 480, 23, 17, (255, 255, 255))
d.ellipse([456, 56, 480, 76], outline=(165, 220, 255), width=4)
d.ellipse([480, 56, 504, 76], outline=(165, 220, 255), width=4)
texto(d, "ARCADE", 480, 94, 15, (216, 180, 254), bold=False)
# Costume no topo: jogador a esquerda, CPU a direita
texto(d, "COSTUME", 14, 16, 15, (250, 204, 21), anchor="lm")
texto(d, "Trevas Profundas", 250, 16, 13, (216, 180, 254),
      anchor="rm", bold=False)
d.rectangle([14, 30, 250, 52], fill=(250, 204, 21))
d.rectangle([14, 30, 52, 52], fill=(109, 40, 217))
d.rectangle([212, 30, 250, 52], fill=(109, 40, 217))
texto(d, "◀", 33, 41, 18, (255, 255, 255))
texto(d, "▶", 231, 41, 18, (255, 255, 255))
texto(d, "01 / 05", 132, 41, 18, (30, 16, 8))
texto(d, "Classic", 710, 16, 13, (216, 180, 254), anchor="lm", bold=False)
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
texto_contorno(d, "DARKNESS", 138, 430, 38, (255, 255, 255), (109, 40, 217))
texto_contorno(d, "BATUTA", 822, 430, 38, (255, 255, 255), (185, 28, 28))
texto(d, "Of The Moon · Magia das Trevas", 138, 466, 14,
      (216, 180, 254), bold=False)
texto(d, "O Barbudo · Tank", 822, 466, 14, (216, 180, 254), bold=False)
# Grade grande no centro: 6 + 10 + 10 + 6; so os primeiros 6
# quadrinhos tem personagem, todos os outros ficam vazios
defs = [("guigo", 1), ("rodolpho", 1), ("nuscas", 1), ("piu", 1),
        ("mushi", 1), ("alex", 1)]
indice = 0
for linha, colunas in enumerate([6, 10, 10, 6]):
    largura_grade = colunas * 38 + (colunas - 1) * 2
    x0 = 480 - largura_grade / 2
    y0 = 150 + linha * 66
    for coluna in range(colunas):
        r = [x0 + coluna * 40, y0, x0 + coluna * 40 + 38, y0 + 64]
        if indice < len(defs):
            personagem, skin = defs[indice]
            celula_selecao(img, personagem, skin, r)
            d = ImageDraw.Draw(img, "RGBA")
            if indice == 0:
                d.rectangle([r[0]-2, r[1]-2, r[2]+2, r[3]+2],
                            outline=(250, 204, 21), width=4)
                d.rectangle([r[0], r[1], r[0] + 20, r[1] + 16],
                            fill=(250, 204, 21))
                texto(d, "1P", r[0] + 10, r[1] + 8, 11, (30, 16, 8))
            elif indice == 1:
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
texto(d, "Oponentes: BATUTA → NUSCAS → PIU → MUSHI → ALEX", 480, 454, 15,
      (200, 180, 230), bold=False)
caixa(d, [370, 472, 590, 518], (109, 40, 217), (250, 204, 21), 4)
texto(d, "LUTAR! ▶", 480, 495, 24, (255, 255, 255))
texto(d, "versão 0.9.25", 480, 528, 12, (150, 130, 185), bold=False)
# Player 1 / Player 2 nos cantos de baixo
caixa(d, [10, 490, 196, 534], (12, 6, 28, 255), (250, 204, 21), 6)
caixa(d, [764, 490, 950, 534], (12, 6, 28, 255), (248, 113, 113), 6)
texto(d, "PLAYER", 20, 500, 13, (255, 255, 255), anchor="lm")
texto(d, "1", 30, 520, 30, (250, 204, 21), anchor="lm")
retrato(img, "guigo", 1, [78, 495, 118, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "VOCÊ", 126, 514, 15, (250, 204, 21), anchor="lm")
texto(d, "PLAYER", 940, 500, 13, (255, 255, 255), anchor="rm")
texto(d, "2", 930, 520, 30, (248, 113, 113), anchor="rm")
retrato(img, "rodolpho", 1, [842, 495, 882, 529])
d = ImageDraw.Draw(img, "RGBA")
texto(d, "CPU", 834, 514, 15, (248, 113, 113), anchor="rm")
img.save(os.path.join(RENDERS, "02-selecao.png"))

def controles(d, especial="ESPECIAL"):
    """Direcional em cruz + SOCO/CHUTE/ESPECIAL + TAUNT, igual ao
    desenharControles do app."""
    cruz = [(87,295),(153,295),(153,361),(219,361),(219,427),(153,427),
            (153,493),(87,493),(87,427),(21,427),(21,361),(87,361)]
    d.polygon([(x, y + 5) for x, y in cruz], fill=(0, 0, 0, 130))
    d.polygon(cruz, fill=(20, 10, 38, 175), outline=(168, 85, 247), width=3)
    d.ellipse([93, 367, 147, 421], fill=(46, 16, 101, 230),
              outline=(216, 180, 254), width=3)
    d.ellipse([103, 377, 119, 393], fill=(255, 255, 255, 180))
    texto(d, "▲", 120, 326, 34, (255, 255, 255))
    texto(d, "▼", 120, 456, 34, (255, 255, 255))
    texto(d, "◀", 58, 394, 34, (255, 255, 255))
    texto(d, "▶", 182, 394, 34, (255, 255, 255))
    def botao_redondo(cx, cy, raio, rot, cor):
        d.ellipse([cx-raio, cy-raio+5, cx+raio, cy+raio+5], fill=(0,0,0,130))
        d.ellipse([cx-raio, cy-raio, cx+raio, cy+raio],
                  fill=(20,10,38,175), outline=cor, width=4)
        br = raio * 0.34
        d.ellipse([cx-raio*0.32-br, cy-raio*0.36-br, cx-raio*0.32+br, cy-raio*0.36+br],
                  fill=(255,255,255,55))
        texto(d, rot, cx, cy, 15 if len(rot) > 5 else 18, (255, 255, 255))
    botao_redondo(690, 408, 46, "SOCO", (239, 68, 68))
    botao_redondo(795, 408, 46, "CHUTE", (56, 189, 248))
    botao_redondo(900, 408, 46, especial, (168, 85, 247))
    botao_redondo(480, 460, 40, "TAUNT", (250, 204, 21))

# ---- LUTA ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")
for x in (300, 640):
    d.ellipse([x - 74, CHAO - 9, x + 74, CHAO + 11], fill=(0, 0, 0, 150))
    d.ellipse([x - 46, CHAO - 6, x + 46, CHAO + 8], fill=(0, 0, 0, 80))
    d.ellipse([x - 28, CHAO - 4, x + 28, CHAO + 6], fill=(0, 0, 0, 170))
# Alex no Dash Punch (SOCAO, sem projetil) avancando pro Darkness;
# linhas de velocidade laranja atras dele, igual ao espirito do golpe
for dy in (-46, -18, 12, 42):
    d.line([(150, CHAO - 150 + dy), (268, CHAO - 150 + dy)],
           fill=(249, 115, 22, 170), width=5)
sprite(img, "especial", 300, CHAO, 1, 1.0, personagem="alex", skin=1); d = ImageDraw.Draw(img, "RGBA")
# Darkness idle skin1 nasce pra esquerda: sem espelhar ele olha pra
# esquerda, de frente pro Alex (correcao centralizada no app)
sprite(img, "idle", 640, CHAO, 1, 1.0, personagem="guigo", skin=1); d = ImageDraw.Draw(img, "RGBA")
texto(d, "SOCÃO!", 300, CHAO - 252 * ALTURA["alex"] - 18, 22, (249, 115, 22))
# HUD
def barra_vida(x0, frac, esquerda):
    d.polygon([(x0, 22), (x0 + 400, 22), (x0 + 378, 52), (x0, 52)] if esquerda
              else [(x0 + 22, 22), (x0 + 400, 22), (x0 + 400, 52), (x0, 52)], fill=(60, 10, 10))
    cor = (74, 222, 128) if frac > 0.5 else (250, 204, 21)
    if esquerda:
        d.rectangle([x0, 22, x0 + 400 * frac, 52], fill=cor)
    else:
        d.rectangle([x0 + 400 * (1 - frac), 22, x0 + 400, 52], fill=cor)
    d.rectangle([x0,22,x0+400,30],fill=(255,255,255,90))
    for sx in range(int(x0+40),int(x0+400),40): d.rectangle([sx,22,sx+2,52],fill=(0,0,0,80))
    d.polygon([(x0, 22), (x0 + 400, 22), (x0 + 378, 52), (x0, 52)] if esquerda
              else [(x0 + 22, 22), (x0 + 400, 22), (x0 + 400, 52), (x0, 52)], outline=(255, 255, 255), width=3)
barra_vida(30, 96 / 110, True); barra_vida(530, 0.82, False)  # Alex vidaMax 110
caixa(d, [442, 14, 518, 74], (10, 5, 24, 240), (250, 204, 21), 10)
texto(d, "47", 480, 44, 40, (255, 255, 255))
texto(d, "ARCADE 1/5", 92, 114, 18, (250,204,21), anchor="lm")
texto(d, "3 HITS!", 120, 140, 34, (250,204,21), anchor="lm")
texto(d, "USINA DO METAL", 480, 532, 14, (255,255,255), bold=False)
retrato(img,"alex",1,[28,60,84,116]); retrato(img,"guigo",1,[876,60,932,116]); d=ImageDraw.Draw(img,"RGBA")
texto(d, "ALEX", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "DARKNESS", 868, 86, 24, (255, 255, 255), anchor="rm")
d.ellipse([243, 79, 261, 97], fill=(250, 204, 21))
d.ellipse([269, 79, 287, 97], outline=(255, 255, 255), width=2)
for (x0, frac, esq) in [(30, 0.55, True), (690, 0.35, False)]:
    caixa(d, [x0, 502, x0 + 240, 526], (10, 5, 24, 220), (56, 189, 248), 6)
    if esq:
        d.rectangle([x0 + 3, 505, x0 + 3 + 234 * frac, 523], fill=(56, 189, 248))
    else:
        d.rectangle([x0 + 237 - 234 * frac, 505, x0 + 237, 523], fill=(56, 189, 248))
    texto(d, "ENERGIA", x0 + 6 if esq else x0 + 234, 514, 14, (165, 220, 255),
          anchor="lm" if esq else "rm", bold=False)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d, especial="SOCÃO")  # rotulo do Alex
img.save(os.path.join(RENDERS, "03-luta.png"))

# ---- VITORIA ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGB"); d=ImageDraw.Draw(img,"RGBA")
d.rectangle([0,0,W,H],fill=(0,0,0,150))
d.ellipse([406,CHAO-125,554,CHAO-105],fill=(0,0,0,140))
sprite(img,"idle",480,332,-1,0.78)  # app: idle forcado, Darkness skin1 espelhado p/ direita; d=ImageDraw.Draw(img,"RGBA")
texto(d,"VITÓRIA",480,100,40,(250,204,21))
texto(d,"DARKNESS OF THE MOON",480,142,36,(255,255,255))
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
 "SOCO cancela em CHUTE/ESPECIAL ao acertar · CHUTE em ESPECIAL",
 "Defesa trava um pouco (blockstun) e empurra · pouso recupera",
 "Toque durante golpe/defesa/pouso fica no buffer e sai depois",
 "TREINO: OPÇÕES > Hitbox mostra quadros e tempos do golpe",
 "SOCO · CHUTE · ESPECIAL (30) · TAUNT no meio só provoca",
 "BAIXO+especial = forte (50) · combo soco-soco-chute = +4",
 "FRENTE+ESPECIAL / TRÁS+ESPECIAL (20; frente = pro oponente):",
 "DARKNESS — frente Garra das Trevas (11) · trás Passo Sombrio invulnerável",
 "BATUTA — frente Cabeçada (14, empurrão) · trás Rugido de Guarda (6)",
 "NUSCAS — frente Teclado Voador (10 + lag) · trás Backup (+18 energia)",
 "PIU — frente Pandeiro Giratório (8) · trás Trompete de Recuo (5)",
 "MUSHI — frente Punho Voltaico (13) · trás Campo Magnético (escudo)",
 "ALEX — frente Soco Avançando (12) · trás Guarda Recuada",
 "CIMA + ESPECIAL = golpe único de cada personagem:",
 "DARKNESS Teleporte (20) · BATUTA Agarrão/Ombrada",
 "NUSCAS Lag (25) · PIU Dança musical · MUSHI Escudo Overclock (25)",
 "ALEX Cabeçada/Upper (20) · SOCÃO = Dash Punch sem magia (30)"]
for i,linha_txt in enumerate(linhas):
    cabecalho = i in (10, 17)
    cor=(250,204,21) if cabecalho else (216,180,254) if (11 <= i <= 16 or i >= 18) else (255,255,255)
    texto(d,linha_txt,480,90+i*16.9,17 if cabecalho else 15.5,cor,bold=cabecalho)
caixa(d,[380,448,580,496],(109,40,217),(250,204,21),12)
texto(d,"VOLTAR",480,467,26,(255,255,255))
img.save(os.path.join(RENDERS,"05-comandos.png"))

# ---- TREINO COM HITBOX LIGADA (0.9.25) ----
# Darkness no soco (frame ativo) contra Batuta parado; quadros
# iguais aos do app: verde corpo (+-42 x 213..23 da base, vezes
# escala), azul empurrao (+-28 x 150..0), vermelho ataque
# (alcance real do soco 92*(0.9+0.1*1.02)=92,8 a partir do centro)
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/treino.png")).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")
for x, esc in ((300, 1.02), (415, 1.12)):
    larg = 74 * esc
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
caixa(d, [442, 14, 518, 74], (10, 5, 24, 240), (250, 204, 21), 10)
texto(d, "∞", 480, 44, 40, (255, 255, 255))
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
    caixa(d, [x0, 502, x0 + 240, 526], (10, 5, 24, 220), (56, 189, 248), 6)
    d.rectangle([x0 + 3, 505, x0 + 3 + 234 * 0.3, 523] if esq
                else [x0 + 237 - 234 * 0.3, 505, x0 + 237, 523],
                fill=(56, 189, 248))
    texto(d, "ENERGIA", x0 + 6 if esq else x0 + 234, 514, 14,
          (165, 220, 255), anchor="lm" if esq else "rm", bold=False)
caixa(d, [888, 104, 944, 152], (20, 10, 38, 200), (139, 92, 246), 10)
texto(d, "II", 916, 128, 24, (255, 255, 255))
controles(d, especial="ESPECIAL")
img.save(os.path.join(RENDERS, "06-treino-hitbox.png"))

# ---- PULO: ARCO E FASES (0.9.25) ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/treino.png")).convert("RGB")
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
    sprite(img, pose, x, CHAO - alt, 1, 0.72, personagem="guigo", skin=1,
           escala_x=ex, escala_y=ey, rotacao=rot)
d = ImageDraw.Draw(img, "RGBA")
for x, alt, pose, ex, ey, rot, rotulo in fases:
    caixa(d, [x - 68, 478, x + 68, 508], (10, 5, 24, 215), (139, 92, 246), 8)
    texto(d, rotulo, x, 493, 14, (255, 255, 255))
titulo_render(d, "PULO ESTILO KOF — 0.9.25",
              "agacha e impulsiona · queda mais rápida que a subida · sombra encolhe · pouso com poeira")
img.save(os.path.join(RENDERS, "07-pulo-arco.png"))

# ---- CORRIDA KOF/IORI + DEFESA (0.9.25) ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGB")
sombra(img, 455, 0, esc=1.02); sombra(img, 745, 0, esc=1.12, contato=1.1)
for gx, alfa in ((215, 0.12), (295, 0.20), (375, 0.30)):
    sprite(img, "andar", gx, CHAO, 1, 1.0, personagem="guigo", skin=1,
           rotacao=8, alfa=alfa, fantasma_cor=(168, 85, 247))
d = ImageDraw.Draw(img, "RGBA")
linhas_velocidade(d, 400, CHAO - 120, 1, (168, 85, 247), 6)
poeira(d, 420, 1.0, 10)
sprite(img, "andar", 455, CHAO, 1, 1.0, personagem="guigo", skin=1, rotacao=8)
d = ImageDraw.Draw(img, "RGBA")
for i in range(3):
    yy = CHAO - 118 - i * 32
    d.line([(392 + i * 9, yy), (432 + i * 9, yy - 7)],
           fill=(168, 85, 247, 120), width=4)
sprite(img, "agachar", 745, CHAO, -1, 1.0, personagem="rodolpho", skin=1,
       escala_x=1.05, escala_y=0.95, rotacao=-5)
d = ImageDraw.Draw(img, "RGBA")
d.arc([745 - 72, CHAO - 238, 745 + 72, CHAO - 18], start=105, end=255,
      fill=(56, 189, 248, 235), width=8)
impacto(d, 668, CHAO - 140, 1, (56, 189, 248), 0.8)
caixa(d, [205, 478, 565, 512], (10, 5, 24, 220), (168, 85, 247), 9)
texto(d, "CORRIDA: inclinado, poeira e rastro", 385, 495, 16, (255, 255, 255))
caixa(d, [600, 478, 900, 512], (10, 5, 24, 220), (56, 189, 248), 9)
texto(d, "DEFESA: escudo pulsa, corpo cede", 750, 495, 16, (255, 255, 255))
titulo_render(d, "CORRIDA ESTILO KOF — 0.9.25",
              "pernas alternando rápido, braços balançando, poeira nos pés e fantasma do rastro")
img.save(os.path.join(RENDERS, "08-corrida-kof.png"))

# ---- REACOES: SOCO/CHUTE/PODER (0.9.25) ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/treino.png")).convert("RGB")
cenas = [
    (175, "soco", -9, 145, "SOCO", "cabeça e tronco estalam"),
    (480, "chute", -16, 95, "CHUTE", "corpo dobra pra trás"),
    (785, "especial", -12, 125, "PODER", "aura empurra + flash"),
]
for cx, pose_atk, rot_alvo, alt_imp, rotulo, detalhe in cenas:
    sombra(img, cx - 78, 0, esc=0.72); sombra(img, cx + 72, 0, esc=0.8)
for cx, pose_atk, rot_alvo, alt_imp, rotulo, detalhe in cenas:
    sprite(img, pose_atk, cx - 78, CHAO, 1, 0.72, personagem="guigo", skin=1,
           rotacao=5)
    sprite(img, "hit", cx + 42, CHAO, -1, 0.72, personagem="rodolpho", skin=1,
           rotacao=rot_alvo, alfa=0.4,
           fantasma_cor=(168, 85, 247) if pose_atk == "especial" else (250, 204, 21))
    sprite(img, "hit", cx + 72, CHAO, -1, 0.72, personagem="rodolpho", skin=1,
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
titulo_render(d, "REAÇÕES AOS GOLPES — 0.9.25",
              "antecipação, arco de movimento, faísca/anel no impacto, hitstop e recuo suave")
img.save(os.path.join(RENDERS, "09-reacoes.png"))

# ---- MOVIMENTACAO DE CADA PERSONAGEM (0.9.25) ----
img = Image.new("RGB", (W, H)); d = grade(img)
personagens = [
    ("guigo", "DARKNESS", "elegante e sombrio", "andar", 7, (168, 85, 247)),
    ("rodolpho", "BATUTA", "pesado tank, pouso com poeira", "andar", 10, (239, 68, 68)),
    ("nuscas", "NUSCAS", "lento de computador", "idle", 0, (74, 222, 128)),
    ("piu", "PIU", "cômico musical saltitante", "pular", 6, (56, 189, 248)),
    ("mushi", "MUSHI", "cibernético preciso, rastro forte", "andar", 8, (34, 211, 238)),
    ("alex", "ALEX", "impulsivo boxeador, ginga", "idle", 5, (249, 115, 22)),
]
for i, (pasta, nome, traco, pose, rot, cor) in enumerate(personagens):
    cx = 165 + (i % 3) * 315
    base = 292 if i < 3 else 508
    caixa(d, [cx - 148, base - 196, cx + 148, base + 22],
          (14, 7, 30, 205), cor, 12)
    d.ellipse([cx - 58, base - 8, cx + 58, base + 10], fill=(0, 0, 0, 150))
    if pasta == "mushi":
        sprite(img, pose, cx - 62, base, 1, 0.58, personagem=pasta, skin=1,
               rotacao=rot, alfa=0.38, fantasma_cor=(34, 211, 238))
    if pasta == "rodolpho":
        poeira(ImageDraw.Draw(img, "RGBA"), cx - 34, 1.3, 9)
    sprite(img, pose, cx, base - (26 if pasta == "piu" else 0), 1, 0.58,
           personagem=pasta, skin=1, rotacao=rot,
           escala_y=1.05 if pasta == "piu" else 1.0)
    d = ImageDraw.Draw(img, "RGBA")
    texto(d, nome, cx, base - 178, 21, cor)
    texto(d, traco, cx, base + 10, 14, (255, 255, 255), bold=False)
titulo_render(d, "CADA UM SE MEXE DO SEU JEITO — 0.9.25",
              "idle, andar, correr, pular, apanhar e cair com a personalidade de cada lutador")
img.save(os.path.join(RENDERS, "10-movimentacao-personagens.png"))

# ---- CAIR E LEVANTAR (0.9.25) ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/treino.png")).convert("RGB")
sombra(img, 300, 0, esc=1.12, contato=1.15); sombra(img, 660, 0, esc=1.02, contato=1.1)
d = ImageDraw.Draw(img, "RGBA")
poeira(d, 300, 1.35, 13); anel_chao(d, 300, 78)
sprite(img, "hit", 300, CHAO, -1, 0.95, personagem="rodolpho", skin=1, rotacao=-52)
sprite(img, "agachar", 610, CHAO, 1, 0.95, personagem="guigo", skin=1,
       escala_x=1.1, escala_y=0.86, rotacao=3)
d = ImageDraw.Draw(img, "RGBA")
texto(d, "▶", 712, CHAO - 110, 44, (250, 204, 21))
sprite(img, "idle", 800, CHAO, 1, 0.95, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
caixa(d, [130, 478, 470, 512], (10, 5, 24, 220), (239, 68, 68), 9)
texto(d, "CAIR: gira, deita, quique e poeira", 300, 495, 16, (255, 255, 255))
caixa(d, [520, 478, 900, 512], (10, 5, 24, 220), (168, 85, 247), 9)
texto(d, "LEVANTAR: agachado, depois guarda", 710, 495, 16, (255, 255, 255))
titulo_render(d, "CAIR E LEVANTAR — 0.9.25",
              "queda animada no K.O. e levantada com squash no começo do round")
img.save(os.path.join(RENDERS, "11-cair-levantar.png"))


# ---- MECANICA ESTILO KOF 2002 (0.9.25): frame data, cancel, hop ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/treino.png")).convert("RGB")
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
    sombra(img, cx, 0, esc=0.46)
    sprite(img, pose, cx, 260, 1, 0.46, personagem="guigo", skin=1)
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
sombra(img, 265, 44, esc=0.40); sombra(img, 695, 84, esc=0.40)
sprite(img, "pular", 265, 500 - 44, 1, 0.40, personagem="guigo", skin=1)
sprite(img, "pular", 695, 500 - 84, 1, 0.40, personagem="guigo", skin=1)
d = ImageDraw.Draw(img, "RGBA")
poeira(d, 110, 0.8, 7); poeira(d, 850, 0.9, 8)
texto(d, "▲ rápido = hop (pouso recupera rapidinho)", 265, 506, 14,
      (165, 220, 255), bold=False)
texto(d, "segurar ▲ = pulo alto · ◀◀ dash invulnerável", 695, 506, 14,
      (250, 204, 21), bold=False)
titulo_render(d, "MECÂNICA ESTILO KOF 2002 — 0.9.25",
              "startup/ativo/recuperação por golpe · hitstun e blockstun · pushback · buffer")
img.save(os.path.join(RENDERS, "12-mecanica-kof.png"))

# Icones do launcher: tools/gerar_logo.py (logo oficial)
print("renders ok")
