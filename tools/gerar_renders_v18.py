#!/usr/bin/env python3
"""Renders 0.18.0: menus modernos (fundo luar/praca/show metal,
paineis inclinados limpos, sem lavaredas/chamas nas pontas),
combinando com a logo opcao 1 sem alterar logo/icone.
Espelho do motor com sprites/logo reais, nao captura."""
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
    logo_em(im, 852, 58, 104)
    d = ImageDraw.Draw(im, "RGBA")
    txt_incl(im, 54, 52, titulo, 48, anchor="lm")
    d.polygon([(56, 82), (300, 82), (286, 92), (48, 92)], fill=(220, 38, 38, 255))
    d.polygon([(306, 82), (360, 82), (346, 92), (292, 92)], fill=OURO)
    txt(d, 56, 112, sub, 17, TEXTO2, "lm", negrito=False)

def voltar(im, cx=480, cy=495, wdt=210, rotulo="◀  VOLTAR"):
    d = ImageDraw.Draw(im, "RGBA")
    painel(d, cx - wdt / 2, cy - 23, cx + wdt / 2, cy + 23, False, 14)
    txt_incl(im, cx, cy, rotulo, 23)

# ---------- 49 titulo ----------
im = fundo(); d = ImageDraw.Draw(im, "RGBA")
logo_em(im, 480, 182, 330)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 366, "By DarknessMetal7", 20, LILAS, negrito=False)
for i, ax in enumerate([90, 205, 320, 640, 755, 870]):
    lutador(im, i, ax, 552, 0.48, flip=ax > 480)
d = ImageDraw.Draw(im, "RGBA")
painel(d, 330, 392, 630, 444, True, 22)
txt_incl(im, 480, 419, "TOQUE PARA COMEÇAR", 34, OURO)
d.rounded_rectangle([292, 452, 668, 478], 8, fill=(10, 8, 24, 255))
txt(d, 480, 466, "sem tocar, a demonstração começa sozinha", 15, TEXTO2, negrito=False)
txt(d, 36, 30, "versão 0.18.0", 15, TEXTO2, "lm", negrito=False)
im.convert("RGB").save(f"{REN}/49-titulo-moderno.png")

# ---------- 50 menu principal ----------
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
txt(d, 52, 528, "versão 0.18.0 · toque numa opção", 14, TEXTO2, "lm", negrito=False)
im.convert("RGB").save(f"{REN}/50-menu-moderno.png")

# ---------- 51/52 formato ----------
for arq, titulo, sub, vsjog in [
        ("51-formato-arcade-moderno.png", "ARCADE", "escolha o formato da escada até o chefão", None),
        ("52-formato-vs-moderno.png", "VS", "escolha o formato da luta", True)]:
    im = fundo(lua=None); cabecalho(im, titulo, sub); d = ImageDraw.Draw(im, "RGBA")
    for i, (n, nm, desc) in enumerate([(1, "SOLO", "você sozinho contra um"),
                                       (2, "DUPLA", "dois de cada lado, na ordem"),
                                       (3, "TEAM", "time de três, estilo KOF")]):
        x0 = 52 + i * 296; dest = (n == 2); topo = 130 - (7 if dest else 0)
        if dest:
            d.ellipse([x0 + 26, 368, x0 + 246, 402], fill=(74, 60, 30, 255))
        painel(d, x0, topo, x0 + 272, 386, dest, 22)
        txt_incl(im, x0 + 136, topo + 42, f"{n} VS {n}", 42)
        d = ImageDraw.Draw(im, "RGBA")
        txt(d, x0 + 136, topo + 78, nm, 23, OURO)
        for k in range(n):
            ax = x0 + 136 + (k - (n - 1) / 2) * 84
            lutador(im, (i * 2 + k) % 6, ax, 362, 0.38)
        d = ImageDraw.Draw(im, "RGBA")
        txt(d, x0 + 136, 374, desc, 14, TEXTO2, negrito=False)
    d = ImageDraw.Draw(im, "RGBA")
    painel(d, 202, 402, 758, 458, vsjog is not None, 18)
    if vsjog is None:
        txt(d, 480, 431, "eliminação estilo KOF: quem vence fica em campo com a vida restante +15%",
            16, TEXTO2, negrito=False)
    else:
        for cx, seta in [(244, "◀"), (716, "▶")]:
            d.polygon([(cx - 26, 408), (cx + 26, 408), (cx + 18, 452), (cx - 34, 452)],
                      fill=(109, 40, 217, 255))
            txt(d, cx - 4, 431, seta, 26)
        txt_incl(im, 480, 425, "VS JOGADOR", 31)
        d = ImageDraw.Draw(im, "RGBA")
        txt(d, 480, 449, "contra um amigo, cada um no seu aparelho", 14, TEXTO2, negrito=False)
    voltar(im, 480, 495)
    im.convert("RGB").save(f"{REN}/{arq}")

