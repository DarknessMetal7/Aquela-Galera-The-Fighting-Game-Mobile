#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renders-espelho das expressões sutis (renders 139-142).

O Guigo achou a versão anterior exagerada e com rabiscos (overlay
por código + boca desenhada com ruído/grade). Aqui: opções A sutil
(recomendada, aplicada), B média e C forte -- todas limpas, geradas
pela própria tools/corrigir_expressoes.py a partir dos originais de
tools/sprites-antes-expressoes.zip -- e o elenco/luta com a opção A
já aplicada nos assets, sem overlay sobre o rosto.
960x540, cenário e sprites reais de assets; é render, não captura.
"""
import importlib.util
import io
import os
import zipfile

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(RAIZ, "app", "src", "main", "assets")
RENDERS = os.path.join(RAIZ, "renders")
W, H, CHAO = 960, 540, 468
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_spec = importlib.util.spec_from_file_location(
    "corrigir_expressoes", os.path.join(RAIZ, "tools",
                                        "corrigir_expressoes.py"))
ce = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ce)

PERSONAGENS = [("piu", "PIU"), ("alex", "ALEX"), ("mushi", "MUSHI"),
               ("rodolpho", "BATUTA")]


def fonte(tam):
    return ImageFont.truetype(FB, tam)


def texto(d, s, x, y, tam, cor, anchor="mm"):
    d.text((x + 2, y + 2), s, font=fonte(tam), fill=(0, 0, 0),
           anchor=anchor)
    d.text((x, y), s, font=fonte(tam), fill=cor, anchor=anchor)


def legenda(img, s):
    d = ImageDraw.Draw(img)
    d.rectangle([0, H - 56, W, H], fill=(16, 12, 28))
    d.line([(0, H - 56), (W, H - 56)], fill=(139, 92, 246), width=2)
    texto(d, s, 24, H - 28, 19, (216, 200, 255), anchor="lm")


def original(personagem, pose):
    nome = f"sprites/{personagem}/skin1/{pose}.png"
    with zipfile.ZipFile(os.path.join(
            RAIZ, "tools", "sprites-antes-expressoes.zip")) as z:
        if nome in z.namelist():
            return Image.open(io.BytesIO(z.read(nome))).convert("RGBA")
    return sprite(personagem, pose)


def sprite(personagem, pose):
    return Image.open(os.path.join(
        ASSETS, "sprites", personagem, "skin1",
        pose + ".png")).convert("RGBA")


def opcao(personagem, pose, letra):
    orig = original(personagem, pose)
    if (personagem, pose) in ce.PULAR:
        return orig
    anc = ce.ancora(personagem, pose, orig)
    return ce.corrigir(orig, personagem, pose,
                       ce.TIPO_POR_POSE[pose], anc, letra)


def rosto(img, personagem, pose, letra, caixa_destino):
    """Recorte do rosto (em volta da boca) dentro da caixa."""
    sp = opcao(personagem, pose, letra)
    anc = ce.ancora(personagem, pose, original(personagem, pose))
    if anc:
        x, y, w, h = anc
        recorte = sp.crop((max(0, x - 50), max(0, y - 60),
                           x + w + 42, y + h + 42))
    else:
        recorte = sp.crop((0, 0, sp.width, 150))
    x0, y0, x1, y1 = caixa_destino
    recorte.thumbnail((x1 - x0 - 8, y1 - y0 - 8), Image.LANCZOS)
    img.paste(recorte, (x0 + (x1 - x0 - recorte.width) // 2,
                        y0 + (y1 - y0 - recorte.height) // 2), recorte)


def folha_opcoes(titulo, linhas, legenda_txt, arquivo):
    img = Image.new("RGB", (W, H), (24, 20, 38))
    d = ImageDraw.Draw(img)
    texto(d, titulo, W // 2, 28, 25, (255, 220, 120))
    colunas = [("A", "A SUTIL (recomendada)", (160, 255, 180)),
               ("B", "B MÉDIA", (255, 240, 170)),
               ("C", "C FORTE", (255, 190, 160))]
    for j, (_, rotulo, cor) in enumerate(colunas):
        texto(d, rotulo, 250 + j * 240, 58, 19, cor)
    for i, (personagem, nome, pose, rotulo_pose) in enumerate(linhas):
        y = 76 + i * 102
        texto(d, nome, 18, y + 42, 19, (255, 255, 255), anchor="lm")
        texto(d, rotulo_pose, 18, y + 66, 14, (190, 180, 220),
              anchor="lm")
        for j, (letra, _, _) in enumerate(colunas):
            x = 140 + j * 240
            d.rectangle([x, y, x + 220, y + 94], fill=(38, 34, 56))
            if letra == "A":
                d.rectangle([x, y, x + 220, y + 94],
                            outline=(120, 230, 150), width=2)
            rosto(img, personagem, pose, letra, (x, y, x + 220, y + 94))
    legenda(img, legenda_txt)
    img.save(os.path.join(RENDERS, arquivo))
    print(arquivo)


def cenario(nome="bar"):
    return Image.open(os.path.join(
        ASSETS, "cenarios", nome + ".png")).convert("RGB").resize((W, H))


def lutador(img, personagem, pose, cx, altura=330, espelhar=False):
    sp = sprite(personagem, pose)
    escala = altura / sp.height
    sp = sp.resize((int(sp.width * escala), altura), Image.LANCZOS)
    if espelhar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    sombra = Image.new("RGBA", (sp.width, 26), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).ellipse([6, 4, sp.width - 6, 22],
                                   fill=(0, 0, 0, 110))
    img.paste(sombra, (cx - sp.width // 2, CHAO - 12), sombra)
    img.paste(sp, (cx - sp.width // 2, CHAO - altura), sp)


def hud(img, nome1, nome2, vida1=0.82, vida2=0.64, tempo="87"):
    d = ImageDraw.Draw(img)
    for x, vida, inverter in [(24, vida1, False),
                              (W - 24 - 380, vida2, True)]:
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


# 139: opções A/B/C no idle sério (sem sorriso permanente)
folha_opcoes(
    "EXPRESSÕES LIMPAS: OPÇÕES A / B / C (idle sério)",
    [(p, n, "idle", "guarda") for p, n in PERSONAGENS],
    "ESPELHO - sem rabisco nem sorriso permanente; A sutil aplicada",
    "139-expressoes-opcoes-abc-idle.png")

# 140: opções A/B/C no esforço e na dor
folha_opcoes(
    "EXPRESSÕES LIMPAS: OPÇÕES A / B / C (esforço e dor)",
    [("piu", "PIU", "soco", "soco esforço"),
     ("alex", "ALEX", "soco", "soco esforço"),
     ("mushi", "MUSHI", "soco2", "soco esforço"),
     ("rodolpho", "BATUTA", "hit", "dor")],
    "ESPELHO - esforço sem grade de dentes, dor sem boca oval gigante",
    "140-expressoes-opcoes-abc-esforco-dor.png")

# 141: elenco inteiro com a opção A aplicada (Batuta = altura do Mushi)
img = cenario("bar")
elenco = [("guigo", "DARKNESS"), ("piu", "PIU"), ("mushi", "MUSHI"),
          ("rodolpho", "BATUTA"), ("alex", "ALEX"), ("nuscas", "NUSCAS")]
for i, (personagem, nome) in enumerate(elenco):
    cx = 95 + i * 155
    lutador(img, personagem, "idle", cx, altura=320)
    texto(ImageDraw.Draw(img), nome, cx, CHAO + 9, 15,
          (255, 255, 255))
legenda(img, "ESPELHO - elenco sério (opção A), sem overlay no rosto")
img.save(os.path.join(RENDERS, "141-elenco-expressao-sutil-a.png"))
print("141-elenco-expressao-sutil-a.png")

# 142: luta com a opção A (esforço x dor, sem overlay)
img = cenario("bar")
lutador(img, "mushi", "soco2", 300)
lutador(img, "piu", "hit", 660, espelhar=True)
hud(img, "MUSHI", "PIU", vida1=0.9, vida2=0.38)
legenda(img, "ESPELHO - opção A na luta: esforço x dor, rosto limpo")
img.save(os.path.join(RENDERS, "142-luta-expressao-sutil-a.png"))
print("142-luta-expressao-sutil-a.png")
