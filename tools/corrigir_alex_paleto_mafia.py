#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Alex de paleto mafia (escolha do Guigo 2026-12-17):
"paleto normal estilo do poderoso chefao da mafia dos filmes"
-- nao camiseta comum, nao camisa de metal. Ele e poser, corpo
normal (a proporcao vem da larguraEscala no codigo, 0.30.3).

Repinta o TORSO nas 5 skins x 30 poses: paleto escuro normal
(preto/cinza bem escuro, bandas duras de sombreamento, sem
borrao), camisa branca em V por baixo, gravata escura
(bordo bem escuro) com no, lapelas desenhadas com contorno
firme, botao e linha de fechamento. Rosto/barba/bandana/
jeans/tenis/pose pixel a pixel iguais -- a mascara e so a da
camisa (mesma geometria da skin1 pras 5 skins, igual ao
corrigir_alex_camiseta.py; a manga curta do sprite fica, so
vira manga do paleto). Estampa caveira/METAL some inteira:
os restos claros/neutros da estampa encostados na camisa
entram na mascara antes de pintar.

Origem reproduzivel: na primeira execucao os 150 PNGs do Alex
(como estavam: boca original restaurada + camisa antiga) sao
guardados em tools/sprites-alex-antes-paleto-mafia.zip; nas
seguintes a ferramenta le desse backup (nunca pinta por cima
do paleto). Reempacota tools/sprites.zip (900 PNGs) no fim.
"""
import io
import os
import zipfile

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

RAIZ = os.path.join(os.path.dirname(__file__), '..')
ALEX = os.path.join(RAIZ, 'app/src/main/assets/sprites/alex')
BACKUP = os.path.join(RAIZ,
                      'tools/sprites-alex-antes-paleto-mafia.zip')
SPRITES_ZIP = os.path.join(RAIZ, 'tools/sprites.zip')

# Ajuste fino do eixo gola->botao por pose (dx, dy) onde a
# deteccao automatica cai fora do peito (cabeca pra tras,
# agachado, caindo). Conferido na folha de poses em zoom.
AJUSTES = {
    'hit': ((34, 0), (-8, 0)),
    'hit2': ((32, 0), (-6, 0)),
    'cair2': ((20, 0), (0, 0)),
    'agachar': ((0, 0), (20, 0)),
    'levantar': ((-8, 0), (6, 0)),
    'chute2': ((24, 0), (12, 0)),
    'pular': ((20, 0), (10, 0)),
    'pular2': ((18, 0), (8, 0)),
    'bloquear': ((12, 0), (4, 0)),
    'agachar2': ((16, 0), (6, 0)),
    'correr': ((14, 0), (6, 0)),
    'especial2': ((12, 0), (6, 0)),
    'soco2': ((14, 0), (6, 0)),
    'vitoria2': ((12, 0), (4, 0)),
    'cair': ((-6, 0), (10, 0)),
}


def mascara_camisa(im):
    """Mascara da camisa (preta + estampa neutra) do Alex.
    Mesma deteccao do corrigir_alex_camiseta.py."""
    h, w = im.shape[:2]
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    mx = im[:, :, :3].max(2)
    mn = im[:, :, :3].min(2)
    yy, _ = np.mgrid[0:h, 0:w]
    mask = ((im[:, :, 3] > 180) & (mx >= 20) & (mx <= 220) &
            ((mx - mn) < 26) & (b < r + 12) &
            (yy > 0.13 * h) & (yy < 0.70 * h))
    lab, n = ndimage.label(mask)
    keep = np.zeros_like(mask)
    for i in range(1, n + 1):
        comp = lab == i
        if comp.sum() >= 550:
            cy = np.where(comp)[0].mean() / h
            if cy < 0.62:
                keep |= comp
    keep = ndimage.binary_fill_holes(keep) & (im[:, :, 3] > 180)
    keep &= ((mx - mn) < 45) | (mx < 60)
    vizinho = ndimage.binary_dilation(keep, iterations=3)
    keep |= vizinho & (im[:, :, 3] > 180) & (mx < 95) & \
        ((mx - mn) < 40) & (b < r + 12) & (yy > 0.13 * h) & \
        (yy < 0.72 * h)
    return keep


def mascara_torso(im):
    """Mascara limpa do torso: so componentes encostados no
    tronco (fora tenis/coxa que a deteccao as vezes pegava),
    buracos neutros da estampa preenchidos e restos claros/
    neutros da estampa encostados na camisa incluidos -- nada
    de caveira/METAL sobrando, sem invadir pele nem jeans
    (saturados, ficam fora)."""
    mask = mascara_camisa(im)
    lab, n = ndimage.label(mask)
    if n == 0:
        return mask
    tamanhos = [(lab == i).sum() for i in range(1, n + 1)]
    nucleo = lab == (1 + int(np.argmax(tamanhos)))
    dilatado = ndimage.binary_dilation(nucleo, iterations=7)
    keep = np.zeros_like(mask)
    for i in range(1, n + 1):
        comp = lab == i
        if comp.sum() >= 80 and (comp & dilatado).any():
            keep |= comp
    mx = im[:, :, :3].max(2)
    mn = im[:, :, :3].min(2)
    buracos = ndimage.binary_fill_holes(keep) & ~keep
    lab_b, n_b = ndimage.label(buracos)
    for i in range(1, n_b + 1):
        comp = lab_b == i
        if comp.sum() <= 2500 and (mx - mn)[comp].mean() < 55:
            keep |= comp
    keep &= im[:, :, 3] > 120
    # Restos da estampa (claros ou contorno neutro) colados na
    # camisa: entram em passadas curtas, so pixel neutro.
    for _ in range(3):
        perto = ndimage.distance_transform_edt(~keep) <= 9
        yy = np.arange(im.shape[0])[:, None]
        topo = np.where(keep)[0].min()
        cand = perto & (im[:, :, 3] > 170) & ((mx - mn) < 68) & \
            (im[:, :, :3].mean(2) > 82) & (yy > topo + 10)
        if not (cand & ~keep).any():
            break
        keep |= cand
    for _ in range(2):
        perto = ndimage.distance_transform_edt(~keep) <= 7
        yy = np.arange(im.shape[0])[:, None]
        ys = np.where(keep)[0]
        cand = perto & (im[:, :, 3] > 170) & ((mx - mn) < 50) & \
            (yy > ys.min() + 12) & (yy < ys.min() +
                                    0.78 * (ys.max() - ys.min()))
        if not (cand & ~keep).any():
            break
        keep |= cand
    return keep


def centro_bandana(im):
    """Centro da bandana azul (componente azul mais alta;
    o jeans azul fica embaixo). Serve pra achar o pescoco."""
    r, g, b, a = im[:, :, 0], im[:, :, 1], im[:, :, 2], im[:, :, 3]
    band = (a > 170) & (b > r + 28) & (b > g + 8) & (b > 70)
    lab, n = ndimage.label(band)
    melhor = None
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < 120:
            continue
        if melhor is None or ys.mean() < melhor[0]:
            melhor = (ys.mean(), xs.mean())
    return melhor


def paleto(im_rgba, pose, mascara):
    """Desenha o paleto mafia sobre a mascara do torso."""
    im = np.array(im_rgba).astype(float)
    mask = mascara
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    h, w = y1 - y0 + 1, x1 - x0 + 1

    def centro(f0, f1):
        sel = (ys >= y0 + f0 * h) & (ys <= y0 + f1 * h)
        return float(xs[sel].mean()), float(ys[sel].mean())

    peito = centro(0.15, 0.32)
    cintura = centro(0.55, 0.78)
    band = centro_bandana(im)
    pescoco_x = peito[0] if band is None else \
        0.5 * peito[0] + 0.5 * (band[1] - 14)
    gola = np.array([pescoco_x + 8., y0 + 4.])
    botao = np.array([cintura[0] + (pescoco_x - peito[0]) * 0.25 + 4,
                      y0 + 0.66 * h])
    if pose in AJUSTES:
        gola = gola + np.array(AJUSTES[pose][0], float)
        botao = botao + np.array(AJUSTES[pose][1], float)
    eixo = botao - gola
    comp = np.linalg.norm(eixo)
    u = eixo / comp
    v = np.array([-u[1], u[0]])
    larguras = []
    for yy in range(int(y0 + 0.18 * h), int(y0 + 0.55 * h)):
        linha = np.where(mask[yy])[0]
        if len(linha) > 10:
            larguras.append(linha.max() - linha.min())
    tw = float(np.percentile(larguras, 55)) if larguras else w * 0.6
    meia_camisa = max(14., tw * 0.185)
    meia_lapela = max(23., tw * 0.305)

    # Base do paleto: bandas DURAS (cel shading) pela distancia
    # da borda + luz lateral; dobras escuras originais ficam,
    # estampa clara nao (nada de degrade borrado).
    dist = ndimage.distance_transform_edt(mask)
    _, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    grad = np.clip((xx - x0) / max(1, w), 0, 1)
    banda = np.clip((dist / 26.) * 0.75 + grad * 0.25, 0, 1)
    banda = np.floor(banda * 4) / 3.
    base = np.zeros_like(im[:, :, :3])
    for c, cor in enumerate([46., 46., 58.]):
        base[:, :, c] = cor * (0.72 + 0.55 * banda)
    dobra = mask & (im[:, :, :3].mean(2) < 34)
    base[dobra] *= 0.55
    base[mask & (dist < 2.2)] = [12, 12, 16]  # contorno firme
    saida = im.copy()
    saida[:, :, :3] = np.where(mask[:, :, None], base,
                               saida[:, :, :3])
    im2 = Image.fromarray(np.clip(saida, 0, 255).astype('uint8'),
                          'RGBA')

    # Camisa/lapelas/gravata vetoriais em supersampling 3x
    # (borda antialiasada fina, contorno firme), recortados
    # na mascara do torso: nunca pintam braco/rosto/jeans.
    s = 3
    ov = Image.new('RGBA', (im2.width * s, im2.height * s),
                   (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    def p(ponto):
        return (float(ponto[0] * s), float(ponto[1] * s))

    def pt(t, off):
        return gola + u * (t * comp) + v * off

    for sinal in (-1, 1):  # lapelas
        pts = [pt(0.0, sinal * meia_camisa * 0.55),
               pt(0.10, sinal * meia_lapela),
               pt(0.30, sinal * meia_lapela * 0.82),
               pt(0.97, sinal * 3)]
        d.polygon([p(q) for q in pts], fill=(58, 58, 72, 255),
                  outline=(8, 8, 12, 255), width=3 * s)
    pts = [pt(-0.01, -meia_camisa), pt(-0.01, meia_camisa),
           pt(1.0, 0)]  # camisa branca em V
    d.polygon([p(q) for q in pts], fill=(243, 241, 233, 255),
              outline=(10, 10, 14, 255), width=3 * s)
    pts = [pt(0.02, meia_camisa * 0.35),
           pt(0.02, meia_camisa * 0.92), pt(0.98, 0)]
    d.polygon([p(q) for q in pts], fill=(208, 206, 199, 255))
    larg_gravata = max(6., tw * 0.062)
    pts = [pt(0.10, -larg_gravata), pt(0.10, larg_gravata),
           pt(0.88, larg_gravata * 0.75), pt(1.0, 0),
           pt(0.88, -larg_gravata * 0.75)]  # gravata escura
    d.polygon([p(q) for q in pts], fill=(64, 18, 26, 255),
              outline=(20, 6, 10, 255), width=2 * s)
    pts = [pt(-0.02, -larg_gravata * 1.3),
           pt(-0.02, larg_gravata * 1.3),
           pt(0.11, larg_gravata * 0.9),
           pt(0.11, -larg_gravata * 0.9)]  # no da gravata
    d.polygon([p(q) for q in pts], fill=(78, 24, 34, 255),
              outline=(20, 6, 10, 255), width=2 * s)
    barra = gola + u * (comp * 1.45)  # fechamento ate a barra
    d.line([p(botao), p(barra)], fill=(8, 8, 12, 255),
           width=3 * s)
    raio = max(4., tw * 0.035)
    d.ellipse([p(botao - np.array([raio, raio])),
               p(botao + np.array([raio, raio]))],
              fill=(16, 16, 22, 255),
              outline=(195, 195, 205, 255), width=2 * s)
    ov = ov.resize(im2.size, Image.LANCZOS)
    ova = np.array(ov)
    ima = np.array(im2)
    sel = mask & (ova[:, :, 3] > 40)
    ima[sel, :3] = ova[sel, :3]
    return Image.fromarray(ima, 'RGBA')


def main():
    arquivos = []
    for skin in sorted(os.listdir(ALEX)):
        pasta = os.path.join(ALEX, skin)
        for nome in sorted(os.listdir(pasta)):
            if nome.endswith('.png'):
                arquivos.append(os.path.join(pasta, nome))
    if not os.path.exists(BACKUP):
        with zipfile.ZipFile(BACKUP, 'w',
                             zipfile.ZIP_DEFLATED) as z:
            for caminho in arquivos:
                z.write(caminho, os.path.relpath(
                    caminho, os.path.join(RAIZ,
                                          'app/src/main/assets')))
        print(f'backup: {BACKUP} ({len(arquivos)} sprites)')
    # Fonte sempre do backup (reprodutivel); mascara por pose
    # a partir da skin1 original, igual pras 5 skins.
    with zipfile.ZipFile(BACKUP) as z:
        originais = {nome: z.read(nome) for nome in z.namelist()}
    mascaras = {}
    for nome, dados in originais.items():
        if '/skin1/' in nome:
            im = np.array(Image.open(io.BytesIO(dados))
                          .convert('RGBA')).astype(float)
            mascaras[os.path.basename(nome)] = mascara_torso(im)
    total = 0
    for caminho in arquivos:
        rel = os.path.relpath(
            caminho, os.path.join(RAIZ, 'app/src/main/assets'))
        pose = os.path.basename(caminho)[:-4]
        original = Image.open(io.BytesIO(originais[rel])) \
            .convert('RGBA')
        novo = paleto(original, pose,
                      mascaras[os.path.basename(caminho)])
        novo.save(caminho)
        total += 1
    print(f'{total} sprites do Alex de paleto mafia '
          f'(5 skins x 30 poses)')
    # Reempacota o sprites.zip inteiro (900 PNGs)
    assets = os.path.join(RAIZ, 'app/src/main/assets/sprites')
    n = 0
    with zipfile.ZipFile(SPRITES_ZIP, 'w',
                         zipfile.ZIP_DEFLATED) as z:
        for raiz, _, nomes in os.walk(assets):
            for nome in sorted(nomes):
                if nome.endswith('.png'):
                    caminho = os.path.join(raiz, nome)
                    z.write(caminho, os.path.relpath(
                        caminho, os.path.join(
                            RAIZ, 'app/src/main/assets')))
                    n += 1
    print(f'sprites.zip reempacotado: {n} PNGs')


if __name__ == '__main__':
    main()