# ---------- 53 conexoes ----------
im = fundo(lua=None)
lutador(im, 0, 92, 540, 0.72)
lutador(im, 5, 868, 540, 0.72, flip=True)
cabecalho(im, "VS JOGADOR", "2 VS 2 · DUPLA — jogue contra um amigo, cada um no seu celular")
d = ImageDraw.Draw(im, "RGBA")
conex = [(6, "BLUETOOTH (LOCAL)", "lado a lado pelo Bluetooth, sem internet", False),
         (7, "WIRELESS / WI-FI DIRECT", "sem internet, lado a lado, sem roteador", True),
         (8, "WI-FI COM INTERNET", "online pelo IP do amigo (porta 7777)", False)]
for i, (ic, t, desc, dest) in enumerate(conex):
    y = 132 + i * 76
    painel(d, 196, y, 764, y + 64, dest, 20)
    icone(d, ic, 252, y + 32, OURO if dest else LILAS, 1.15)
    txt_incl(im, 292, y + 23, t, 26, anchor="lm")
    d = ImageDraw.Draw(im, "RGBA")
    txt(d, 294, y + 48, desc, 15, TEXTO2, "lm", negrito=False)
    txt(d, 724, y + 32, "›", 34, OURO if dest else LILAS)
painel(d, 196, 360, 764, 416, False, 20)
txt_incl(im, 480, 389, "◀  VOLTAR", 24)
d.rounded_rectangle([252, 438, 708, 466], 8, fill=(10, 8, 24, 255))
txt(d, 480, 453, "um cria a sala e o outro entra — os dois na mesma versão", 15, TEXTO2, negrito=False)
im.convert("RGB").save(f"{REN}/53-conexoes-moderno.png")

# ---------- 54 selecao ----------
im = fundo(escuro=4); d = ImageDraw.Draw(im, "RGBA")
for hx in (300, 480, 660):  # holofotes da arena
    d.polygon([(hx, 66), (hx - 115, 435), (hx + 115, 435)], fill=(34, 40, 84, 255))
    d.ellipse([hx - 14, 68, hx + 14, 96], fill=(190, 226, 248, 255))
d.ellipse([16, 66, 260, 524], fill=(48, 28, 92, 255))
d.ellipse([700, 66, 944, 524], fill=(72, 26, 52, 255))
lutador(im, 0, 138, 542, 1.466 / ESCALA[0])
lutador(im, 5, 822, 542, 1.466 / ESCALA[5], flip=True)
d = ImageDraw.Draw(im, "RGBA")
painel(d, 424, 8, 536, 38, False, 10); txt(d, 480, 24, "≡ VOLTAR", 16)
txt(d, 480, 102, "VS CPU 2 VS 2 · DUPLA · ESCOLHA O 1º DO SEU TIME", 15, LILAS, negrito=False)
# costume
for lado in (0, 1):
    x0 = 14 if lado == 0 else 710
    txt(d, x0 if lado == 0 else 946, 20, "COSTUME" if lado == 0 else "COSTUME CPU", 14,
        OURO if lado == 0 else (248, 113, 113, 255), "lm" if lado == 0 else "rm")
    d.rectangle([x0, 30, x0 + 236, 52], fill=OURO if lado == 0 else (220, 38, 38, 255))
    d.rectangle([x0, 30, x0 + 38, 52], fill=(109, 40, 217, 255) if lado == 0 else (60, 16, 30, 255))
    d.rectangle([x0 + 198, 30, x0 + 236, 52], fill=(109, 40, 217, 255) if lado == 0 else (60, 16, 30, 255))
    txt(d, x0 + 118, 42, "01 / 05", 17, (30, 16, 8, 255) if lado == 0 else (255, 255, 255, 255))
    txt(d, x0 + 19, 42, "◀" if lado == 0 else "2P", 14)
    txt(d, x0 + 217, 42, "▶" if lado == 0 else "2P", 14)
