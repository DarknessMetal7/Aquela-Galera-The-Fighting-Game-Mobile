#!/usr/bin/env python3
"""Renders fieis das telas do Guigo Fighters Mobile 0.3.1 (mesmo layout/
cores do Canvas do app, sprites das skins de assets/sprites) + icone
do launcher. Rotulo honesto: render, nao captura do aparelho."""
import math, os
import numpy as np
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
ESPELHO = dict(pele=(190, 170, 180), cabelo=(30, 10, 45), roupa=(10, 8, 16), calca=(20, 16, 32), aura=(220, 38, 38))
GUIGO = dict(pele=PELE, cabelo=CABELO, roupa=ROUPA, calca=CALCA, aura=(168, 85, 247))
BONECO = dict(pele=(150, 150, 158), cabelo=(90, 90, 98), roupa=(70, 70, 80), calca=(55, 55, 64), aura=(56, 189, 248))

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
    olho = (239, 68, 68) if pal is ESPELHO else (20, 16, 28)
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

def sprite(img, pose, x, base, f, s, filtro=None, personagem="guigo", skin=1):
    """Cola o sprite da skin igual ao app: altura 238*s*fator,
    ancorado embaixo no centro, espelhado se f<0."""
    bmp = Image.open(os.path.join(
        SPRITES, personagem, f"skin{skin}", f"{pose}.png")).convert("RGBA")
    if filtro == "espelho":
        a = np.asarray(bmp).astype(float)
        a[:, :, 0] = a[:, :, 0] * 1.15 - 18
        a[:, :, 1] = a[:, :, 1] * 0.5 - 24
        a[:, :, 2] = a[:, :, 2] * 0.72 - 10
        bmp = Image.fromarray(np.clip(a, 0, 255).astype("uint8"), "RGBA")
    elif filtro == "boneco":
        cinza = bmp.convert("L").point(lambda v: int(v * 0.85 + 18))
        bmp = Image.merge("RGBA", (cinza, cinza, cinza, bmp.split()[3]))
    altura = int(238 * s * FATOR.get(pose, 1.0))
    largura = int(altura * bmp.width / bmp.height)
    bmp = bmp.resize((largura, altura), Image.LANCZOS)
    if f < 0:
        bmp = bmp.transpose(Image.FLIP_LEFT_RIGHT)
    img.paste(bmp, (int(x - largura / 2), int(base - altura)), bmp)

# ---- MENU ----
img = Image.new("RGB", (W, H)); d = grade(img)
texto(d, "GUIGO", 330, 78, 96, (255, 255, 255))
texto(d, "FIGHTERS", 330, 166, 96, (168, 85, 247))
texto(d, "By DarknessMetal7", 330, 234, 22, (216, 180, 254), bold=False)
for i, nome in enumerate(["ARCADE", "VERSUS", "TREINO", "OPÇÕES"]):
    r = [150, 278 + i * 58, 510, 326 + i * 58]
    caixa(d, r, (20, 10, 38, 220), (139, 92, 246))
    texto(d, nome, 330, 302 + i * 58, 34, (255, 255, 255))
sprite(img, "idle", 730, CHAO, -1, 1.25); d = ImageDraw.Draw(img, "RGBA")
texto(d, "versão 0.3.1 - toque numa opção", 480, 520, 18, (180, 160, 210), bold=False)
img.save(os.path.join(RENDERS, "01-menu.png"))

# ---- SELECAO ----
img = Image.new("RGB", (W, H)); d = grade(img)
texto(d, "ESCOLHA SEU LUTADOR", 480, 42, 42, (255, 255, 255))
texto(d, "Modo Arcade - vença 2 rounds", 480, 78, 21, (216, 180, 254), bold=False)
defs = [("GUIGO", "Magia das Trevas", "guigo", 7, "7/7 · Touca Longa", None),
        ("RODOLPHO", "Força do Bar", "rodolpho", 1, "1/5 · Classic", None),
        ("ESPELHO", "Sombra do Guigo", "guigo", 1, None, "espelho"),
        ("BONECO", "Boneco de Treino", "guigo", 1, None, "boneco")]
