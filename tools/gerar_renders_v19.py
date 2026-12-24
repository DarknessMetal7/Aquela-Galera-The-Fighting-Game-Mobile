#!/usr/bin/env python3
"""Renders 0.19.0: fonte/cores do nome unificadas com a logo
Opcao 1 aprovada (AQUELA branco brush, GALERA roxo grande,
THE FIGHTING GAME branco, corte vermelho/roxo) no titulo,
menu, intro ao luar, creditos e cabecalho; icone do launcher
separado. Espelho do motor com sprites/logo reais, nao captura."""
import math, os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SPR = os.path.join(BASE, "app/src/main/assets/sprites")
REN = os.path.join(BASE, "renders")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
PASTAS = ["guigo", "rodolpho", "nuscas", "piu", "mushi", "alex"]
ESCALA = [1.02, 1.12, 1.0, 0.88, 1.06, 1.04]
OURO = (250, 204, 21, 255); ROXO = (168, 85, 247, 255)
ROXO2 = (139, 92, 246, 255); VERM = (239, 68, 68, 255)
LILAS = (216, 180, 254, 255); TEXTO2 = (200, 180, 230, 255)

def F(t, negrito=True):
    return ImageFont.truetype(FB if negrito else FR, int(t))

def spr(i, pose, h, flip=False, skin=1):
    im = Image.open(f"{SPR}/{PASTAS[i]}/skin{skin}/{pose}.png").convert("RGBA")
    w = max(1, int(im.width * h / im.height))
    im = im.resize((w, int(h)), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im

def lutador(im, i, cx, base, s, flip=False, pose="idle", skin=1):
    h = 330 * s * ESCALA[i]
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse([cx - 62 * s, base - 8, cx + 62 * s, base + 7], fill=(8, 6, 20, 255))
    sp = spr(i, pose, h, flip, skin)
    im.alpha_composite(sp, (int(cx - sp.width / 2), int(base - sp.height)))

def logo_em(im, cx, cy, h):
    lg = Image.open(os.path.join(BASE, "app/src/main/assets/logo.png")).convert("RGBA")
    w = int(lg.width * h / lg.height)
    if w > 880:
        w = 880; h = int(w * lg.height / lg.width)
    d = ImageDraw.Draw(im, "RGBA")
    im.alpha_composite(lg.resize((w, int(h)), Image.LANCZOS),
                       (int(cx - w / 2), int(cy - h / 2)))

def fundo(lua=(806, 96), escuro=0):
    im = Image.new("RGBA", (960, 540)); d = ImageDraw.Draw(im, "RGBA")
    for i in range(27):
        f = i / 27
        r = int(13 + 16 * math.sin(f * math.pi) - escuro)
        g = int(8 + 5 * math.sin(f * math.pi))
        b = int(38 - 18 * f)
        d.rectangle([0, i * 20, 960, i * 20 + 21], fill=(max(4, r), g, max(10, b), 255))
    for i in range(80):  # estrelas
        sx = (i * 173.3) % 960; sy = (i * 97.7) % 320
        a = 70 + int(90 * (0.5 + 0.5 * math.sin(i * 2.3)))
        d.ellipse([sx - 1.3, sy - 1.3, sx + 1.3, sy + 1.3], fill=(150, 155, 190, 255))
    if lua is None:
        lx = ly = -400
    else:
        lx, ly = lua  # lua roxa (opcao 1), brilho limpo sem chamas
    for rr, cor in [(104, (25, 16, 54)), (78, (34, 21, 70)), (60, (46, 29, 90))]:
        d.ellipse([lx - rr, ly - rr, lx + rr, ly + rr], fill=cor + (255,))
    d.ellipse([lx - 46, ly - 46, lx + 46, ly + 46], fill=(226, 214, 250, 255))
    d.ellipse([lx - 34, ly - 30, lx - 12, ly - 8], fill=(196, 178, 232, 255))
    d.ellipse([lx + 8, ly + 16, lx + 30, ly + 38], fill=(202, 186, 236, 255))
    d.ellipse([lx + 18, ly - 38, lx + 34, ly - 22], fill=(206, 192, 240, 255))
    # cortes diagonais limpos roxo/vermelho (sem lavaredas)
    d.polygon([(560, -30), (1010, -110), (1010, -78), (600, 2)], fill=(52, 30, 104, 255))
    d.polygon([(620, 14), (1010, -58), (1010, -40), (650, 28)], fill=(92, 24, 48, 255))
    d.polygon([(560, 540), (1010, 330), (1010, 392), (660, 540)], fill=(52, 30, 104, 255))
    d.polygon([(700, 540), (1010, 410), (1010, 438), (770, 540)], fill=(80, 22, 44, 255))
    # silhueta da praca/cidade no horizonte
    x = -10
    for i in range(15):
        w = 52 + (i * 37) % 46; h = 46 + (i * 53) % 86
        d.rectangle([x, 452 - h, x + w, 452], fill=(9, 6, 24, 235))
        for j in range(3):
            wx = x + 8 + (j * 17 + i * 7) % max(10, w - 16)
            wy = 452 - h + 10 + (j * 23 + i * 11) % max(12, h - 22)
            d.rectangle([wx, wy, wx + 4, wy + 6], fill=(110, 92, 40, 255))
        x += w + 6
    # caixas de som do show nas laterais (silhueta)
    for bx in (18, 884):
        for j in range(3):
            by = 330 + j * 42
            d.rounded_rectangle([bx, by, bx + 58, by + 38], 5,
                                fill=(12, 10, 26, 255), outline=(70, 54, 110, 255), width=2)
            d.ellipse([bx + 17, by + 7, bx + 41, by + 31], outline=(86, 70, 126, 255), width=3)
            d.ellipse([bx + 24, by + 14, bx + 34, by + 24], fill=(48, 38, 78, 255))
    # chao da praca com reflexo luar/roxo/vermelho
    d.rectangle([0, 452, 960, 540], fill=(16, 12, 32, 255))
    d.rectangle([0, 452, 960, 455], fill=(168, 85, 247, 170))
    for i in range(16):
        y = 462 + (i * 29) % 72; x0 = (i * 211) % 900; ln = 40 + (i * 47) % 130
        cor = [(168, 85, 247), (239, 68, 68), (250, 204, 21), (200, 210, 255)][i % 4]
        d.line([x0, y, x0 + ln, y], fill=tuple(int(c*0.32+10) for c in cor) + (255,), width=2)
    for i in range(24):  # poeira de luz subindo (nao e chama)
        px = (i * 137.5) % 960; py = 500 - (i * 83) % 430
        d.ellipse([px - 2, py - 2, px + 2, py + 2],
                  fill=(250, 204, 21, 55) if i % 4 == 0 else (216, 180, 254, 80))
    return im

def painel(d, l, t, r, b, dest=False, slant=18):
    pts = [(l + slant, t), (r, t), (r - slant, b), (l, b)]
    d.polygon([(x + 4, y + 5) for x, y in pts], fill=(6, 4, 16, 255))
    d.polygon(pts, fill=(52, 20, 98, 255) if dest else (16, 12, 34, 255))
    # faixa superior roxo->vermelho limpa
    d.polygon([(l + slant, t), (r, t), (r - slant * 0.35, t + (b - t) * 0.42),
               (l + slant * 0.65, t + (b - t) * 0.42)],
              fill=(96, 44, 168, 255) if dest else (42, 28, 78, 255))
    if dest:
        d.polygon([(r - 52, t), (r, t), (r - slant, b), (r - 52 - slant, b)],
                  fill=(128, 32, 66, 255))
    # acento esquerdo dourado/vermelho
    d.polygon([(l + slant, t), (l + slant + 7, t), (l + 7, b), (l, b)],
              fill=OURO if dest else (198, 44, 52, 255))
    d.line(pts + [pts[0]], fill=OURO if dest else (118, 80, 210, 255),
           width=3 if dest else 2, joint="curve")
    d.line([l + slant, t, r, t], fill=(190, 180, 220, 255), width=2)

def txt(d, x, y, s, tam, cor=(255, 255, 255, 255), anchor="mm", negrito=True, contorno=2):
    d.text((x, y), s, font=F(tam, negrito), fill=cor, anchor=anchor,
           stroke_width=contorno, stroke_fill=(5, 3, 14, 255))

def txt_incl(im, x, y, s, tam, cor=(255, 255, 255, 255), anchor="mm"):
    """Texto inclinado estilo fighting game (cisalhamento)."""
    fnt = F(tam)
    tmp = Image.new("RGBA", (760, int(tam * 2.2)), (0, 0, 0, 0))
    td = ImageDraw.Draw(tmp)
    td.text((380, tam * 1.05), s, font=fnt, fill=cor, anchor="mm",
            stroke_width=3, stroke_fill=(5, 3, 14, 255))
    sh = tmp.transform(tmp.size, Image.AFFINE, (1, 0.16, -tam * 0.17, 0, 1, 0),
                       resample=Image.BILINEAR)
    w = td.textlength(s, font=fnt)
    ox = {"mm": x - 380, "lm": x - 380 + w / 2, "rm": x - 380 - w / 2}[anchor]
    im.alpha_composite(sh, (int(ox), int(y - tam * 1.05)))

def icone(d, tipo, cx, cy, cor, s=1.0):
    w = max(2, int(3 * s))
    if tipo == 0:  # arcade
        d.rounded_rectangle([cx - 13 * s, cy - 16 * s, cx + 13 * s, cy + 16 * s], 4, outline=cor, width=w)
        d.rectangle([cx - 8 * s, cy - 11 * s, cx + 8 * s, cy + 1 * s], outline=cor, width=w)
        d.line([cx - 6 * s, cy + 10 * s, cx - 6 * s, cy + 5 * s], fill=cor, width=w)
        d.ellipse([cx - 9 * s, cy + 1 * s, cx - 3 * s, cy + 7 * s], fill=cor)
        d.ellipse([cx + 3 * s, cy + 7 * s, cx + 8 * s, cy + 12 * s], fill=cor)
    elif tipo == 1:  # espadas cruzadas
        for sg in (-1, 1):
            d.line([cx - 13 * s * sg, cy - 14 * s, cx + 10 * s * sg, cy + 9 * s], fill=cor, width=w)
            d.line([cx + 5 * s * sg, cy + 12 * s, cx + 13 * s * sg, cy + 4 * s], fill=cor, width=w)
            d.line([cx + 10 * s * sg, cy + 9 * s, cx + 14 * s * sg, cy + 15 * s], fill=cor, width=w)
    elif tipo == 2:  # alvo
        for rr in (15, 9):
            d.ellipse([cx - rr * s, cy - rr * s, cx + rr * s, cy + rr * s], outline=cor, width=w)
        d.ellipse([cx - 3 * s, cy - 3 * s, cx + 3 * s, cy + 3 * s], fill=cor)
    elif tipo == 3:  # trofeu
        d.polygon([(cx - 11 * s, cy - 14 * s), (cx + 11 * s, cy - 14 * s),
                   (cx + 8 * s, cy + 3 * s), (cx - 8 * s, cy + 3 * s)], outline=cor, width=w)
        d.arc([cx - 18 * s, cy - 13 * s, cx - 6 * s, cy + 1 * s], 90, 270, fill=cor, width=w)
        d.arc([cx + 6 * s, cy - 13 * s, cx + 18 * s, cy + 1 * s], 270, 90, fill=cor, width=w)
        d.line([cx, cy + 3 * s, cx, cy + 10 * s], fill=cor, width=w)
        d.line([cx - 9 * s, cy + 15 * s, cx + 9 * s, cy + 15 * s], fill=cor, width=w)
    elif tipo == 4:  # engrenagem
        for k in range(8):
            a = k * math.pi / 4
            d.line([cx + math.cos(a) * 10 * s, cy + math.sin(a) * 10 * s,
                    cx + math.cos(a) * 16 * s, cy + math.sin(a) * 16 * s], fill=cor, width=w + 1)
        d.ellipse([cx - 11 * s, cy - 11 * s, cx + 11 * s, cy + 11 * s], outline=cor, width=w)
        d.ellipse([cx - 4 * s, cy - 4 * s, cx + 4 * s, cy + 4 * s], fill=cor)
    elif tipo == 5:  # pessoas
        for dx, rr in [(-9, 6), (9, 6), (0, 7)]:
            d.ellipse([cx + (dx - rr) * s, cy - 14 * s, cx + (dx + rr) * s, cy + (-14 + 2 * rr) * s],
                      outline=cor, width=w)
        d.arc([cx - 17 * s, cy - 2 * s, cx + 17 * s, cy + 22 * s], 180, 360, fill=cor, width=w)
    elif tipo == 6:  # bluetooth (runa)
        d.line([cx, cy - 16 * s, cx, cy + 16 * s], fill=cor, width=w)
        d.line([(cx, cy - 16 * s), (cx + 11 * s, cy - 8 * s), (cx, cy),
                (cx + 11 * s, cy + 8 * s), (cx, cy + 16 * s)], fill=cor, width=w, joint="curve")
        d.line([cx - 9 * s, cy - 9 * s, cx + 11 * s, cy + 8 * s], fill=cor, width=w)
        d.line([cx - 9 * s, cy + 9 * s, cx + 11 * s, cy - 8 * s], fill=cor, width=w)
    elif tipo == 7:  # wifi
        for rr in (16, 11, 6):
            d.arc([cx - rr * s, cy - rr * s + 6 * s, cx + rr * s, cy + rr * s + 6 * s],
                  205, 335, fill=cor, width=w)
        d.ellipse([cx - 3 * s, cy + 9 * s, cx + 3 * s, cy + 15 * s], fill=cor)
    elif tipo == 8:  # globo
        d.ellipse([cx - 15 * s, cy - 15 * s, cx + 15 * s, cy + 15 * s], outline=cor, width=w)
        d.ellipse([cx - 7 * s, cy - 15 * s, cx + 7 * s, cy + 15 * s], outline=cor, width=w)
        d.line([cx - 15 * s, cy, cx + 15 * s, cy], fill=cor, width=w)

def cabecalho(im, titulo, sub):
    logo_em(im, 828, 58, 84)
    d = ImageDraw.Draw(im, "RGBA")
    txt_incl(im, 54, 52, titulo, 48, anchor="lm")
    d.polygon([(56, 82), (300, 82), (286, 92), (48, 92)], fill=(220, 38, 38, 255))
    d.polygon([(306, 82), (360, 82), (346, 92), (292, 92)], fill=OURO)
    txt(d, 56, 112, sub, 17, TEXTO2, "lm", negrito=False)

def voltar(im, cx=480, cy=495, wdt=210, rotulo="◀  VOLTAR"):
    d = ImageDraw.Draw(im, "RGBA")
    painel(d, cx - wdt / 2, cy - 23, cx + wdt / 2, cy + 23, False, 14)
    txt_incl(im, cx, cy, rotulo, 23)


# ---------- 58 titulo ----------
im = fundo(); d = ImageDraw.Draw(im, "RGBA")
logo_em(im, 480, 178, 300)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 366, "By DarknessMetal7", 20, LILAS, negrito=False)
for i, ax in enumerate([90, 205, 320, 640, 755, 870]):
    lutador(im, i, ax, 552, 0.48, flip=ax > 480)