txt(d, 250, 20, "Trevas Profundas", 12, LILAS, "rm", negrito=False)
txt(d, 710, 20, "Bandana Azul", 12, LILAS, "lm", negrito=False)
# grade
indice = 0
for linha, colunas in enumerate([6, 10, 10, 6]):
    larg = colunas * 38 + (colunas - 1) * 2; x0 = 480 - larg / 2; y0 = 150 + linha * 66
    for col in range(colunas):
        r = [x0 + col * 40, y0, x0 + col * 40 + 38, y0 + 64]
        d.rectangle(r, fill=(18, 10, 38, 255), outline=(170, 176, 214, 255), width=2)
        if indice < 6:
            sp = Image.open(f"{SPR}/{PASTAS[indice]}/skin1/idle.png").convert("RGBA")
            sp = sp.crop((int(sp.width * .16), 0, int(sp.width * .84), int(sp.height * .38)))
            im.alpha_composite(sp.resize((36, 62)), (int(r[0] + 1), int(r[1] + 1)))
            d = ImageDraw.Draw(im, "RGBA")
            d.rectangle(r, outline=(170, 176, 214, 255), width=2)
            if indice == 0:
                d.rectangle([r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2], outline=OURO, width=4)
                d.rectangle([r[0], r[1], r[0] + 20, r[1] + 16], fill=OURO)
                txt(d, r[0] + 10, r[1] + 9, "1P", 11, (30, 16, 8, 255))
            if indice == 5:
                d.rectangle([r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2], outline=(248, 113, 113, 255), width=3)
                d.rectangle([r[2] - 20, r[1], r[2], r[1] + 16], fill=(220, 38, 38, 255))
                txt(d, r[2] - 10, r[1] + 9, "2P", 11)
        else:
            txt(d, (r[0] + r[2]) / 2, (r[1] + r[3]) / 2 + 2, "?", 28, (128, 108, 196, 255))
        indice += 1
# ? central sem chamas: cortes diagonais limpos
r = [441, 216, 519, 346]
d.ellipse([r[0] - 14, r[1] - 14, r[2] + 14, r[3] + 14], fill=(84, 24, 52, 255))
d.rectangle(r, fill=(8, 5, 20, 255), outline=(220, 38, 38, 255), width=3)
for k in range(4):
    yy = r[1] + 18 + k * 30
    d.polygon([(r[0] + 4, yy + 16), (r[2] - 4, yy - 14), (r[2] - 4, yy - 4), (r[0] + 4, yy + 26)],
              fill=(76, 42, 140, 255) if k % 2 == 0 else (128, 34, 62, 255))
txt_incl(im, 480, 272, "?", 76, OURO)
d = ImageDraw.Draw(im, "RGBA"); txt(d, 480, 334, "ALEATÓRIO", 12)
# nomes / vs / lutar / players
for lado, nome in [(0, "DARKNESS"), (1, "ALEX")]:
    l = 6 if lado == 0 else 690
    painel(d, l, 408, l + 264, 452, lado == 0, 16)
    txt_incl(im, l + 132, 431, nome, 36)
    d = ImageDraw.Draw(im, "RGBA")
txt(d, 138, 470, "Of The Moon · Magia das Trevas", 13, LILAS, negrito=False)
txt(d, 822, 470, "Freire · Dramático", 13, LILAS, negrito=False)
txt_incl(im, 480, 438, "VS", 38, OURO)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 462, "Seu time: DARKNESS → ?", 15, TEXTO2, negrito=False)
painel(d, 350, 468, 610, 520, True, 18)
txt_incl(im, 480, 495, "CONFIRMAR 1º  ▶", 23)
d = ImageDraw.Draw(im, "RGBA")
for lado in (0, 1):
    l = 10 if lado == 0 else 764
    painel(d, l, 490, l + 186, 534, lado == 0, 12)
    txt(d, l + 14, 505, "PLAYER", 12, anchor="lm")
    txt(d, l + 16, 524, str(lado + 1), 26, OURO if lado == 0 else (248, 113, 113, 255), "lm")
    sp = Image.open(f"{SPR}/{PASTAS[0 if lado == 0 else 5]}/skin1/idle.png").convert("RGBA")
    sp = sp.crop((int(sp.width * .03), 0, int(sp.width * .97), int(sp.height * .36)))
    im.alpha_composite(sp.resize((38, 32)), (int(l + 66), 496)); d = ImageDraw.Draw(im, "RGBA")
    txt(d, l + 170, 518, "VOCÊ" if lado == 0 else "CPU", 15,
        OURO if lado == 0 else (248, 113, 113, 255), "rm")