for i, (nome, titulo, personagem, skin, rotulo_skin, filtro) in enumerate(defs):
    x0 = 28 + i * 232; larg = 216
    caixa(d, [x0, 108, x0 + larg, 438], (16, 8, 32, 230),
          (250, 204, 21) if i == 0 else (139, 92, 246), 16)
    sprite(img, "idle", x0 + larg / 2, 322, 1, 0.8, filtro=filtro,
           personagem=personagem, skin=skin)
    d = ImageDraw.Draw(img, "RGBA")
    if i == 0:
        texto(d, "VOCÊ", x0 + larg / 2, 124, 20, (250, 204, 21))
    if i == 1:
        texto(d, "CPU", x0 + larg / 2, 124, 20, (248, 113, 113))
    texto(d, nome, x0 + larg / 2, 344, 27, (255, 255, 255))
    texto(d, titulo, x0 + larg / 2, 366, 15, (200, 180, 230), bold=False)
    if rotulo_skin:
        texto(d, rotulo_skin, x0 + larg / 2, 388, 15, (250, 204, 21))
    if i == 0:  # setas de skin no card selecionado
        for r, seta in [([x0 + 6, 400, x0 + 52, 434], "◀"),
                        ([x0 + larg - 52, 400, x0 + larg - 6, 434], "▶")]:
            caixa(d, r, (109, 40, 217), (250, 204, 21), 10)
            texto(d, seta, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 26, (255, 255, 255))
caixa(d, [330, 452, 630, 512], (109, 40, 217), (250, 204, 21), 16)
texto(d, "LUTAR!", 480, 482, 40, (255, 255, 255))
caixa(d, [24, 452, 170, 512], (20, 10, 38, 220), (139, 92, 246))
texto(d, "VOLTAR", 97, 482, 26, (255, 255, 255))
texto(d, "Toque nas setas pra trocar a skin", 800, 482, 18, (200, 180, 230), bold=False)
img.save(os.path.join(RENDERS, "02-selecao.png"))

# ---- LUTA ----
img = Image.new("RGB", (W, H)); d = grade(img)
for x in (300, 660):
    d.ellipse([x - 52, CHAO - 8, x + 52, CHAO + 10], fill=(0, 0, 0, 110))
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
    d.polygon([(x0, 22), (x0 + 400, 22), (x0 + 378, 52), (x0, 52)] if esquerda
              else [(x0 + 22, 22), (x0 + 400, 22), (x0 + 400, 52), (x0, 52)], outline=(255, 255, 255), width=3)
barra_vida(30, 0.82, True); barra_vida(530, 0.64, False)
caixa(d, [442, 14, 518, 74], (10, 5, 24, 240), (250, 204, 21), 10)
texto(d, "47", 480, 44, 40, (255, 255, 255))
texto(d, "GUIGO", 36, 86, 24, (255, 255, 255), anchor="lm")
texto(d, "RODOLPHO", 924, 86, 24, (255, 255, 255), anchor="rm")
d.ellipse([141, 79, 159, 97], fill=(250, 204, 21))
d.ellipse([167, 79, 185, 97], outline=(255, 255, 255), width=2)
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
# controles
for (r, rot) in [([24, 356, 104, 436], "◀"), ([116, 356, 196, 436], "▶"),
                 ([70, 440, 150, 492], "▼"), ([70, 282, 150, 342], "▲"),
                 ([768, 392, 850, 474], "SOCO"), ([858, 392, 940, 474], "CHUTE"),
                 ([858, 302, 940, 384], "TREVA"), ([768, 302, 850, 384], "TAUNT")]:
    caixa(d, r, (20, 10, 38, 170), (168, 85, 247), 18)
    texto(d, rot, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2, 22 if len(rot) > 2 else 34, (255, 255, 255))
img.save(os.path.join(RENDERS, "03-luta.png"))

# ---- ICONE ----
for tam, pasta in [(48, "mipmap-mdpi"), (72, "mipmap-hdpi"), (96, "mipmap-xhdpi"),
                   (144, "mipmap-xxhdpi"), (192, "mipmap-xxxhdpi")]:
    ic = Image.new("RGB", (tam, tam), (11, 6, 20))
    d = ImageDraw.Draw(ic, "RGBA")
    d.ellipse([tam * 0.08, tam * 0.08, tam * 0.92, tam * 0.92], outline=(168, 85, 247), width=max(2, tam // 24))
    d.ellipse([tam * 0.30, tam * 0.30, tam * 0.70, tam * 0.70], outline=(56, 189, 248), width=max(2, tam // 24))
    texto(d, "GF", tam / 2, tam / 2, int(tam * 0.34), (255, 255, 255))
    destino = os.path.join(BASE, "app/src/main/res", pasta)
    os.makedirs(destino, exist_ok=True)
    ic.save(os.path.join(destino, "ic_launcher.png"))
    ic.save(os.path.join(destino, "ic_launcher_round.png"))
print("renders + icones ok")