d = ImageDraw.Draw(im, "RGBA")
painel(d, 330, 392, 630, 444, True, 22)
txt_incl(im, 480, 419, "TOQUE PARA COMEÇAR", 34, OURO)
d.rounded_rectangle([292, 452, 668, 478], 8, fill=(10, 8, 24, 255))
txt(d, 480, 466, "sem tocar, a demonstração começa sozinha", 15, TEXTO2, negrito=False)
txt(d, 36, 30, "versão 0.19.0", 15, TEXTO2, "lm", negrito=False)
im.convert("RGB").save(f"{REN}/58-titulo-logo-opcao1.png")

# ---------- 59 menu principal ----------
im = fundo()
lutador(im, 1, 618, 530, 0.74)
lutador(im, 5, 884, 530, 0.78, flip=True)
lutador(im, 0, 752, 540, 1.0, flip=True)
logo_em(im, 288, 104, 196)
d = ImageDraw.Draw(im, "RGBA")
itens = [("ARCADE", "1v1 · 2v2 · 3v3 + chefão"), ("VS", "CPU ou jogador"),
         ("TREINO", "aprenda os golpes"), ("PONTUAÇÕES", "recordes"),
         ("OPÇÕES", "tempo, som e cenário"), ("CRÉDITOS", "quem fez o jogo")]
