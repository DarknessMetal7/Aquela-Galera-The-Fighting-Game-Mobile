#!/usr/bin/env python3
"""Logo unificada Aquela Galera The Fighting Game (Mobile 0.19.0).

Fonte/cores do nome iguais a Opcao 1 aprovada pelo Guigo
(AQUELA branco brush inclinado, GALERA roxo vibrante grande,
THE FIGHTING GAME branco, corte vermelho/roxo): recorta o
titulo da arte aprovada, tira o fundo escuro por chave de
brilho (transparencia), devolve a barra escura inclinada
atras do subtitulo (contraste/legibilidade) e reforca cor,
contraste e nitidez sem redesenhar as letras. Sem lavaredas
nas pontas, sem asset/fonte de terceiros novo.

Gera app/src/main/assets/logo.png (960x422, transparente) e
os icones do launcher (mesma arte do icone 3DS aprovado).
"""
import os
import shutil

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(BASE, "..", "opcoes", "aquela-galera",
                   "media-generation-op-o-1-tela-t-tulo-menu-jogo-l-0-"
                   "73296d01-a238-4dce-ad04-3a6b9420a5cc.webp")
# Recorte do titulo inteiro (AQUELA/GALERA/subtitulo + chamas
# roxo/vermelho da propria arte), sem o menu da foto.
CAIXA = (230, 40, 1380, 545)


def logo_transparente(largura=960):
    im = Image.open(SRC).convert("RGB").crop(CAIXA)
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.25)
    a = np.asarray(im).astype(np.int16)
    # Chave pelo brilho: fundo quase preto vira transparente,
    # letras brancas/roxas e chamas ficam opacas.
    alfa = np.clip((a.max(axis=2) - 26) * 2.4, 0, 255).astype(np.uint8)
    logo = im.convert("RGBA")
    logo.putalpha(Image.fromarray(alfa).filter(ImageFilter.GaussianBlur(0.7)))
    # Barra escura inclinada atras de THE FIGHTING GAME (a da
    # arte, que a chave apagaria): painel = texto legivel.
    fundo = Image.new("RGBA", logo.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fundo, "RGBA")
    d.polygon([(150, 438), (745, 402), (782, 452), (185, 492)],
              fill=(5, 3, 12, 238))
    d.line([(150, 438), (745, 402)], fill=(220, 38, 38, 220), width=3)
    fundo.alpha_composite(logo)
    # Rampa de alfa na borda esquerda: a lua roxa da arte nao
    # termina em corte reto sobre o fundo das telas.
    arr = np.asarray(fundo).astype(np.float32)
    rampa = np.clip(np.arange(arr.shape[1]) / (arr.shape[1] * 0.04), 0, 1) ** 1.5
    arr[:, :, 3] *= rampa[None, :]
    fundo = Image.fromarray(arr.astype(np.uint8))
    altura = round(largura * fundo.height / fundo.width)
    return fundo.resize((largura, altura), Image.LANCZOS)


def gerar_logo():
    destino = os.path.join(BASE, "app/src/main/assets/logo.png")
    antigo = os.path.join(BASE, "tools/logo-gotico-laranja-antigo.png")
    if os.path.exists(destino) and not os.path.exists(antigo):
        shutil.copy(destino, antigo)
    img = logo_transparente(960)
    # 256 cores: leve sem perder legibilidade (conferido visual)
    img.quantize(colors=256, method=Image.FASTOCTREE).save(
        destino, optimize=True)
    print("logo:", destino, img.size, os.path.getsize(destino), "bytes")


def gerar_icones():
    """Icone do launcher = titulo da Opcao 1 sobre chamas
    escurecidas (mesmo desenho do icone 3DS aprovado)."""
    im = Image.open(SRC).convert("RGB")
    tam = 512
    bg = im.crop((850, 250, 1450, 850)).resize((tam, tam), Image.LANCZOS)
    bg = ImageEnhance.Brightness(
        bg.filter(ImageFilter.GaussianBlur(6))).enhance(0.5)
    t = im.crop((170, 35, 1340, 565))
    t = t.resize((tam, round(tam * t.height / t.width)), Image.LANCZOS)
    t = ImageEnhance.Contrast(t).enhance(1.1)
    bg.paste(t, (0, (tam - t.height) // 2))
    d = ImageDraw.Draw(bg)
    d.line([(0, tam - 6), (tam, tam - 6)], fill=(220, 38, 38), width=6)
    d.line([(0, 3), (tam, 3)], fill=(139, 92, 246), width=6)
    for dens, px in {"mdpi": 48, "hdpi": 72, "xhdpi": 96,
                     "xxhdpi": 144, "xxxhdpi": 192}.items():
        pasta = os.path.join(BASE, f"app/src/main/res/mipmap-{dens}")
        os.makedirs(pasta, exist_ok=True)
        bg.resize((px, px), Image.LANCZOS).save(
            os.path.join(pasta, "ic_launcher.png"), optimize=True)
        redondo = bg.resize((px, px), Image.LANCZOS).convert("RGBA")
        mascara = Image.new("L", (px, px), 0)
        ImageDraw.Draw(mascara).ellipse([0, 0, px, px], fill=255)
        redondo.putalpha(mascara)
        redondo.save(os.path.join(pasta, "ic_launcher_round.png"),
                     optimize=True)
        print("icone", dens, px)


if __name__ == "__main__":
    gerar_logo()
    gerar_icones()
