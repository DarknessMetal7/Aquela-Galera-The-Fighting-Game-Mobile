#!/usr/bin/env python3
"""Renders fieis das telas do Real Fighters Mobile 0.9.14 (mesmo layout/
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

def sprite(img, pose, x, base, f, s, personagem="guigo", skin=1):
    """Sprite igual ao app: tratamento pixel-art SNK, contorno escuro
    integrado (silhueta deslocada), altura 252*s*fator, ancorado
    embaixo no centro, espelhado se f<0."""
    bmp = tratar_pixel_art(Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", f"{pose}.png")).convert("RGBA"))
    altura = int(252 * s * FATOR.get(pose, 1.0))
    largura = int(altura * bmp.width / bmp.height)
    bmp = bmp.resize((largura, altura), Image.NEAREST)
    if f < 0:
        bmp = bmp.transpose(Image.FLIP_LEFT_RIGHT)
    # Contorno: silhueta escura nos 8 lados
    silhueta = Image.new("RGBA", bmp.size, (8, 4, 18, 0))
    silhueta.putalpha(bmp.getchannel("A").point(lambda a: int(a * 0.62)))
    ox, oy = int(x - largura / 2), int(base - altura)
    for dx, dy in [(-2,0),(2,0),(0,-2),(0,2),(-2,-2),(2,-2),(-2,2),(2,2)]:
        img.paste(silhueta, (ox + dx, oy + dy), silhueta)
    img.paste(bmp, (ox, oy), bmp)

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
texto(d, "versão 0.9.14", 480, 516, 17, (150, 130, 185), bold=False)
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
texto(d, "versão 0.9.14 - toque numa opção", 480, 516, 17, (180, 160, 210), bold=False)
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
sprite(img, "idle", 138, 542, -1, 1.92, personagem="guigo", skin=1)
sprite(img, "idle", 822, 542, -1, 1.92, personagem="rodolpho", skin=1)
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
# Grade grande no centro: 6 + 10 + 10 + 6; so os primeiros 4
# quadrinhos tem personagem, todos os outros ficam vazios
defs = [("guigo", 1), ("rodolpho", 1), ("nuscas", 1), ("piu", 1)]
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
texto(d, "Oponentes: BATUTA → NUSCAS → PIU", 480, 454, 15,
      (200, 180, 230), bold=False)
caixa(d, [370, 472, 590, 518], (109, 40, 217), (250, 204, 21), 4)
texto(d, "LUTAR! ▶", 480, 495, 24, (255, 255, 255))
texto(d, "versão 0.9.14", 480, 528, 12, (150, 130, 185), bold=False)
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

# ---- LUTA ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")
for x in (300, 640):
    d.ellipse([x - 74, CHAO - 9, x + 74, CHAO + 11], fill=(0, 0, 0, 150))
    d.ellipse([x - 46, CHAO - 6, x + 46, CHAO + 8], fill=(0, 0, 0, 80))
    d.ellipse([x - 28, CHAO - 4, x + 28, CHAO + 6], fill=(0, 0, 0, 170))
sprite(img, "especial", 300, CHAO, 1, 1.0); d = ImageDraw.Draw(img, "RGBA")
sprite(img, "soco", 640, CHAO, -1, 1.0, personagem="rodolpho", skin=3); d = ImageDraw.Draw(img, "RGBA")
# orbe das trevas no ar
d.ellipse([452, 288, 512, 348], fill=(168, 85, 247, 90))
d.ellipse([463, 299, 501, 337], fill=(88, 28, 135))
d.ellipse([472, 306, 486, 320], fill=(216, 180, 254))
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
barra_vida(30, 0.82, True); barra_vida(530, 83 / 130, False)  # Batuta vidaMax 130
caixa(d, [442, 14, 518, 74], (10, 5, 24, 240), (250, 204, 21), 10)
texto(d, "47", 480, 44, 40, (255, 255, 255))
texto(d, "ARCADE 1/3", 92, 114, 18, (250,204,21), anchor="lm")
texto(d, "3 HITS!", 120, 140, 34, (250,204,21), anchor="lm")
texto(d, "USINA DO METAL", 480, 532, 14, (255,255,255), bold=False)
retrato(img,"guigo",1,[28,60,84,116]); retrato(img,"rodolpho",3,[876,60,932,116]); d=ImageDraw.Draw(img,"RGBA")
texto(d, "DARKNESS", 92, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "BATUTA", 868, 86, 24, (255, 255, 255), anchor="rm")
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
# controles 0.9.2: direcional arcade em cruz a esquerda, SOCO/CHUTE/
# ESPECIAL redondos em fileira a direita, TAUNT redondo no meio inferior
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
botao_redondo(900, 408, 46, "ESPECIAL", (168, 85, 247))
botao_redondo(480, 460, 40, "TAUNT", (250, 204, 21))
img.save(os.path.join(RENDERS, "03-luta.png"))

# ---- VITORIA ----
img = Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGB"); d=ImageDraw.Draw(img,"RGBA")
d.rectangle([0,0,W,H],fill=(0,0,0,150))
d.ellipse([406,CHAO-125,554,CHAO-105],fill=(0,0,0,140))
sprite(img,"vitoria",480,332,1,0.78); d=ImageDraw.Draw(img,"RGBA")
texto(d,"VITÓRIA",480,100,40,(250,204,21))
texto(d,"DARKNESS OF THE MOON",480,142,36,(255,255,255))
caixa(d,[280,336,680,398],(109,40,217),(250,204,21),16); texto(d,"PRÓXIMO OPONENTE ▶",480,367,32,(255,255,255))
caixa(d,[340,412,620,466],(20,10,38,240),(139,92,246)); texto(d,"MENU",480,439,30,(255,255,255))
img.save(os.path.join(RENDERS,"04-vitoria.png"))

# ---- COMANDOS (pausa > COMANDOS) ----
img = Image.new("RGB", (W, H)); d = grade(img)
d.rectangle([0,0,W,H],fill=(0,0,0,150))
caixa(d,[90,54,870,486],(14,7,30,245),(250,204,21),18)
texto(d,"COMANDOS",480,90,42,(250,204,21))
linhas=[
 "Direcional arcade: ◀ ▶ andar · ▲ pular · ▼ agachar · trás defende",
 "SOCO · CHUTE · ESPECIAL (30) · TAUNT no meio só provoca",
 "BAIXO + especial = golpe forte (50) · soco-soco-chute = combo +4",
 "CIMA + ESPECIAL = golpe único de cada personagem:",
 "DARKNESS — Teleporte das Trevas atrás do oponente (20)",
 "BATUTA — Agarrão forte de perto / Ombrada de longe",
 "NUSCAS — Lag de computador: oponente lento (25)",
 "PIU — Dança musical: +energia e recupera um pouco"]
for i,linha_txt in enumerate(linhas):
    cor=(216,180,254) if i>=4 else (255,255,255)
    texto(d,linha_txt,480,136+i*34,23 if i==3 else 21,cor,bold=(i==3))
caixa(d,[380,428,580,476],(109,40,217),(250,204,21),12)
texto(d,"VOLTAR",480,452,26,(255,255,255))
img.save(os.path.join(RENDERS,"05-comandos.png"))

# Icones do launcher: tools/gerar_logo.py (logo oficial)
print("renders ok")