for i, (nome, desc) in enumerate(itens):
    y = 214 + i * 50
    painel(d, 48, y, 528, y + 43, i == 0, 18)
    icone(d, i, 94, y + 21, OURO if i == 0 else LILAS, 0.95)
    txt_incl(im, 128, y + 22, nome, 27, anchor="lm")
    d = ImageDraw.Draw(im, "RGBA")
    txt(d, 488, y + 22, desc, 14, (255, 236, 170, 255) if i == 0 else TEXTO2, "rm", negrito=False)
txt(d, 52, 528, "versão 0.19.0 · toque numa opção", 14, TEXTO2, "lm", negrito=False)
im.convert("RGB").save(f"{REN}/59-menu-logo-opcao1.png")

# ---------- 60 intro: camera sobe pro luar ----------
im = fundo()
logo_em(im, 480, 228, 340)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 442, "By DarknessMetal7", 21, LILAS, negrito=False)
painel(d, 280, 462, 680, 514, True, 22)
txt_incl(im, 480, 489, "TOQUE PARA COMEÇAR", 33, OURO)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 26, "toque pula a abertura", 14, (200, 180, 230, 190), negrito=False)
im.convert("RGB").save(f"{REN}/60-intro-luar-logo-opcao1.png")

# ---------- 61 creditos ----------
im = fundo(lua=None); cabecalho(im, "CRÉDITOS", "quem fez o jogo")
lutador(im, 0, 104, 540, 0.72)
lutador(im, 5, 856, 540, 0.72, flip=True)
d = ImageDraw.Draw(im, "RGBA")
painel(d, 196, 140, 764, 452, False, 22)
logo_em(im, 480, 208, 150)
d = ImageDraw.Draw(im, "RGBA")
txt_incl(im, 480, 300, "Aquela Galera The Fighting Game", 27, (255, 255, 255, 255))
txt(d, 480, 338, "By DarknessMetal7", 26, LILAS)
txt(d, 480, 374, "Darkness Of The Moon · Batuta, O Barbudo (death metal/punk)", 16, LILAS, negrito=False)
txt(d, 480, 400, "Nuscas Samambaia · Piu Pói Pangua (rap · mordomia · quack!)", 16, LILAS, negrito=False)
txt(d, 480, 426, "Mushi Sales Mushimba · Alex Freire (dramático)", 16, LILAS, negrito=False)
voltar(im, 480, 495)
im.convert("RGB").save(f"{REN}/61-creditos-logo-opcao1.png")

