#!/usr/bin/env python3
"""Renders-espelho 168-169 (0.30.4): HUD retrato Opcao A
APLICADO no jogo (escolha do Guigo 2026-12-17) -- foto fixa
quadrada de 80px abaixo da ponta externa da barra de vida
(KOF classico), nome ao lado, moldura amarela a esquerda e
vermelha a direita, fundo roxo escuro (26,12,48), recorte
rosto/ombros limpo por lutador sem esticar, lado direito
espelhado olhando pro centro.

Geometria espelhada do desenharHud real (960x540): barra
y16-56 x28/532 larg400 incl24, timer 436-524/8-82, retrato
24,62-104,142 e 856,62-936,142, nome x114/846 base100 tam30,
linha secundaria base124, pausa no centro 456-504/104-140,
chips dos times y148-190, energia y500-528. Sprites reais,
NAO e captura do aparelho. Logo Opcao A/icone/expressoes/
escala/estilos KOF/Punho Sismico intactos, sem raposa."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

BASE = os.path.join(os.path.dirname(__file__), "..")
SPR = os.path.join(BASE, "app/src/main/assets/sprites")
CEN = os.path.join(BASE, "app/src/main/assets/cenarios/bar.png")
OUT = os.path.join(BASE, "renders")
W, H = 960, 540
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Recorte do rosto (fracoes da largura do idle) -- igual ao
# recorteRosto do MainActivity.kt; assombrado = pasta guigo
# na selecao e recorte do estilo copiado na luta.
ROSTO = {"guigo": (0.32, 0.76), "rodolpho": (0.50, 0.88),
         "nuscas": (0.42, 0.82), "piu": (0.42, 0.90),
         "mushi": (0.44, 0.86), "alex": (0.54, 0.96)}
OLHOS = {"guigo": (0.68, 0.36), "rodolpho": (0.52, 0.34),
         "nuscas": (0.78, 0.40), "piu": (0.62, 0.44),
         "mushi": (0.66, 0.52), "alex": (0.60, 0.42)}
LARG = {"guigo": 1.0, "rodolpho": 0.7336, "nuscas": 0.8204,
        "piu": 0.8204, "mushi": 0.7102, "alex": 0.6931}
AMARELO = (250, 204, 21)
VERMELHO = (248, 113, 113)


def sprite(nome, skin=1, pose="idle"):
    return Image.open(os.path.join(
        SPR, nome, f"skin{skin}/{pose}.png")).convert("RGBA")


def silhueta(im, cor=(4, 2, 12)):
    alfa = im.getchannel("A")
    sil = Image.new("RGBA", im.size, cor + (255,))
    sil.putalpha(alfa)
    return sil


def retrato(nome, lado_caixa, espelhar=False, sombra=False,
            cor_olhos=(255, 60, 60)):
    """Caixa do retrato igual ao desenharRetrato: fundo
    (26,12,48), imagem quadrada encaixada com margem 3."""
    im = sprite(nome)
    x0, x1 = ROSTO[nome]
    cx0, cx1 = int(im.width * x0), int(im.width * x1)
    ch = min(cx1 - cx0, im.height)
    corte = im.crop((cx0, 0, cx0 + ch, ch))
    if espelhar:
        corte = corte.transpose(Image.FLIP_LEFT_RIGHT)
    lado = lado_caixa - 6
    corte = corte.resize((lado, lado), Image.LANCZOS)
    caixa = Image.new("RGBA", (lado_caixa, lado_caixa),
                      (26, 12, 48, 255))
    if sombra:
        # contorno roxo deslocado + preto solido + olhos
        cont = silhueta(corte, (92, 40, 150))
        for ox, oy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
            caixa.alpha_composite(cont, (3 + ox, 3 + oy))
        caixa.alpha_composite(silhueta(corte), (3, 3))
        d = ImageDraw.Draw(caixa)
        fox, foy = OLHOS[nome]
        if espelhar:
            fox = 1 - fox
        ex, ey = 3 + lado * fox, 3 + lado * foy
        sep, raio = lado * 0.055, max(1.2, lado * 0.028)
        for sx in (-sep, sep):
            d.ellipse([ex + sx - raio * 1.6, ey - raio * 1.6,
                       ex + sx + raio * 1.6, ey + raio * 1.6],
                      fill=cor_olhos + (110,))
            d.line([ex + sx - raio * 1.8, ey - raio * 0.7,
                    ex + sx + raio * 1.8, ey + raio * 0.4],
                   fill=cor_olhos + (255,), width=3)
    else:
        caixa.alpha_composite(corte, (3, 3))
    return caixa


def moldura(d, x, y, lado, cor):
    d.rectangle([x + 2, y + 2, x + lado - 2, y + lado - 2],
                outline=cor, width=4)
    d.rectangle([x + 5, y + 5, x + lado - 5, y + lado - 5],
                outline=(10, 5, 24), width=2)


def fundo_luta():
    bg = Image.open(CEN).convert("RGBA").resize((W, H),
                                                 Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    # faixa escura atras do HUD (gradiente aprox. do jogo)
    faixa = Image.new("RGBA", (W, 128), (0, 0, 0, 0))
    fd = ImageDraw.Draw(faixa)
    for yy in range(128):
        alfa = int(150 * (1 - yy / 150))
        fd.line([(0, yy), (W, yy)], fill=(4, 2, 12, alfa))
    bg.alpha_composite(faixa, (0, 0))
    return bg


def lutador(bg, nome, cx, espelhar=False, sombra=False):
    im = sprite(nome)
    h = 355  # idle na luta (0.30.3, proporcao do Darkness)
    w = round(im.width * h / im.height * LARG[nome])
    im = im.resize((w, h), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if sombra:
        im = silhueta(im, (5, 3, 14))
        d = ImageDraw.Draw(im)
        ex = round(w * (0.38 if espelhar else 0.62))
        ey = round(h * 0.10)
        d.ellipse([ex - 5, ey - 3, ex + 5, ey + 3],
                  fill=(255, 60, 60, 255))
    bg.alpha_composite(im, (cx - w // 2, 474 - h))


def barra_vida(d, esquerda, frac):
    x0 = 28 if esquerda else 532
    larg, y0, y1, incl = 400, 16, 56, 24
    if esquerda:
        pts = [(x0, y0), (x0 + larg, y0),
               (x0 + larg - incl, y1), (x0, y1)]
    else:
        pts = [(x0 + incl, y0), (x0 + larg, y0),
               (x0 + larg, y1), (x0, y1)]
    d.polygon([(px, py + 4) for px, py in pts], fill=(0, 0, 0, 160))
    d.polygon(pts, fill=(74, 12, 18, 255),
              outline=(210, 216, 232), width=3)
    vw = int(larg * frac)
    if esquerda:
        vida = [(x0, y0), (x0 + vw, y0),
                (x0 + vw - incl, y1), (x0, y1)]
    else:
        vida = [(x0 + larg - vw + incl, y0), (x0 + larg, y0),
                (x0 + larg, y1), (x0 + larg - vw, y1)]
    cor = (52, 220, 110) if frac > 0.5 else (250, 204, 21)
    d.polygon(vida, fill=cor + (255,))
    d.line([vida[0], vida[1]], fill=(220, 255, 230), width=5)
    for sx in range(x0 + 40, x0 + larg, 40):
        d.line([(sx, y0), (sx, y1)], fill=(0, 0, 0, 60), width=2)


def barra_energia(d, esquerda, frac, rotulo):
    x0 = 28 if esquerda else 692
    larg, y0, y1, incl = 240, 500, 528, 14
    if esquerda:
        pts = [(x0, y0), (x0 + larg, y0),
               (x0 + larg - incl, y1), (x0, y1)]
    else:
        pts = [(x0 + incl, y0), (x0 + larg, y0),
               (x0 + larg, y1), (x0, y1)]
    d.polygon(pts, fill=(8, 18, 34, 255),
              outline=(190, 220, 245), width=3)
    vw = int(larg * frac)
    if esquerda:
        ench = [(x0, y0), (x0 + vw, y0),
                (x0 + vw - incl, y1), (x0, y1)]
    else:
        ench = [(x0 + larg - vw + incl, y0), (x0 + larg, y0),
                (x0 + larg, y1), (x0 + larg - vw, y1)]
    d.polygon(ench, fill=(56, 130, 190, 255))
    f = ImageFont.truetype(FB, 15)
    if esquerda:
        d.text((x0 + 8, 520), rotulo, font=f,
               fill=(210, 240, 255), anchor="lm",
               stroke_width=2, stroke_fill="black")
    else:
        d.text((x0 + larg - 8, 520), rotulo, font=f,
               fill=(210, 240, 255), anchor="rm",
               stroke_width=2, stroke_fill="black")


def timer_e_pausa(d, tempo):
    d.rounded_rectangle([436, 8, 524, 82], 10,
                        fill=(8, 6, 20, 235),
                        outline=AMARELO, width=3)
    f = ImageFont.truetype(FB, 50)
    d.text((480, 66), tempo, font=f, fill="white", anchor="ms",
           stroke_width=2, stroke_fill=(60, 30, 0))
    # pausa no centro, embaixo do timer (0.30.4)
    d.rounded_rectangle([456, 104, 504, 140], 10,
                        fill=(20, 10, 38, 170),
                        outline=(139, 92, 246), width=3)
    f2 = ImageFont.truetype(FB, 24)
    d.text((480, 131), "II", font=f2, fill="white", anchor="ms")


def nome_hud(d, txt, x, ancora):
    f = ImageFont.truetype(FB, 30)
    for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2),
                   (-2, -2), (2, 2)):
        d.text((x + dx, 100 + dy), txt, font=f, fill="black",
               anchor=ancora)
    d.text((x, 100), txt, font=f, fill="white", anchor=ancora)


def secundaria(d, txt, x, ancora, cor, tam=16):
    f = ImageFont.truetype(FN, tam)
    d.text((x, 124), txt, font=f, fill=cor, anchor=ancora,
           stroke_width=2, stroke_fill="black")


def rodape(d, txt):
    d.rectangle([0, 528, W, H], fill=(10, 5, 24, 255))
    f = ImageFont.truetype(FB, 11)
    d.text((480, 534), txt, font=f, fill=(216, 180, 254),
           anchor="mm")


def chip(bg, d, nome, rotulo, x, caiu, em_campo, cor_borda,
         sombra=False):
    # chip do time y148-190 (0.30.4, abaixo do retrato)
    d.rounded_rectangle([x, 148, x + 104, 190], 7,
                        fill=(12, 6, 28, 205),
                        outline=cor_borda if em_campo
                        else (90, 70, 130), width=3)
    bg.alpha_composite(
        retrato(nome, 36, espelhar=x > 480, sombra=sombra),
        (x + 3, 151))
    f = ImageFont.truetype(FB, 13 if len(rotulo) <= 7 else 8)
    d.text((x + 40, 174), rotulo, font=f,
           fill=(170, 160, 180) if caiu else "white",
           anchor="lm")
    if caiu:
        d.rectangle([x, 148, x + 104, 190], fill=(0, 0, 0, 110))
        d.line([(x + 39, 169), (x + 101, 169)],
               fill=(239, 68, 68), width=3)
        fx = ImageFont.truetype(FB, 26)
        d.text((x + 20, 178), "✕", font=fx,
               fill=(239, 68, 68), anchor="ms")


def render_168():
    bg = fundo_luta()
    lutador(bg, "guigo", 300)
    lutador(bg, "rodolpho", 660, espelhar=True)
    d = ImageDraw.Draw(bg, "RGBA")
    barra_vida(d, True, 0.82)
    barra_vida(d, False, 0.64)
    timer_e_pausa(d, "87")
    # retrato Opcao A 80x80 abaixo da ponta externa
    bg.alpha_composite(retrato("guigo", 80), (24, 62))
    bg.alpha_composite(retrato("rodolpho", 80, espelhar=True),
                       (856, 62))
    moldura(d, 24, 62, 80, AMARELO)
    moldura(d, 856, 62, 80, VERMELHO)
    nome_hud(d, "DARKNESS", 114, "ls")
    nome_hud(d, "BATUTA", 846, "rs")
    secundaria(d, "ARCADE 2/4 · 012340 PTS", 114, "ls", AMARELO,
               tam=17)
    f = ImageFont.truetype(FB, 40)
    d.text((200, 172), "3 HITS!", font=f, fill=AMARELO,
           anchor="ms", stroke_width=3,
           stroke_fill=(120, 40, 0))
    barra_energia(d, True, 0.62, "ENERGIA  x2")
    barra_energia(d, False, 0.34, "ENERGIA  x1")
    rodape(d, "ESPELHO 0.30.4 · HUD retrato Opção A aplicado "
              "· não é captura do aparelho")
    bg.convert("RGB").save(os.path.join(
        OUT, "168-hud-retrato-opcao-a-aplicado.png"))


def render_169():
    # 3v3: Piu x Assombrado (estilo Alex, silhueta de rosto)
    # com chips dos times abaixo dos retratos, sem colidir
    bg = fundo_luta()
    lutador(bg, "piu", 300)
    lutador(bg, "alex", 660, espelhar=True, sombra=True)
    d = ImageDraw.Draw(bg, "RGBA")
    barra_vida(d, True, 0.71)
    barra_vida(d, False, 0.88)
    timer_e_pausa(d, "64")
    f = ImageFont.truetype(FB, 17)
    d.text((480, 96), "3 VS 3 TEAM · LUTA 2", font=f,
           fill=AMARELO, anchor="ms", stroke_width=2,
           stroke_fill="black")
    bg.alpha_composite(retrato("piu", 80), (24, 62))
    bg.alpha_composite(retrato("alex", 80, espelhar=True,
                               sombra=True), (856, 62))
    moldura(d, 24, 62, 80, AMARELO)
    moldura(d, 856, 62, 80, VERMELHO)
    nome_hud(d, "PIU", 114, "ls")
    nome_hud(d, "ASSOMBRADO", 846, "rs")
    secundaria(d, "O Chefão · estilo ALEX", 846, "rs",
               VERMELHO)
    # chips: esquerda x28+i*108, direita alinhada em 932
    chip(bg, d, "nuscas", "NUSCAS", 28, True, False, AMARELO)
    chip(bg, d, "piu", "PIU", 136, False, True, AMARELO)
    chip(bg, d, "mushi", "MUSHI", 244, False, False, AMARELO)
    x_dir = 932 - 3 * 108 + 4
    chip(bg, d, "guigo", "ASSOMBRADO", x_dir, True, False,
         VERMELHO, sombra=True)
    chip(bg, d, "alex", "ASSOMBRADO", x_dir + 108, False, True,
         VERMELHO, sombra=True)
    chip(bg, d, "guigo", "ASSOMBRADO", x_dir + 216, False,
         False, VERMELHO, sombra=True)
    barra_energia(d, True, 0.45, "ENERGIA  x1")
    barra_energia(d, False, 0.93, "ENERGIA  x3")
    rodape(d, "ESPELHO 0.30.4 · Assombrado de rosto em "
              "silhueta + chips 3v3 · não é captura")
    bg.convert("RGB").save(os.path.join(
        OUT, "169-hud-retrato-assombrado-chips.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    render_168()
    render_169()
    print("168/169 gerados")
