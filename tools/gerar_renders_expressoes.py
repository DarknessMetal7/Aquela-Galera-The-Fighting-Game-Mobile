#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renders-espelho das expressões faciais corrigidas (renders 125-129).
Mesmo padrão dos renders anteriores: 960x540, cenário real de assets,
sprites reais de assets/sprites, legenda honesta embaixo (é render,
não captura do aparelho). O antes vem de tools/sprites-antes-expressoes.zip.
"""
import io
import os
import zipfile

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(RAIZ, "app", "src", "main", "assets")
RENDERS = os.path.join(RAIZ, "renders")
W, H, CHAO = 960, 540, 468
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fonte(tam, bold=True):
    return ImageFont.truetype(FB if bold else FR, tam)


def texto(d, s, x, y, tam, cor, anchor="mm"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0), anchor=anchor)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=anchor)


def sprite(personagem, pose, skin="skin1", antes=False):
    if antes:
        with zipfile.ZipFile(os.path.join(
                RAIZ, "tools", "sprites-antes-expressoes.zip")) as z:
            dados = z.read(f"sprites/{personagem}/{skin}/{pose}.png")
        return Image.open(io.BytesIO(dados)).convert("RGBA")
    return Image.open(os.path.join(
        ASSETS, "sprites", personagem, skin, pose + ".png")).convert("RGBA")


def cenario(nome="bar"):
    im = Image.open(os.path.join(ASSETS, "cenarios", nome + ".png"))
    return im.convert("RGB").resize((W, H))


def lutador(img, personagem, pose, cx, altura=330, espelhar=False,
            base=CHAO, skin="skin1"):
    sp = sprite(personagem, pose, skin)
    escala = altura / sp.height
    sp = sp.resize((int(sp.width * escala), altura), Image.LANCZOS)
    if espelhar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    # sombra suave no chão
    sombra = Image.new("RGBA", (sp.width, 26), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).ellipse([6, 4, sp.width - 6, 22],
                                   fill=(0, 0, 0, 110))
    img.paste(sombra, (cx - sp.width // 2, base - 12), sombra)
    img.paste(sp, (cx - sp.width // 2, base - altura), sp)


def hud(img, nome1, nome2, vida1=0.82, vida2=0.64, tempo="87"):
    d = ImageDraw.Draw(img)
    for x, vida, inverter in [(24, vida1, False), (W - 24 - 380, vida2, True)]:
        d.rectangle([x, 18, x + 380, 38], fill=(58, 16, 16),
                    outline=(240, 200, 60), width=2)
        largura = int(376 * vida)
        x0 = x + 2 + (376 - largura if inverter else 0)
        d.rectangle([x0, 20, x0 + largura, 36], fill=(64, 220, 80))
    d.rectangle([W // 2 - 34, 12, W // 2 + 34, 52], fill=(10, 8, 16),
                outline=(240, 200, 60), width=2)
    texto(d, tempo, W // 2, 32, 28, (255, 255, 255))
    texto(d, nome1, 26, 58, 20, (255, 255, 255), anchor="lm")
    texto(d, nome2, W - 26, 58, 20, (255, 255, 255), anchor="rm")


def legenda(img, s):
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 56, W, H], fill=(16, 12, 28))
    d.line([(0, H - 56), (W, H - 56)], fill=(139, 92, 246), width=2)
    texto(d, s, 24, H - 28, 19, (216, 200, 255), anchor="lm")


def salvar(img, nome):
    img.save(os.path.join(RENDERS, nome))
    print(nome)


# 120: antes/depois (idle sério e hit dor, os 4 corrigidos)
img = Image.new("RGB", (W, H), (24, 20, 38))
d = ImageDraw.Draw(img)
texto(d, "EXPRESSÕES: ANTES x DEPOIS", W // 2, 30, 26, (255, 220, 120))
linhas = [("piu", "PIU", "hit", "hit dor"), ("alex", "ALEX", "cair", "K.O."),
          ("mushi", "MUSHI", "soco2", "soco esforço"),
          ("rodolpho", "BATUTA", "hit", "hit dor")]
for i, (personagem, nome, pose2, rotulo2) in enumerate(linhas):
    y = 62 + i * 108
    texto(d, nome, 18, y + 48, 19, (255, 255, 255), anchor="lm")
    for j, (pose, rotulo) in enumerate(
            [("idle", "idle antes"), ("idle", "idle sério"),
             (pose2, pose2 + " antes"), (pose2, rotulo2)]):
        antes = j % 2 == 0
        sp = sprite(personagem, pose, antes=antes)
        # recorte do rosto (parte de cima do sprite)
        caixa = {("alex", "cair"): (0, 28, 150, 113),
                 ("rodolpho", "hit"): (90, 0, 300, 150)}.get(
                     (personagem, pose),
                     (0, 0, sp.width, min(sp.height, 150)))
        rosto = sp.crop(caixa)
        rosto.thumbnail((170, 84), Image.LANCZOS)
        x = 150 + j * 205
        fundo = Image.new("RGB", (190, 96), (38, 34, 56))
        fundo.paste(rosto, ((190 - rosto.width) // 2, 4), rosto)
        img.paste(fundo, (x, y))
        texto(d, rotulo, x + 95, y + 104, 15,
              (255, 160, 160) if antes else (160, 255, 180))
legenda(img, "ESPELHO - sorriso permanente corrigido: idle sério, hit com dor")
salvar(img, "125-expressoes-antes-depois.png")

# 121: idle sério x golpe com esforço
img = cenario("bar")
lutador(img, "piu", "idle", 270)
lutador(img, "alex", "soco", 690, espelhar=True)
hud(img, "PIU", "ALEX")
legenda(img, "ESPELHO - idle sério/concentrado, soco com dentes cerrados")
salvar(img, "126-expressao-idle-serio-soco-esforco.png")

# 122: hit com dor
img = cenario("bar")
lutador(img, "mushi", "soco2", 300)
lutador(img, "piu", "hit", 660, espelhar=True)
hud(img, "MUSHI", "PIU", vida1=0.9, vida2=0.38)
legenda(img, "ESPELHO - apanhando com cara de dor, sem sorriso")
salvar(img, "127-expressao-hit-dor.png")

# 123: sorriso só na provocação e na vitória
img = cenario("treino")
lutador(img, "piu", "taunt2", 270)
lutador(img, "alex", "idle", 690, espelhar=True)
hud(img, "PIU", "ALEX", vida1=0.75, vida2=0.7)
legenda(img, "ESPELHO - sorriso só na provocação do Piu; Alex sério na guarda")
salvar(img, "128-expressao-taunt-vitoria-sorriso.png")

# 124: K.O. sem sorriso
img = cenario("bar")
lutador(img, "guigo", "vitoria", 300)
sp = sprite("alex", "cair")
sp = sp.resize((int(sp.width * 1.05), int(sp.height * 1.05)), Image.LANCZOS)
img.paste(sp, (560, CHAO - sp.height + 6), sp)
hud(img, "DARKNESS", "ALEX", vida1=0.66, vida2=0.0, tempo="K.O.")
d = ImageDraw.Draw(img)
texto(d, "K.O.!", W // 2, 150, 64, (255, 210, 60))
legenda(img, "ESPELHO - vitória do Darkness; Alex caído de K.O., olho fechado, sem sorriso")
salvar(img, "129-expressao-ko-sem-sorriso.png")
