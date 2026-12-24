#!/usr/bin/env python3
"""Logo v2: titulo inteiro, sem corte na esquerda (Opcao A).

Correcao pedida pelo Guigo (2026-12-17): na tela de titulo a
imagem/fonte do titulo estava cortada no inicio, na esquerda,
e ele perguntou se as chamas do titulo podiam ser preenchidas.

Causa: o recorte antigo da arte aprovada comecava em x=230,
cortando a lua roxa e a pincelada do G; alem disso uma rampa
de alfa apagava a borda esquerda. Agora o recorte comeca em
x=80 (titulo inteiro com margem), sem rampa de corte, e as
chamas atras das letras sao PREENCHIDAS: um campo de chama
roxo (esquerda) -> vermelho (direita), feito da propria arte
desfocada e saturada, recortado numa mancha organica suave,
para nao sobrar buraco transparente entre as letras.

Opcoes geradas para o Guigo escolher (renders 115-117):
 A recuperada (ESCOLHIDA pelo Guigo em 2026-12-17 e aplicada):
   titulo inteiro, chamas como na arte aprovada;
 B chamas preenchidas: campo de chama atras (nao escolhida);
 C chamas preenchidas fortes: campo bem mais opaco (nao escolhida).
Letras/fonte/cores da Opcao 1 aprovada nao sao redesenhadas.
Icone do launcher intocado (Guigo: "o icone ta top").
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.join(BASE, "..", "opcoes", "aquela-galera",
                   "media-generation-op-o-1-tela-t-tulo-menu-jogo-l-0-"
                   "73296d01-a238-4dce-ad04-3a6b9420a5cc.webp")
# Recorte largo: lua roxa inteira a esquerda, pontas das
# chamas a direita, margem em volta (nada encosta na borda).
CAIXA = (80, 5, 1520, 565)


def _arte():
    im = Image.open(SRC).convert("RGB").crop(CAIXA)
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.25)
    return im


def _titulo_transparente(im):
    a = np.asarray(im).astype(np.int16)
    alfa = np.clip((a.max(axis=2) - 26) * 2.4, 0, 255).astype(np.uint8)
    logo = im.convert("RGBA")
    logo.putalpha(Image.fromarray(alfa).filter(ImageFilter.GaussianBlur(0.7)))
    # Barra escura atras de THE FIGHTING GAME (coords do recorte
    # antigo +150/+35 pelo novo deslocamento da caixa).
    fundo = Image.new("RGBA", logo.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(fundo, "RGBA")
    d.polygon([(300, 473), (895, 437), (932, 487), (335, 527)],
              fill=(5, 3, 12, 238))
    d.line([(300, 473), (895, 437)], fill=(220, 38, 38, 220), width=3)
    fundo.alpha_composite(logo)
    arr = np.asarray(fundo).astype(np.float32)
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    # Cantos inferiores trazem predios/cenario da arte: apaga
    # suave fora da faixa central do subtitulo.
    canto = np.clip((yy / h - 0.80) / 0.20, 0, 1) * np.clip(
        (np.abs(xx / w - 0.5) - 0.30) / 0.20, 0, 1)
    arr[:, :, 3] *= (1 - canto)
    return Image.fromarray(arr.astype(np.uint8))


def _campo_chamas(im, forca):
    """Chamas preenchidas: a propria arte desfocada/saturada
    vira um campo continuo roxo->vermelho atras das letras,
    recortado numa mancha organica (elipse deformada por
    linguas), com borda suave. forca = alfa maximo 0..255."""
    campo = im.filter(ImageFilter.GaussianBlur(18))
    campo = ImageEnhance.Color(campo).enhance(1.55)
    campo = ImageEnhance.Brightness(campo).enhance(1.12)
    w, h = im.size
    mascara = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mascara)
    # Mancha principal cobrindo atras de AQUELA/GALERA/subtitulo
    d.ellipse([w * 0.02, h * 0.04, w * 0.98, h * 0.98], fill=255)
    # Linguas de chama saindo da mancha (esquerda roxa,
    # direita vermelha na cor do campo desfocado)
    rng = np.random.default_rng(7)
    for i in range(46):
        t = i / 45.0
        cx = w * (0.04 + 0.92 * t)
        topo = h * (0.16 - 0.10 * np.sin(t * np.pi)) + rng.normal(0, 8)
        alt = h * (0.16 + 0.13 * rng.random()) * (0.6 + 0.7 * t)
        larg = w * 0.028 * (0.7 + rng.random())
        d.polygon([(cx - larg, topo + alt), (cx + rng.normal(0, 10), topo),
                   (cx + larg, topo + alt)], fill=255)
    mascara = mascara.filter(ImageFilter.GaussianBlur(14))
    arr = np.asarray(mascara).astype(np.float32) / 255.0
    # Suaviza perto das bordas da imagem: nunca corte reto
    yy, xx = np.mgrid[0:h, 0:w]
    borda = np.minimum(np.minimum(xx, w - xx) / 46.0,
                       np.minimum(yy, h - yy) / 34.0)
    arr *= np.clip(borda, 0, 1) ** 0.7
    saida = campo.convert("RGBA")
    saida.putalpha(Image.fromarray((arr * forca).astype(np.uint8)))
    return saida


def logo_v2(largura=960, opcao="A"):
    im = _arte()
    titulo = _titulo_transparente(im)
    if opcao == "A":
        img = titulo
    else:
        forca = 205 if opcao == "B" else 248
        img = _campo_chamas(im, forca)
        img.alpha_composite(titulo)
    altura = round(largura * img.height / img.width)
    return img.resize((largura, altura), Image.LANCZOS)


def _salvar(img, destino):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    img.quantize(colors=256, method=Image.FASTOCTREE).save(
        destino, optimize=True)
    print(destino, img.size, os.path.getsize(destino), "bytes")


def opcoes_render():
    """Uma imagem por opcao, logo grande sobre fundo escuro
    igual ao da tela de titulo, rotulada em pt-BR."""
    rotulos = {"A": "Opcao A - titulo inteiro, chamas da arte (escolhida)",
               "B": "Opcao B - chamas preenchidas",
               "C": "Opcao C - chamas preenchidas fortes"}
    for i, op in enumerate("ABC"):
        tela = Image.new("RGB", (1280, 720), (10, 6, 24))
        d = ImageDraw.Draw(tela)
        for y in range(720):
            d.line([(0, y), (1280, y)],
                   fill=(10 + y // 60, 6, 24 + y // 45))
        logo = logo_v2(1120, op)
        tela.paste(logo, ((1280 - logo.width) // 2, 120), logo)
        d.text((640, 640), rotulos[op], fill=(230, 220, 255),
               anchor="mm")
        destino = os.path.join(BASE, "renders",
                               f"{115 + i}-logo-opcao-{op.lower()}.png")
        tela.save(destino, optimize=True)
        print(destino)


def aplicar():
    """Aplica a opcao A (escolhida pelo Guigo) nos irmaos:
    Mobile, 3DS e R36S."""
    _salvar(logo_v2(960, "A"),
            os.path.join(BASE, "app/src/main/assets/logo.png"))
    _salvar(logo_v2(512, "A"),
            os.path.join(BASE, "..", "3ds", "gfx", "logo.png"))
    _salvar(logo_v2(960, "A"),
            os.path.join(BASE, "..", "..", "r36s-ports",
                         "aquela-galera", "gamedata", "logo.png"))


if __name__ == "__main__":
    opcoes_render()
    aplicar()