im.convert("RGB").save(f"{REN}/54-selecao-moderna.png")

# ---------- 55/56 intro ----------
def praca(cam_y=0):
    im = Image.new("RGBA", (960, 540)); d = ImageDraw.Draw(im, "RGBA")
    for i in range(27):
        f = i / 27
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(10 + 12 * math.sin(f * math.pi)), 9, int(42 - 20 * f), 255))
    for i in range(80):
        sx = (i * 173.3) % 960; sy = (i * 97.7) % 330 - cam_y * 0.25
        if sy > -4:
            d.ellipse([sx - 1.3, sy - 1.3, sx + 1.3, sy + 1.3], fill=(160, 166, 200, 255))
    for rr, cor in [(104, (25, 16, 54)), (78, (34, 21, 70)), (60, (46, 29, 90))]:
        d.ellipse([748 - rr, 118 - rr, 748 + rr, 118 + rr], fill=cor + (255,))
    d.ellipse([696, 66, 800, 170], fill=(232, 224, 252, 255))
    d.ellipse([716, 88, 738, 110], fill=(202, 188, 238, 255))
    d.ellipse([756, 128, 778, 150], fill=(206, 194, 242, 255))
    py = 150 + cam_y
    if py < 620:
        for i in range(5):  # feixes do show roxo/dourado
            fx = 290 + i * 95; varre = math.sin(i * 1.7) * 80
            d.polygon([(fx - 12, py - 12), (fx + 12, py - 12),
                       (fx + varre + 82, 468 + cam_y), (fx + varre - 82, 468 + cam_y)],
                      fill=(52, 34, 96, 255) if i % 2 else (84, 72, 58, 255))
        painel(d, 258, py, 702, py + 62, True, 20)
        txt_incl(im, 480, py + 32, "SHOW DE METAL", 38, OURO)
        d = ImageDraw.Draw(im, "RGBA")
        d.line([220, py - 16, 740, py - 16], fill=(100, 105, 130, 255), width=3)
        for i in range(11):
            d.line([220 + i * 52, py - 16, 246 + i * 52, py + 2], fill=(90, 95, 115, 255), width=2)
        for i in range(5):
            fx = 290 + i * 95
            d.ellipse([fx - 8, py - 22, fx + 8, py - 6], fill=(255, 235, 190, 255))
        for bx in (150, 742):
            for j in range(3):
                by = py + 66 + j * 62
                d.rounded_rectangle([bx, by, bx + 68, by + 56], 5,
                                    fill=(16, 16, 26, 255), outline=(80, 80, 104, 255), width=2)
                d.ellipse([bx + 17, by + 11, bx + 51, by + 45], outline=(70, 70, 92, 255), width=4)
                d.ellipse([bx + 26, by + 20, bx + 42, by + 36], fill=(34, 34, 48, 255))
    for lado in (0, 1):
        tx = 898 if lado else 62
        d.rectangle([tx - 7, 300 + cam_y, tx + 7, 468 + cam_y], fill=(14, 24, 18, 255))
        for dx, dy, rr in [(0, 262, 58), (-40, 292, 40), (40, 292, 40)]:
            d.ellipse([tx + dx - rr, dy + cam_y - rr, tx + dx + rr, dy + cam_y + rr],
                      fill=(15, 27, 20, 255))
        px = 832 if lado else 128
        d.rectangle([px - 3, 252 + cam_y, px + 3, 468 + cam_y], fill=(42, 44, 56, 255))
        d.ellipse([px - 32, 212 + cam_y, px + 32, 276 + cam_y], fill=(96, 82, 62, 255))
        d.ellipse([px - 10, 234 + cam_y, px + 10, 254 + cam_y], fill=(255, 226, 160, 255))
    d.rectangle([0, 468 + cam_y, 960, 540 + cam_y], fill=(28, 30, 46, 255))
    d.rectangle([0, 468 + cam_y, 960, 471 + cam_y], fill=(168, 85, 247, 150))
    d.ellipse([300, 460 + cam_y, 660, 512 + cam_y], fill=(52, 56, 84, 255))
    return im

