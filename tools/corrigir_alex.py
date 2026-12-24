#!/usr/bin/env python3
"""Corrige os sprites derivados do Alex (0.9.32).

As poses soco/chute/especial/taunt/vitoria das skins 1/3/4/5 foram
derivadas do idle esticando recortes e ficaram com artefatos: cunha
azul/verde/cinza embaixo do braco estendido (parecia um 3o braco),
linhas laranja soltas, retangulo escuro no quadril e, no chute, a
perna esticada numa cunha gigante. Este script limpa SO os artefatos
a partir dos pixels existentes (sem gerar arte nova):

- soco/especial: apaga tudo a direita do tronco abaixo do braco
  (a cunha e as linhas), mantendo o braco/punho de verdade;
- taunt/vitoria: apaga a faixa do recorte atras do braco;
- chute: apaga a cunha da perna esticada e cola a perna de verdade
  (recorte da perna do idle, girado pra horizontal com nearest);
- todas: apaga o retangulo escuro solto no quadril.

Skin 2 (mafia) nao tem artefato e nao e tocada. Idempotente: rodar
de novo nao estraga (o chute refeito ja nao tem cunha pra apagar,
mas a perna colada seria apagada e recolada igual).
Uso: python3 tools/corrigir_alex.py  (depois reempacotar o
tools/sprites.zip com os PNGs corrigidos).
"""
import os
from PIL import Image

BASE = os.path.join(os.path.dirname(__file__), "..",
                    "app/src/main/assets/sprites/alex")

def apagar(img, caixa):
    px = img.load()
    x0, y0, x1, y1 = caixa
    for y in range(max(0, y0), min(img.height, y1)):
        for x in range(max(0, x0), min(img.width, x1)):
            px[x, y] = (0, 0, 0, 0)

def limpar_quadril(img):
    # Retangulo escuro solto a direita do quadril (x~100-118,
    # y~168-212 no canvas 340): so apaga pixel bem escuro e
    # chapado nessa faixa, sem tocar na calca/perna de verdade
    # (que fica a esquerda de x=100 nessa altura).
    px = img.load()
    for y in range(160, 220):
        for x in range(100, min(img.width, 122)):
            r, g, b, a = px[x, y]
            if a > 0 and r < 45 and g < 45 and b < 70:
                px[x, y] = (0, 0, 0, 0)

for skin in (1, 3, 4, 5):
    pasta = os.path.join(BASE, f"skin{skin}")
    idle = Image.open(os.path.join(pasta, "idle.png")).convert("RGBA")

    for pose in ("soco", "especial"):
        img = Image.open(os.path.join(pasta, f"{pose}.png")).convert("RGBA")
        # Braco estendido fica em y~78-108; abaixo disso, a direita
        # do tronco (x>=104), so existe a cunha/linhas do artefato.
        apagar(img, (104, 101, img.width, 175))
        # Pontinha do recorte encostada no punho: apaga o que nao
        # e pele a direita do tronco, na altura do braco
        px = img.load()
        for y in range(78, 118):
            for x in range(112, img.width):
                r, g, b, a = px[x, y]
                if a > 0 and not (r > 120 and r > g + 20 and g > b):
                    px[x, y] = (0, 0, 0, 0)
        limpar_quadril(img)
        img.save(os.path.join(pasta, f"{pose}.png"))

    # Taunt: braco pra baixo-direita; a faixa do recorte fica
    # atras/abaixo dele. Apaga a cunha mantendo o braco (diagonal
    # de (105,120) a (165,185)): apaga abaixo da diagonal + margem.
    img = Image.open(os.path.join(pasta, "taunt.png")).convert("RGBA")
    px = img.load()
    for y in range(120, 230):
        x_lim = 105 + int((y - 120) * 0.92) + 6
        for x in range(max(0, x_lim), img.width):
            if y > 150 or x > 150:
                px[x, y] = (0, 0, 0, 0)
    limpar_quadril(img)
    img.save(os.path.join(pasta, "taunt.png"))

    # Vitoria: braco levantado a direita da cabeca; a faixa do
    # recorte e a cunha encostada nele. Apaga x>=118 em y<120
    # onde o pixel nao e pele (o braco de verdade e pele).
    img = Image.open(os.path.join(pasta, "vitoria.png")).convert("RGBA")
    px = img.load()
    for y in range(0, 130):
        for x in range(107, img.width):
            r, g, b, a = px[x, y]
            pele = r > 140 and r > g + 25 and g > b
            if a > 0 and not pele:
                px[x, y] = (0, 0, 0, 0)
    limpar_quadril(img)
    img.save(os.path.join(pasta, "vitoria.png"))

    # Chute: apaga a cunha inteira (tudo a direita de x=100 entre
    # y=140 e y=300, menos o pe de apoio) e cola a perna da frente
    # do idle girada pra horizontal, na altura do quadril.
    img = Image.open(os.path.join(pasta, "chute.png")).convert("RGBA")
    apagar(img, (76, 135, img.width, 310))
    apagar(img, (64, 168, 122, 222))  # triangulo da cunha no quadril
    apagar(img, (90, 310, img.width, img.height))  # respingos
    limpar_quadril(img)
    # Perna da frente do idle (abaixo do cinto, com o tenis)
    perna = idle.crop((56, 192, 112, 340))
    # Gira +84 graus (pe pra direita), nearest = pixel duro
    perna = perna.rotate(84, resample=Image.NEAREST, expand=True)
    # Cola com o quadril da perna encostado no quadril do corpo
    img.alpha_composite(perna, (58, 118))
    img.save(os.path.join(pasta, "chute.png"))
    print(f"skin{skin}: soco/especial/taunt/vitoria/chute limpos")

print("alex ok")
