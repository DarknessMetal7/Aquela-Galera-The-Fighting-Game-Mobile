#!/usr/bin/env python3
"""Opções de retrato de rosto no HUD da luta (pedido do Guigo 2026-12-17).

Render-espelho com sprites reais, NÃO captura de aparelho.
A: retrato quadrado ABAIXO da ponta externa da barra (KOF clássico), rosto grande.
B: retrato NA PONTA da barra, alinhado com ela; a barra começa depois do rosto.
C: retrato grande inclinado abaixo da barra, placa com nome ao lado.
Recorte só rosto/ombros, sem esticar (proporção preservada), sem borrão:
resize LANCZOS só para baixo a partir do sprite 440px.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

BASE = os.path.join(os.path.dirname(__file__), "..")
SPR = os.path.join(BASE, "app/src/main/assets/sprites")
CEN = os.path.join(BASE, "app/src/main/assets/cenarios/bar.png")
OUT = os.path.join(BASE, "renders")
W, H = 960, 540
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# recorte do rosto: (x0,x1) em fração da largura, y até fração da altura
ROSTO = {
    "guigo": (0.32, 0.76), "rodolpho": (0.50, 0.88), "nuscas": (0.42, 0.82),
    "piu": (0.42, 0.90), "mushi": (0.44, 0.86), "alex": (0.54, 0.96),
}
NOMES = {"guigo": "DARKNESS", "rodolpho": "BATUTA", "nuscas": "NUSCAS",
         "piu": "PIU", "mushi": "MUSHI", "alex": "ALEX"}


def sprite(nome):
    return Image.open(os.path.join(SPR, nome, "skin1/idle.png")).convert("RGBA")


def retrato(nome, lado, espelhar=False):
    """Rosto/ombros quadrado, proporção preservada, fundo roxo escuro."""
    im = sprite(nome)
    x0, x1 = ROSTO[nome]
    cx0, cx1 = int(im.width * x0), int(im.width * x1)
    ch = cx1 - cx0  # quadrado
    corte = im.crop((cx0, 0, cx1, min(ch, im.height)))
    if espelhar:
        corte = corte.transpose(Image.FLIP_LEFT_RIGHT)
    fundo = Image.new("RGBA", (lado, lado), (26, 12, 48, 255))
    corte = corte.resize((lado, lado), Image.LANCZOS)
    fundo.alpha_composite(corte)
    return fundo


def fundo_luta():
    bg = Image.open(CEN).convert("RGBA").resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
    # faixa escura do HUD
    faixa = Image.new("RGBA", (W, 150), (5, 3, 16, 165))
    bg.alpha_composite(faixa, (0, 0))
    return bg


def lutadores(bg):
    for nome, cx, esp in (("guigo", 300, False), ("rodolpho", 660, True)):
        im = sprite(nome)
        h = 350
        w = int(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        if esp:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        bg.alpha_composite(im, (cx - w // 2, 470 - h))


def barra(d, x, y, larg, frac, esquerda, alt=34):
    incl = 20
    if esquerda:
        pts = [(x, y), (x + larg, y), (x + larg - incl, y + alt), (x, y + alt)]
    else:
        pts = [(x + incl, y), (x + larg, y), (x + larg, y + alt), (x, y + alt)]
    d.polygon([(px + 3, py + 4) for px, py in pts], fill=(0, 0, 0, 170))
    d.polygon(pts, fill=(74, 12, 18, 255), outline=(210, 216, 232), width=3)
    # vida
    vw = int((larg - incl) * frac)
    if esquerda:
        vida = [(x + 3, y + 3), (x + 3 + vw, y + 3),
                (x + 3 + vw - incl, y + alt - 3), (x + 3, y + alt - 3)]
    else:
        vida = [(x + larg - 3 - vw + incl, y + 3), (x + larg - 3, y + 3),
                (x + larg - 3, y + alt - 3), (x + larg - 3 - vw, y + alt - 3)]
    d.polygon(vida, fill=(52, 220, 110, 255))
    d.line([vida[0], vida[1]], fill=(190, 255, 210), width=4)


def timer(d):
    d.rounded_rectangle([438, 10, 522, 78], 9, fill=(8, 6, 20, 240),
                        outline=(250, 204, 21), width=3)
    f = ImageFont.truetype(FB, 44)
    d.text((480, 44), "87", font=f, fill="white", anchor="mm",
           stroke_width=2, stroke_fill=(60, 30, 0))


def nome(d, txt, x, y, ancora):
    f = ImageFont.truetype(FB, 27)
    d.text((x, y), txt, font=f, fill="white", anchor=ancora,
           stroke_width=3, stroke_fill="black")


def moldura(d, x, y, lado, cor):
    d.rectangle([x - 3, y - 3, x + lado + 3, y + lado + 3],
                outline=cor, width=4)
    d.rectangle([x, y, x + lado, y + lado], outline=(10, 5, 24), width=2)


def rodape(d, txt):
    d.rectangle([0, 492, W, H], fill=(10, 5, 24, 255))
    d.line([0, 492, W, 492], fill=(168, 85, 247), width=2)
    f = ImageFont.truetype(FB, 19)
    d.text((24, 516), txt, font=f, fill=(216, 180, 254), anchor="lm")


def opcao_a():
    bg = fundo_luta(); lutadores(bg); d = ImageDraw.Draw(bg)
    barra(d, 24, 14, 400, 0.82, True); barra(d, 536, 14, 400, 0.64, False)
    timer(d)
    # retrato 80px abaixo da ponta externa + nome ao lado
    bg.alpha_composite(retrato("guigo", 80), (24, 56))
    bg.alpha_composite(retrato("rodolpho", 80, True), (856, 56))
    moldura(d, 24, 56, 80, (250, 204, 21)); moldura(d, 856, 56, 80, (248, 113, 113))
    nome(d, "DARKNESS", 114, 82, "lm"); nome(d, "BATUTA", 846, 82, "rm")
    f = ImageFont.truetype(FB, 15)
    d.text((114, 112), "3 HITS!", font=f, fill=(250, 204, 21), anchor="lm",
           stroke_width=2, stroke_fill="black")
    rodape(d, "OPÇÃO A · rosto abaixo da barra (KOF clássico) · espelho, não captura")
    bg.convert("RGB").save(os.path.join(OUT, "157-hud-retrato-opcao-a-abaixo.png"))


def opcao_b():
    bg = fundo_luta(); lutadores(bg); d = ImageDraw.Draw(bg)
    # retrato na ponta, mesma altura da barra+nome; barra começa depois
    bg.alpha_composite(retrato("guigo", 92), (18, 10))
    bg.alpha_composite(retrato("rodolpho", 92, True), (850, 10))
    moldura(d, 18, 10, 92, (250, 204, 21)); moldura(d, 850, 10, 92, (248, 113, 113))
    barra(d, 122, 14, 302, 0.82, True); barra(d, 536, 14, 302, 0.64, False)
    timer(d)
    nome(d, "DARKNESS", 126, 72, "lm"); nome(d, "BATUTA", 834, 72, "rm")
    rodape(d, "OPÇÃO B · rosto na ponta da barra, alinhado com ela · espelho, não captura")
    bg.convert("RGB").save(os.path.join(OUT, "158-hud-retrato-opcao-b-ponta.png"))


def opcao_c():
    bg = fundo_luta(); lutadores(bg); d = ImageDraw.Draw(bg)
    barra(d, 24, 14, 400, 0.82, True); barra(d, 536, 14, 400, 0.64, False)
    timer(d)
    # retrato grande 104 inclinado (paralelogramo) abaixo da barra
    for nome_l, x, esp, cor in (("guigo", 24, False, (250, 204, 21)),
                                ("rodolpho", 832, True, (248, 113, 113))):
        r = retrato(nome_l, 104, esp)
        masc = Image.new("L", (128, 104), 0)
        ImageDraw.Draw(masc).polygon(
            [(24, 0), (128, 0), (104, 104), (0, 104)], fill=255)
        tela = Image.new("RGBA", (128, 104), (0, 0, 0, 0))
        tela.paste(r, (12, 0))
        tela.putalpha(masc)
        bg.alpha_composite(tela, (x, 54))
        d.polygon([(x + 24, 54), (x + 128, 54), (x + 104, 158), (x, 158)],
                  outline=cor, width=4)
    nome(d, "DARKNESS", 164, 92, "lm"); nome(d, "BATUTA", 796, 92, "rm")
    rodape(d, "OPÇÃO C · rosto grande inclinado abaixo da barra · espelho, não captura")
    bg.convert("RGB").save(os.path.join(OUT, "159-hud-retrato-opcao-c-grande.png"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    opcao_a(); opcao_b(); opcao_c()
    print("157/158/159 gerados")