def balao(im, x, y, fala):
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle([x - 62, y - 26, x + 62, y + 8], 10,
                        fill=(245, 245, 250, 255), outline=(30, 27, 45, 255), width=2)
    d.polygon([(x - 8, y + 8), (x + 10, y + 8), (x, y + 24)], fill=(245, 245, 250, 255))
    txt(d, x, y - 8, fala, 16, (30, 27, 45, 255), contorno=0)

im = praca(0)
chao = 468
for k, (idx, ax, fala) in enumerate([(0, 118, "Alex, calma!"), (1, 232, "Eita!"),
                                     (2, 730, "Carregando..."), (3, 848, "Qua?!")]):
    sp = spr(idx, "bloquear", 196, flip=ax > 480)
    d = ImageDraw.Draw(im, "RGBA"); d.ellipse([ax - 52, chao - 5, ax + 52, chao + 9], fill=(8, 6, 20, 255))
    im.alpha_composite(sp, (int(ax - sp.width / 2), int(chao + 4 - sp.height)))
    balao(im, ax, chao - 238 - (k % 2) * 34, fala)
for idx, ax, pose, flip in [(5, 418, "soco", False), (4, 612, "hit", True)]:
    sp = spr(idx, pose, 242, flip=flip)
    d = ImageDraw.Draw(im, "RGBA"); d.ellipse([ax - 62, chao - 6, ax + 62, chao + 11], fill=(8, 6, 20, 255))
    im.alpha_composite(sp, (int(ax - sp.width / 2), int(chao + 4 - sp.height)))
d = ImageDraw.Draw(im, "RGBA")
ix, iy = 554, chao - 218
for i in range(8):
    a = i * 0.7854 + 0.4
    d.line([ix + math.cos(a) * 14, iy + math.sin(a) * 14,
            ix + math.cos(a) * 58, iy + math.sin(a) * 58], fill=(255, 236, 150, 255), width=5)
d.ellipse([ix - 15, iy - 15, ix + 15, iy + 15], fill=(255, 236, 150, 255))
txt_incl(im, ix - 62, iy - 26, "POW!", 34, OURO)
d = ImageDraw.Draw(im, "RGBA")
# plateia em silhueta na frente (show de metal)
for i in range(22):
    cx = 16 + i * 44 + (i % 3) * 6; cy = 530 + (i % 4) * 3
    d.ellipse([cx - 17, cy - 26, cx + 17, cy + 8], fill=(5, 4, 14, 255))
    d.ellipse([cx - 26, cy + 2, cx + 26, cy + 34], fill=(5, 4, 14, 255))
    if i % 5 == 2:
        d.line([cx + 14, cy + 8, cx + 30, cy - 34], fill=(5, 4, 14, 235), width=9)
txt(d, 480, 26, "toque pula a abertura", 14, (200, 180, 230, 190), negrito=False)
im.convert("RGB").save(f"{REN}/55-intro-praca-soco-moderna.png")

im = praca(400)
logo_em(im, 480, 228, 392)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 442, "By DarknessMetal7", 21, LILAS, negrito=False)
painel(d, 280, 462, 680, 514, True, 22)
txt_incl(im, 480, 489, "TOQUE PARA COMEÇAR", 33, OURO)
d = ImageDraw.Draw(im, "RGBA")
txt(d, 480, 26, "toque pula a abertura", 14, (200, 180, 230, 190), negrito=False)
im.convert("RGB").save(f"{REN}/56-intro-camera-lua-moderna.png")

# ---------- 57 opcoes ----------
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
im.convert("RGB").save(f"{REN}/57-opcoes-moderno.png")
print("renders 49-57")