# ---------- 62 cabecalho (opcoes) ----------
im = fundo(lua=None); cabecalho(im, "OPÇÕES", "toque num valor pra trocar")
d = ImageDraw.Draw(im, "RGBA")
linhas = [("Tempo do round", "60"), ("Dificuldade da CPU", "Normal"),
          ("Som", "Ligado"), ("Música", "Ligada"),
          ("Cenário", "Aleatório"), ("Hitbox no treino", "Desligada")]
for i, (nome, valor) in enumerate(linhas):
    y = 132 + i * 54
    painel(d, 170, y, 790, y + 46, i == 0, 16)
    txt(d, 214, y + 24, nome, 24, anchor="lm")
    txt(d, 690, y + 24, valor, 24, OURO, "rm")
    txt(d, 736, y + 24, "‹ ›", 22, LILAS)
voltar(im, 480, 495)
im.convert("RGB").save(f"{REN}/62-opcoes-logo-opcao1.png")

# ---------- 63 logo + icone do launcher separados ----------
im = Image.new("RGBA", (960, 540), (14, 8, 28, 255)); d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 40, "LOGO OPÇÃO 1 — TODAS AS TELAS", 26, (255, 255, 255, 255))
logo_em(im, 480, 215, 300)
d = ImageDraw.Draw(im, "RGBA")
ic = Image.open(os.path.join(BASE, "app/src/main/res/mipmap-xxxhdpi/ic_launcher.png")).convert("RGBA")
im.alpha_composite(ic.resize((144, 144), Image.LANCZOS), (250, 360))
icr = Image.open(os.path.join(BASE, "app/src/main/res/mipmap-xxxhdpi/ic_launcher_round.png")).convert("RGBA")
im.alpha_composite(icr.resize((144, 144), Image.LANCZOS), (566, 360))
txt(d, 322, 524, "ícone do launcher", 16, TEXTO2, negrito=False)
txt(d, 638, 524, "ícone redondo", 16, TEXTO2, negrito=False)
im.convert("RGB").save(f"{REN}/63-logo-icone-opcao1.png")
print("renders 58-63")
