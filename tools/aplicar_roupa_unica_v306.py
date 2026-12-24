#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Roupa unica por personagem (0.30.6, decisao do Guigo).

Darkness e Batuta ficam byte a byte como estavam. Na skin1:
- Alex: paleto mafia que ja estava + chapeu fedora iconico no
  lugar da bandana, manga do paleto e calca social escura.
- Mushi (@mush.tattooist): camisa vermelha/preta de tatuador,
  avental preto discreto com bolso/flash, manga de tatuagem no
  antebraco e fios grisalhos no cabelo ondulado; bigode forte e
  rosto preservados, sem raio/escudo/braco gigante.
- Nuscas: casaco escuro aberto sobre a camiseta verde + touca
  canelada; rosto/barba preservados.
- Piu: mesmo azul e bone, acabamento detalhado (bandas duras
  de sombreamento, contorno, costuras, bolso, corrente discreta,
  paineis do bone e costura do jeans), menos chapado/cartoon.

Tudo e mascara + cel shading em bandas duras (sem blur, sem
rabisco sobre o rosto) nas 30 poses. Origem reproduzivel: na
primeira aplicacao guarda os 900 PNGs atuais em
tools/sprites-antes-roupa-unica.zip; depois le sempre dele.
Aplicar tambem apaga skin2..skin5 dos assets e reempacota
tools/sprites.zip so com a skin1 (6 x 30 = 180 PNGs).

Uso:
  python3 tools/aplicar_roupa_unica_v306.py --dry-run
      # previa em /tmp/roupa-unica-preview (nao mexe nos assets)
  python3 tools/aplicar_roupa_unica_v306.py
      # aplica nos assets, apaga skins extras, reempacota zip
"""
import io
import os
import shutil
import sys
import zipfile

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

RAIZ = os.path.join(os.path.dirname(__file__), '..')
ASSETS = os.path.join(RAIZ, 'app/src/main/assets')
SPRITES = os.path.join(ASSETS, 'sprites')
BACKUP = os.path.join(RAIZ, 'tools/sprites-antes-roupa-unica.zip')
SPRITES_ZIP = os.path.join(RAIZ, 'tools/sprites.zip')
PERSONAGENS = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi', 'alex']
ALTERADOS = ['alex', 'mushi', 'nuscas', 'piu']


# ---------- utilidades de mascara / cel shading ----------

def componentes(mask, minimo=60):
    lab, n = ndimage.label(mask)
    saida = []
    for i in range(1, n + 1):
        comp = lab == i
        tam = int(comp.sum())
        if tam >= minimo:
            ys, xs = np.where(comp)
            saida.append((tam, comp, (int(xs.min()), int(ys.min()),
                                      int(xs.max()), int(ys.max()))))
    return sorted(saida, key=lambda c: -c[0])


def maior_componente(mask, minimo=60):
    comps = componentes(mask, minimo)
    return comps[0][1] if comps else np.zeros_like(mask)


def recolorir(arr, mask, base, bandas=5, escuro=0.55, claro=1.18):
    """Recolore a mascara com bandas DURAS seguindo a luz original."""
    if not mask.any():
        return arr
    lum = arr[:, :, :3].mean(2)
    lo, hi = np.percentile(lum[mask], [8, 92])
    t = np.clip((lum - lo) / max(1.0, hi - lo), 0, 1)
    t = np.floor(t * bandas) / max(1, bandas - 1)
    fator = escuro + (claro - escuro) * t
    for c in range(3):
        arr[:, :, c] = np.where(mask, base[c] * fator, arr[:, :, c])
    return arr


def contorno(arr, mask, cor=(10, 10, 16), largura=2.0):
    if not mask.any():
        return arr
    dist = ndimage.distance_transform_edt(mask)
    borda = mask & (dist <= largura)
    for c in range(3):
        arr[:, :, c] = np.where(borda, cor[c], arr[:, :, c])
    return arr


def pele_mask(arr):
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    return ((a > 150) & (r > 105) & (g > 55) & (g < 205) &
            (b < 175) & (r > g + 18) & (g > b + 5))


def distancia_geodesica(dominio, sementes, maximo=130):
    """Distancia andando dentro do dominio (dilatacao iterativa)."""
    dist = np.full(dominio.shape, 9999, dtype=np.int32)
    atual = sementes & dominio
    dist[atual] = 0
    for passo in range(1, maximo + 1):
        vizinho = ndimage.binary_dilation(atual) & dominio & (dist > passo)
        if not vizinho.any():
            break
        dist[vizinho] = passo
        atual = vizinho
    return dist


def eixo_torso(mask, cabeca_xy):
    """Eixo gola->cintura pela linha de centro do torso.

    t: 0 na gola, 1 na cintura. s: distancia lateral a linha de
    centro (centroide por linha, suavizado). Deitado (cair, torso
    bem mais largo que alto): t anda no x, cabeca a esquerda.
    """
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    yy, xx = np.mgrid[0:mask.shape[0], 0:mask.shape[1]]
    if (x1 - x0) > 1.35 * (y1 - y0):  # deitado
        centros = np.full(mask.shape[1], np.nan)
        for x in range(x0, x1 + 1):
            col = np.where(mask[:, x])[0]
            if len(col):
                centros[x] = (col.min() + col.max()) / 2
        valido = ~np.isnan(centros)
        centros = np.interp(np.arange(mask.shape[1]),
                            np.where(valido)[0], centros[valido])
        t = (xx - x0) / max(1.0, x1 - x0)
        s = yy - centros[None, :]
        centro = np.array([(x0 + x1) / 2, centros[int((x0 + x1) / 2)]])
        u = np.array([1.0, 0.0]); v = np.array([0.0, 1.0])
    else:
        centros = np.full(mask.shape[0], np.nan)
        larguras = []
        for y in range(y0, y1 + 1):
            linha = np.where(mask[y])[0]
            if len(linha):
                larguras.append(linha.max() - linha.min())
        limite_larg = np.median(larguras) * 1.45 if larguras else 999
        for y in range(y0, y1 + 1):
            linha = np.where(mask[y])[0]
            if len(linha) and linha.max() - linha.min() <= limite_larg:
                centros[y] = (linha.min() + linha.max()) / 2
        valido = ~np.isnan(centros)
        centros = np.interp(np.arange(mask.shape[0]),
                            np.where(valido)[0], centros[valido])
        # suaviza a linha de centro (sem degrau)
        nucleo = np.ones(31) / 31
        centros = np.convolve(np.pad(centros, 15, mode='edge'),
                              nucleo, mode='valid')
        t = (yy - y0) / max(1.0, y1 - y0)
        s = xx - centros[:, None]
        centro = np.array([centros[int((y0 + y1) / 2)], (y0 + y1) / 2])
        u = np.array([0.0, 1.0]); v = np.array([1.0, 0.0])
    meia = np.percentile(np.abs(s[mask]), 94) if mask.any() else 40
    return t, s, max(18.0, float(meia)), centro, u, v, (0, 1)


def sobrepor(im, desenho, clip=None):
    """desenho: funcao(d, escala) em supersampling 3x."""
    s = 3
    ov = Image.new('RGBA', (im.width * s, im.height * s), (0, 0, 0, 0))
    desenho(ImageDraw.Draw(ov), s)
    ov = ov.resize(im.size, Image.LANCZOS)
    if clip is None:
        im.alpha_composite(ov)
        return im
    base = np.array(im)
    ova = np.array(ov)
    sel = clip & (ova[:, :, 3] > 40)
    base[sel, :3] = ova[sel, :3]
    base[sel, 3] = np.maximum(base[sel, 3], ova[sel, 3])
    return Image.fromarray(base, 'RGBA')


def rotacionar(pontos, centro, graus):
    ang = np.deg2rad(graus)
    rot = np.array([[np.cos(ang), -np.sin(ang)],
                    [np.sin(ang), np.cos(ang)]])
    return [tuple(centro + rot @ (np.array(p, float) - centro))
            for p in pontos]


# ---------- Alex: chapeu de mafia + manga + calca social ----------

ANGULO_ALEX = {'cair': -82, 'cair2': -46, 'hit': -36, 'hit2': -27,
               'levantar': -12, 'bloquear2': -10, 'especial': -10,
               'correr': -8, 'correr2': -8, 'correr3': -8}


def alex(im, pose):
    arr = np.array(im).astype(float)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    azul = (a > 150) & (b > r + 25) & (b > g + 5) & (b > 60)
    # bandana: componentes azuis na regiao da cabeca
    if pose == 'cair':
        regiao = np.zeros_like(azul); regiao[:, :70] = True
    elif pose in ('hit', 'hit2', 'cair2'):
        regiao = np.zeros_like(azul); regiao[:130, :130] = True
    else:
        regiao = np.zeros_like(azul)
        regiao[:int(0.24 * arr.shape[0]), :] = True
    bandana = azul & regiao
    comps = componentes(bandana, 40)
    if not comps:
        return im
    # componente principal = a faixa na cabeca (maior na regiao alta)
    cabeca_comps = [c for c in comps if c[2][3] - c[2][1] < 58
                    and c[2][2] - c[2][0] < 105] or comps
    principal = max(cabeca_comps, key=lambda c: c[0] - 18 * c[2][1]
                    if pose != 'cair' else c[0])
    _, _, (x0, y0, x1, y1) = principal
    if pose == 'cair':
        centro = np.array([30.0, 62.0]); escala = 0.92
    elif pose == 'hit':
        centro = np.array([60.0, 30.0]); escala = 0.95
    elif pose == 'hit2':
        centro = np.array([74.0, 36.0]); escala = 0.92
    elif pose == 'cair2':
        centro = np.array([60.0, 30.0]); escala = 0.92
    else:
        escala = np.clip((x1 - x0) / 64.0, 0.42, 1.12)
        centro = np.array([(x0 + x1) / 2 + 7 * escala,
                           y1 - 1 * escala])
    angulo = ANGULO_ALEX.get(pose, -6)

    # apaga a bandana: pontas viram transparente, faixa vira pele
    # sombreada (o chapeu cobre quase tudo; rosto nao muda)
    pontas = bandana & ~principal[1]
    arr[ndimage.binary_dilation(pontas, iterations=3) &
        ~principal[1], 3] = 0
    faixa = principal[1]
    recolorir(arr, faixa, (196, 138, 102), bandas=4,
              escuro=0.62, claro=1.05)
    if pose not in ('cair', 'cair2', 'hit', 'hit2'):
        xx_faixa = np.arange(arr.shape[1])[None, :]
        fora = faixa & ((xx_faixa < centro[0] - 31 * escala) |
                        (xx_faixa > centro[0] + 35 * escala))
        arr[fora, 3] = 0

    # torso do paleto (neutro escuro) pra manga e calca
    mx = arr[:, :, :3].max(2); mn = arr[:, :, :3].min(2)
    yy = np.arange(arr.shape[0])[:, None]
    torso = ((a > 150) & (mx < 105) & ((mx - mn) < 48) &
             (yy > 0.10 * arr.shape[0]) & (yy < 0.70 * arr.shape[1] * 0 +
                                              0.70 * arr.shape[0]))
    torso = maior_componente(torso, 250)
    torso = ndimage.binary_fill_holes(torso) & (a > 120)

    # manga longa do paleto: pele perto do torso andando pelo braco,
    # mao/forearm distal ficam de fora; punho branco na borda
    pele = pele_mask(arr)
    sementes = ndimage.binary_dilation(torso, iterations=3) & pele
    dist_cabeca = np.sqrt((np.arange(arr.shape[1])[None, :] - centro[0]) ** 2 +
                          (yy - centro[1]) ** 2)
    sementes &= dist_cabeca > 58 * escala
    dominio = pele & (dist_cabeca > 52 * escala)
    geo = distancia_geodesica(dominio, sementes, 120)
    limite = 64 * max(escala, 0.72)
    manga = np.zeros_like(dominio)
    punho = np.zeros_like(dominio)
    for _, comp, _ in componentes(dominio, 120):
        if not (comp & sementes).any():
            continue
        if (comp & (dist_cabeca < 44 * escala)).any():
            continue  # rosto/pescoco nunca vira manga
        maximo = geo[comp].max()
        fim = min(limite, maximo - 30)
        if fim < 16:
            continue
        manga |= comp & (geo <= fim)
        punho |= comp & (geo > fim) & (geo <= fim + 7)
    recolorir(arr, manga, (44, 44, 58), bandas=5, escuro=0.5, claro=1.25)
    recolorir(arr, punho, (238, 236, 228), bandas=3, escuro=0.72, claro=1.0)
    contorno(arr, manga, (10, 10, 16), 1.6)

    # calca social escura no lugar do jeans azul (abaixo do torso)
    if torso.any():
        base_torso = np.where(torso)[0].max()
        calca = ((a > 150) & (b >= r + 6) & (b >= g) & (mx < 190) &
                 (yy > base_torso - 26) & (yy < 0.93 * arr.shape[0]))
        calca = ndimage.binary_closing(calca, iterations=2) & (a > 120)
        recolorir(arr, calca, (36, 40, 52), bandas=5,
                  escuro=0.72, claro=1.08)
        contorno(arr, calca, (12, 12, 18), 1.4)

    im = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA')

    # fedora: aba larga, copa com vinco, faixa bordo
    e = escala
    def desenhar(d, s):
        def P(pontos):
            return [(float(x * s), float(y * s)) for x, y in
                    rotacionar(pontos, centro, angulo)]
        # aba
        aba = [(centro[0] + dx, centro[1] + dy) for dx, dy in
               [(-58*e, 2*e), (-44*e, -7*e), (30*e, -9*e), (62*e, 0),
                (56*e, 8*e), (18*e, 12*e), (-38*e, 11*e)]]
        d.polygon(P(aba), fill=(30, 30, 40, 255),
                  outline=(8, 8, 12, 255), width=max(2, int(3*s*e)))
        # copa
        copa = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                [(-34*e, -4*e), (-30*e, -34*e), (-14*e, -42*e),
                 (4*e, -36*e), (22*e, -42*e), (34*e, -32*e),
                 (36*e, -4*e)]]
        d.polygon(P(copa), fill=(46, 46, 60, 255),
                  outline=(8, 8, 12, 255), width=max(2, int(3*s*e)))
        # sombra/luz da copa em bandas
        sombra = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                  [(-34*e, -4*e), (-30*e, -34*e), (-16*e, -40*e),
                   (-12*e, -4*e)]]
        d.polygon(P(sombra), fill=(28, 28, 38, 255))
        luz = [(centro[0] + dx, centro[1] + dy) for dx, dy in
               [(14*e, -38*e), (24*e, -40*e), (34*e, -30*e),
                (35*e, -12*e), (20*e, -12*e)]]
        d.polygon(P(luz), fill=(72, 72, 92, 255))
        # vinco
        vinco = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                 [(-14*e, -42*e), (4*e, -35*e), (22*e, -42*e),
                  (10*e, -30*e), (-6*e, -30*e)]]
        d.polygon(P(vinco), fill=(34, 34, 46, 255))
        # faixa bordo
        faixa_pts = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                     [(-35*e, -13*e), (37*e, -13*e), (36*e, -3*e),
                      (-34*e, -3*e)]]
        d.polygon(P(faixa_pts), fill=(92, 22, 34, 255),
                  outline=(30, 8, 14, 255), width=max(1, int(2*s*e)))
        # frente da aba por cima da faixa
        frente = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                  [(-58*e, 2*e), (62*e, 0), (56*e, 8*e),
                   (18*e, 12*e), (-38*e, 11*e)]]
        d.polygon(P(frente), fill=(36, 36, 48, 255),
                  outline=(8, 8, 12, 255), width=max(2, int(3*s*e)))
        brilho = [(centro[0] + dx, centro[1] + dy) for dx, dy in
                  [(8*e, 1*e), (52*e, 0), (48*e, 5*e), (14*e, 6*e)]]
        d.polygon(P(brilho), fill=(58, 58, 76, 255))
    return sobrepor(im, desenhar)


# ---------- Mushi: tatuador vermelho/preto ----------

def mushi(im, pose):
    arr = np.array(im).astype(float)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    vermelho = ((a > 150) & (r > 70) & (g < 82) &
                (r > g + 68) & (r > b + 35))
    torso = maior_componente(vermelho, 250)
    # mangas: componentes vermelhos encostados no torso
    perto = ndimage.binary_dilation(torso, iterations=10)
    tx0, tx1 = np.where(torso)[1].min(), np.where(torso)[1].max()
    for _, comp, bbox in componentes(vermelho, 120):
        if (comp & perto).any() or (bbox[1] < 0.66 * arr.shape[0] and
                                    bbox[0] < tx1 and bbox[2] > tx0):
            torso |= comp
    torso = ndimage.binary_fill_holes(torso) & (a > 120)
    if not torso.any():
        return im
    ys, xs = np.where(torso)
    cabeca = (xs.mean(), ys.min() - 30) if pose != 'cair' else \
        (xs.min() - 30, ys.mean())
    t, s, meia, centro, u, v, _ = eixo_torso(torso, cabeca)

    # camisa vermelha com bandas duras + laterais pretas
    recolorir(arr, torso, (176, 34, 38), bandas=6, escuro=0.58, claro=1.12)
    laterais = torso & (np.abs(s) > 0.82 * meia) & (t > 0.10)
    recolorir(arr, laterais, (24, 22, 28), bandas=4, escuro=0.6, claro=1.5)
    # gola preta so na borda do pescoco
    gola = torso & (t < 0.035) & (np.abs(s) < 0.42 * meia)
    recolorir(arr, gola, (20, 18, 24), bandas=3, escuro=0.7, claro=1.4)
    contorno(arr, torso, (24, 8, 12), 1.8)

    # avental preto discreto: painel central + alças + bolso
    avental = torso & (t > 0.34) & (t < 0.99) & \
        (np.abs(s) < meia * (0.30 + 0.22 * t))
    recolorir(arr, avental, (30, 29, 36), bandas=5, escuro=0.55, claro=1.45)
    alca = torso & (t >= 0.04) & (t < 0.36) & \
        (np.abs(np.abs(s) - 0.30 * meia) < 0.035 * meia)
    recolorir(arr, alca, (22, 21, 27), bandas=3, escuro=0.7, claro=1.4)
    # costura vermelha do avental (linha firme, nao rabisco)
    borda_av = avental & (ndimage.distance_transform_edt(avental) <= 2.2)
    recolorir(arr, borda_av, (120, 28, 32), bandas=2, escuro=0.8, claro=1.05)
    im = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA')

    # bolso + flash de tatuagem (rosa simples) no peito do avental
    def ponto(tt, ss):
        proj = (tt * (np.where(torso)[0].max() - np.where(torso)[0].min())
                if pose != 'cair' else
                tt * (np.where(torso)[1].max() - np.where(torso)[1].min()))
        base = centro + u * (proj - 0.5 * np.linalg.norm(
            [np.where(torso)[1].max() - np.where(torso)[1].min(),
             np.where(torso)[0].max() - np.where(torso)[0].min()]) * 0)
        return base
    # centro do avental em t=0.42: media dos pixels da faixa
    faixa = avental & (t > 0.44) & (t < 0.56)
    if faixa.any():
        fy, fx = np.where(faixa)
        cx, cy = fx.mean(), fy.mean()
        esc = np.clip(meia / 62.0, 0.45, 1.1)
        def desenhar(d, s_):
            # bolso
            d.rounded_rectangle(
                [(cx - 17*esc)*s_, (cy + 24*esc)*s_,
                 (cx + 17*esc)*s_, (cy + 46*esc)*s_],
                radius=5*esc*s_, fill=(24, 23, 30, 255),
                outline=(190, 40, 44, 255), width=max(1, int(2*s_*esc)))
            d.line([(cx - 17*esc)*s_, (cy + 32*esc)*s_,
                    (cx + 17*esc)*s_, (cy + 32*esc)*s_],
                   fill=(190, 40, 44, 255), width=max(1, int(2*s_*esc)))
            # caneta/agulha no bolso
            d.line([(cx + 12*esc)*s_, (cy + 24*esc)*s_,
                    (cx + 17*esc)*s_, (cy + 40*esc)*s_],
                   fill=(220, 220, 228, 255), width=max(1, int(3*s_*esc)))
            # flash: rosa vermelha simples com folha verde
            d.ellipse([(cx - 10*esc)*s_, (cy - 13*esc)*s_,
                       (cx + 10*esc)*s_, (cy + 7*esc)*s_],
                      fill=(196, 36, 44, 255),
                      outline=(20, 10, 14, 255),
                      width=max(1, int(2*s_*esc)))
            d.ellipse([(cx - 5*esc)*s_, (cy - 8*esc)*s_,
                       (cx + 5*esc)*s_, (cy + 2*esc)*s_],
                      fill=(226, 84, 88, 255))
            d.polygon([((cx + 8*esc)*s_, (cy + 8*esc)*s_),
                       ((cx + 24*esc)*s_, (cy + 2*esc)*s_),
                       ((cx + 14*esc)*s_, (cy + 16*esc)*s_)],
                      fill=(46, 120, 66, 255),
                      outline=(16, 40, 24, 255))
        im = sobrepor(im, desenhar, clip=ndimage.binary_dilation(
            torso, iterations=3))

    arr = np.array(im).astype(float)
    # manga de tatuagem no antebraco (tinta escura + vermelho/cinza),
    # mao distal preservada
    pele = pele_mask(arr)
    sementes = ndimage.binary_dilation(torso, iterations=3) & pele & \
        (t < 0.52)
    geo = distancia_geodesica(pele, sementes, 160)
    tatuagem = np.zeros_like(pele)
    for _, comp, bbox in componentes(pele, 250):
        if not (comp & sementes).any() or bbox[1] < 0.20 * arr.shape[0]:
            continue
        maximo = geo[comp].max()
        if maximo < 52:
            continue
        # faixa de tatuagem no braco + antebraco so em braco longo
        regiao = comp & (geo > 7) & (geo < 30)
        if maximo > 105:
            regiao |= comp & (geo > 42) & (geo < maximo - 40)
        tatuagem |= regiao
    if tatuagem.any():
        recolorir(arr, tatuagem, (42, 40, 48), bandas=5,
                  escuro=0.55, claro=1.5)
        # motivos limpos: faixas vermelhas/cinza a cada trecho
        yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
        faixa_v = tatuagem & ((geo // 16) % 3 == 0)
        recolorir(arr, faixa_v, (150, 36, 42), bandas=3,
                  escuro=0.6, claro=1.15)
        faixa_c = tatuagem & ((geo // 16) % 3 == 1) & \
            (((xx + yy) // 9) % 2 == 0)
        recolorir(arr, faixa_c, (128, 132, 140), bandas=3,
                  escuro=0.6, claro=1.1)
        contorno(arr, tatuagem, (16, 14, 20), 1.4)

    # fios grisalhos no cabelo ondulado (topo da cabeca)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    escuro = ((a > 150) & (r < 85) & (g < 80) & (b < 85) &
              ((arr[:, :, :3].max(2) - arr[:, :, :3].min(2)) < 48))
    if pose == 'cair':
        regiao = np.zeros_like(escuro); regiao[:, :62] = True
    elif pose in ('hit', 'hit2'):
        regiao = np.zeros_like(escuro); regiao[:95, :130] = True
    else:
        regiao = np.zeros_like(escuro)
        regiao[:int(0.17 * arr.shape[0]), :] = True
    cabelo = escuro & regiao
    cabelo = maior_componente(cabelo, 120)
    if cabelo.any():
        ys, xs = np.where(cabelo)
        yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
        # mechas diagonais firmes, so na parte alta do cabelo
        alto = (yy < ys.min() + 30) & \
            (xx < xs.min() + 0.58 * (xs.max() - xs.min() + 1)) & \
            (arr[:, :, :3].mean(2) < 62)
        if pose == 'cair':
            alto = xx < xs.min() + 0.62 * (xs.max() - xs.min() + 1)
        mechas = cabelo & alto & (((xx + 2 * yy) // 13) % 7 == 0)
        recolorir(arr, mechas, (124, 128, 134), bandas=3,
                  escuro=0.62, claro=1.08)
    return Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA')


# ---------- Nuscas: casaco + touca ----------

ANGULO_NUSCAS = {'cair': -80, 'cair2': -38, 'hit': -34, 'hit2': -24,
                 'bloquear': -8, 'levantar': -10}


def nuscas(im, pose):
    arr = np.array(im).astype(float)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    # camiseta oliva da paleta: r ~= g, b bem menor (janela de
    # erro e verde vivo g >> r, pele e r >> g: os dois fora)
    verde = ((a > 150) & (g > 80) & (np.abs(r - g) < 22) &
             (g > b + 16) & (r < 175))
    torso = maior_componente(verde, 250)
    perto = ndimage.binary_dilation(torso, iterations=10)
    tx1 = np.where(torso)[1].max()
    tx0 = np.where(torso)[1].min()
    for _, comp, bbox in componentes(verde, 120):
        # janela de erro do especial fica fora (componente a direita)
        if bbox[0] < tx1 + 18 and ((comp & perto).any() or
                                   (bbox[1] < 0.66 * arr.shape[0] and
                                    bbox[2] > tx0)):
            torso |= comp
    oliva = ((a > 150) & (g > 55) & (np.abs(r - g) < 22) &
             (g > b + 16) & (r < 175))
    yy_oliva = np.arange(arr.shape[0])[:, None]
    torso |= oliva & (yy_oliva < 0.56 * arr.shape[0]) & \
        ndimage.binary_dilation(torso, iterations=14)
    torso = ndimage.binary_fill_holes(torso) & (a > 120)
    if not torso.any():
        return im
    ys, xs = np.where(torso)
    cabeca = (xs.mean(), ys.min() - 30) if pose != 'cair' else \
        (xs.min() - 30, ys.mean())
    t, s, meia, centro, u, v, _ = eixo_torso(torso, cabeca)

    # casaco grafite azulado (distinto da camiseta verde) em bandas
    recolorir(arr, torso, (42, 50, 60), bandas=6, escuro=0.66, claro=1.14)
    # camiseta verde aparecendo na abertura central
    abertura = torso & (t > 0.06) & (t < 0.38) & \
        (np.abs(s) < meia * (0.20 - 0.34 * t))
    recolorir(arr, abertura, (86, 116, 66), bandas=5, escuro=0.5, claro=1.25)
    # lapelas/gola do casaco
    lapela = torso & (t < 0.30) & \
        (np.abs(np.abs(s) - meia * (0.16 + 0.34 * t)) < 0.13 * meia)
    recolorir(arr, lapela, (28, 34, 42), bandas=4, escuro=0.65, claro=1.5)
    gola = torso & (t < 0.07)
    recolorir(arr, gola, (24, 30, 38), bandas=3, escuro=0.7, claro=1.4)
    # ziper/botoes laterais da abertura
    fecho = torso & (t > 0.34) & (np.abs(s) < 2.4)
    recolorir(arr, fecho, (150, 154, 148), bandas=2, escuro=0.75, claro=1.05)
    # bolsos do casaco
    bolso = torso & (t > 0.68) & (t < 0.90) & \
        (np.abs(np.abs(s) - 0.55 * meia) < 0.20 * meia)
    recolorir(arr, bolso, (34, 41, 50), bandas=4, escuro=0.6, claro=1.35)
    borda_bolso = bolso & (ndimage.distance_transform_edt(bolso) <= 2.0)
    recolorir(arr, borda_bolso, (18, 20, 18), bandas=2, escuro=0.8, claro=1.1)
    contorno(arr, torso, (14, 16, 14), 1.8)

    # barra do casaco: so a borda inferior do proprio torso
    barra = torso & (t > 0.94)
    recolorir(arr, barra, (30, 38, 48), bandas=4, escuro=0.6, claro=1.25)

    # manga do casaco ate perto do punho, mao preservada
    pele = pele_mask(arr)
    sementes = ndimage.binary_dilation(torso, iterations=3) & pele
    geo = distancia_geodesica(pele, sementes, 180)
    manga = np.zeros_like(pele)
    punho = np.zeros_like(pele)
    for _, comp, bbox in componentes(pele, 250):
        if not (comp & sementes).any() or bbox[1] < 0.20 * arr.shape[0]:
            continue
        maximo = geo[comp].max()
        if maximo < 42:
            continue
        manga |= comp & (geo <= maximo - 31)
        punho |= comp & (geo > maximo - 31) & (geo <= maximo - 24)
    recolorir(arr, manga, (42, 50, 60), bandas=6, escuro=0.66, claro=1.14)
    recolorir(arr, punho, (26, 32, 40), bandas=3, escuro=0.7, claro=1.4)
    contorno(arr, manga, (14, 16, 14), 1.6)

    im = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA')

    # touca canelada sobre o cabelo (rosto/barba livres)
    pele = pele_mask(np.array(im).astype(float))
    candidatos = []
    for tam, comp, (x0, y0, x1, y1) in componentes(pele, 180):
        if y0 < 0.20 * im.height and 18 <= x1 - x0 <= 85 and \
                22 <= y1 - y0 <= 75:
            candidatos.append((tam, x0, y0, x1, y1))
    if pose == 'cair':
        centro_t = np.array([24.0, 34.0]); largura = 54.0
    elif pose == 'bloquear':
        centro_t = np.array([102.0, 14.0]); largura = 54.0
    elif pose == 'bloquear2':
        centro_t = np.array([152.0, 22.0]); largura = 66.0
    elif candidatos:
        _, x0, y0, x1, y1 = max(candidatos)
        escala = np.clip((x1 - x0) / 34.0, 0.45, 1.15)
        largura = 70 * escala
        centro_t = np.array([x0 - 6 * escala, y0 + 3 * escala])
    else:
        return im
    angulo = ANGULO_NUSCAS.get(pose, -5)
    e = largura / 78.0

    def desenhar(d, s_):
        def P(pontos):
            return [(float(x * s_), float(y * s_)) for x, y in
                    rotacionar(pontos, centro_t, angulo)]
        # copa da touca
        copa = [(centro_t[0] + dx, centro_t[1] + dy) for dx, dy in
                [(-39*e, 4*e), (-38*e, -20*e), (-24*e, -38*e),
                 (0, -44*e), (26*e, -38*e), (39*e, -18*e), (39*e, 4*e)]]
        d.polygon(P(copa), fill=(44, 52, 46, 255),
                  outline=(12, 15, 13, 255), width=max(2, int(3*s_*e)))
        sombra = [(centro_t[0] + dx, centro_t[1] + dy) for dx, dy in
                  [(-39*e, 4*e), (-38*e, -20*e), (-24*e, -38*e),
                   (-14*e, -40*e), (-16*e, 4*e)]]
        d.polygon(P(sombra), fill=(30, 37, 32, 255))
        luz = [(centro_t[0] + dx, centro_t[1] + dy) for dx, dy in
               [(12*e, -42*e), (26*e, -38*e), (39*e, -18*e),
                (39*e, -2*e), (22*e, -2*e)]]
        d.polygon(P(luz), fill=(66, 78, 68, 255))
        # canelado da copa (linhas firmes)
        for dx in range(-30, 34, 10):
            linha = [(centro_t[0] + dx*e, centro_t[1] - 34*e),
                     (centro_t[0] + dx*e, centro_t[1] - 8*e)]
            d.line(P(linha), fill=(26, 32, 28, 160),
                   width=max(1, int(2*s_*e)))
        # barra dobrada canelada
        barra_pts = [(centro_t[0] + dx, centro_t[1] + dy) for dx, dy in
                     [(-41*e, -6*e), (41*e, -6*e), (41*e, 10*e),
                      (-41*e, 10*e)]]
        d.polygon(P(barra_pts), fill=(36, 44, 38, 255),
                  outline=(12, 15, 13, 255), width=max(2, int(3*s_*e)))
        for dx in range(-36, 40, 8):
            linha = [(centro_t[0] + dx*e, centro_t[1] - 5*e),
                     (centro_t[0] + dx*e, centro_t[1] + 9*e)]
            d.line(P(linha), fill=(20, 26, 22, 200),
                   width=max(1, int(2*s_*e)))
        # etiqueta verde discreta
        etiqueta = [(centro_t[0] + dx, centro_t[1] + dy) for dx, dy in
                    [(18*e, -3*e), (34*e, -3*e), (34*e, 7*e),
                     (18*e, 7*e)]]
        d.polygon(P(etiqueta), fill=(74, 140, 82, 255),
                  outline=(16, 34, 20, 255), width=max(1, int(2*s_*e)))
    return sobrepor(im, desenhar)


# ---------- Piu: acabamento detalhado azul + bone ----------

def piu(im, pose):
    arr = np.array(im).astype(float)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    azul = (a > 150) & (b > r + 28) & (b > g + 8) & (b > 65)
    # camisa: azul vivo; jeans: azul mais escuro; bone: topo
    camisa = maior_componente(azul & (b > 130), 250)
    perto = ndimage.binary_dilation(camisa, iterations=8)
    for _, comp, _ in componentes(azul & (b > 130), 100):
        if (comp & perto).any():
            camisa |= comp
    camisa = ndimage.binary_fill_holes(camisa) & (a > 120)
    jeans = azul & ~camisa & (b <= 185)
    # fora bone/tenis: jeans e o componente azul grande de baixo
    comps_jeans = [c for c in componentes(jeans, 200)
                   if c[2][3] > 0.45 * arr.shape[0]]
    jeans = np.zeros_like(azul)
    for _, comp, _ in comps_jeans[:3]:
        jeans |= comp

    if camisa.any():
        ys, xs = np.where(camisa)
        cabeca = (xs.mean(), ys.min() - 30) if pose != 'cair' else \
            (xs.min() - 30, ys.mean())
        t, s, meia, centro, u, v, _ = eixo_torso(camisa, cabeca)
        # azul profundo com bandas duras (menos chapado)
        recolorir(arr, camisa, (32, 86, 190), bandas=6,
                  escuro=0.55, claro=1.16)
        # sombra lateral + luz no peito
        sombra = camisa & (s < -0.45 * meia)
        recolorir(arr, sombra, (20, 58, 150), bandas=4,
                  escuro=0.55, claro=1.2)
        luz = camisa & (t > 0.12) & (t < 0.45) & (s > 0.10 * meia) & \
            (s < 0.55 * meia)
        recolorir(arr, luz, (62, 128, 232), bandas=4,
                  escuro=0.75, claro=1.12)
        # gola e punhos da manga em azul-marinho com filete branco
        gola = camisa & (t < 0.08)
        recolorir(arr, gola, (16, 42, 104), bandas=3, escuro=0.7, claro=1.35)
        filete = camisa & (t >= 0.08) & (t < 0.10) & \
            (np.abs(s) < 0.30 * meia)
        recolorir(arr, filete, (210, 224, 244), bandas=2,
                  escuro=0.85, claro=1.0)
        # costuras laterais tracejadas (firmes)
        yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
        costura = camisa & (np.abs(np.abs(s) - 0.80 * meia) < 1.6) & \
            (t > 0.18) & (t < 0.92)
        recolorir(arr, costura, (120, 168, 232), bandas=2,
                  escuro=0.85, claro=1.0)
        # bolso no peito
        bolso = camisa & (t > 0.30) & (t < 0.52) & \
            (s > 0.18 * meia) & (s < 0.58 * meia)
        recolorir(arr, bolso, (24, 70, 172), bandas=4,
                  escuro=0.6, claro=1.2)
        borda_bolso = bolso & (ndimage.distance_transform_edt(bolso) <= 2.0)
        recolorir(arr, borda_bolso, (14, 38, 96), bandas=2,
                  escuro=0.85, claro=1.1)
        contorno(arr, camisa, (10, 26, 66), 1.9)

    if jeans.any():
        recolorir(arr, jeans, (38, 76, 128), bandas=7,
                  escuro=0.42, claro=1.3)
        pass  # jeans: so bandas + contorno, sem linha solta
        contorno(arr, jeans, (14, 30, 58), 1.7)

    # bone: painel branco sombreado + aba azul-marinho + costuras
    if pose == 'cair':
        regiao = np.zeros_like(azul); regiao[:, :80] = True
    else:
        regiao = np.zeros_like(azul)
        regiao[:int(0.20 * arr.shape[0]), :] = True
    bone_azul = azul & regiao
    branco = ((a > 150) & (r > 185) & (g > 185) & (b > 175) & regiao)
    bone = ndimage.binary_closing(bone_azul | branco, iterations=2)
    bone = maior_componente(bone, 80)
    if bone.any():
        recolorir(arr, bone & branco, (226, 232, 240), bandas=5,
                  escuro=0.58, claro=1.04)
        recolorir(arr, bone & bone_azul, (24, 64, 156), bandas=5,
                  escuro=0.5, claro=1.3)
        # paineis do bone: linhas firmes a partir do topo
        ys, xs = np.where(bone)
        yy, xx = np.mgrid[0:arr.shape[0], 0:arr.shape[1]]
        painel = bone & (np.abs(xx - xs.mean()) < 2.0)
        recolorir(arr, painel, (120, 138, 164), bandas=2,
                  escuro=0.85, claro=1.05)
        contorno(arr, bone, (12, 28, 64), 1.8)

    # pele dos bracos com contraste em bandas (rosto intacto)
    pele = pele_mask(arr)
    if camisa.any():
        sementes = ndimage.binary_dilation(camisa, iterations=3) & pele
        geo = distancia_geodesica(pele, sementes, 180)
        bracos = pele & (geo < 9000)
        lum = arr[:, :, :3].mean(2)
        if bracos.any():
            lo, hi = np.percentile(lum[bracos], [10, 90])
            tt = np.clip((lum - lo) / max(1.0, hi - lo), 0, 1)
            tt = np.floor(tt * 6) / 5
            fator = 0.82 + 0.30 * tt
            for c in range(3):
                arr[:, :, c] = np.where(bracos, arr[:, :, c] * fator,
                                        arr[:, :, c])
    im = Image.fromarray(np.clip(arr, 0, 255).astype('uint8'), 'RGBA')

    # corrente dourada discreta de produtor (arco firme no peito)
    if camisa.any() and pose not in ('cair', 'cair2', 'bloquear2'):
        faixa = camisa & (t > 0.10) & (t < 0.34) & (np.abs(s) < 0.22 * meia)
        if faixa.any():
            fy, fx = np.where(faixa)
            cx, cy = fx.mean(), fy.mean()
            esc = np.clip(meia / 58.0, 0.45, 1.1)
            def desenhar(d, s_):
                d.arc([(cx - 21*esc)*s_, (cy - 20*esc)*s_,
                       (cx + 21*esc)*s_, (cy + 26*esc)*s_],
                      start=18, end=162, fill=(232, 184, 72, 255),
                      width=max(1, int(3*s_*esc)))
                d.ellipse([(cx - 5*esc)*s_, (cy + 20*esc)*s_,
                           (cx + 5*esc)*s_, (cy + 32*esc)*s_],
                          fill=(240, 196, 84, 255),
                          outline=(120, 84, 20, 255),
                          width=max(1, int(2*s_*esc)))
            im = sobrepor(im, desenhar, clip=ndimage.binary_dilation(
                camisa, iterations=2))
    return im


FUNCOES = {'alex': alex, 'mushi': mushi, 'nuscas': nuscas, 'piu': piu}


def carregar_originais():
    """Backup reversivel dos 900 atuais; depois le sempre dele."""
    if not os.path.exists(BACKUP):
        n = 0
        with zipfile.ZipFile(BACKUP, 'w', zipfile.ZIP_DEFLATED) as z:
            for raiz, _, nomes in os.walk(SPRITES):
                for nome in sorted(nomes):
                    if nome.endswith('.png'):
                        caminho = os.path.join(raiz, nome)
                        z.write(caminho, os.path.relpath(caminho, ASSETS))
                        n += 1
        print(f'backup: {BACKUP} ({n} sprites)')
    with zipfile.ZipFile(BACKUP) as z:
        return {nome: z.read(nome) for nome in z.namelist()}


def main():
    dry = '--dry-run' in sys.argv
    originais = carregar_originais()
    destino_preview = '/tmp/roupa-unica-preview'
    total = 0
    for personagem in ALTERADOS:
        nomes = sorted(n for n in originais
                       if n.startswith(f'sprites/{personagem}/skin1/'))
        for nome in nomes:
            pose = os.path.basename(nome)[:-4]
            original = Image.open(io.BytesIO(originais[nome])) \
                .convert('RGBA')
            novo = FUNCOES[personagem](original, pose)
            assert novo.size == original.size, (nome, novo.size)
            if dry:
                caminho = os.path.join(destino_preview, nome)
            else:
                caminho = os.path.join(ASSETS, nome)
            os.makedirs(os.path.dirname(caminho), exist_ok=True)
            novo.save(caminho)
            total += 1
        print(f'{personagem}: {len(nomes)} poses')
    print(f'{total} sprites alterados (skin1)')
    if dry:
        print(f'previa em {destino_preview}')
        return
    # uma roupa so: apaga skin2..skin5 dos assets
    apagadas = 0
    for personagem in PERSONAGENS:
        for skin in range(2, 6):
            pasta = os.path.join(SPRITES, personagem, f'skin{skin}')
            if os.path.isdir(pasta):
                apagadas += len([n for n in os.listdir(pasta)
                                 if n.endswith('.png')])
                shutil.rmtree(pasta)
    print(f'skins extras apagadas dos assets: {apagadas} PNGs '
          f'(backup em {os.path.basename(BACKUP)})')
    # reempacota so a skin1: 6 personagens x 30 poses = 180
    n = 0
    with zipfile.ZipFile(SPRITES_ZIP, 'w', zipfile.ZIP_DEFLATED) as z:
        for raiz, _, nomes in os.walk(SPRITES):
            for nome in sorted(nomes):
                if nome.endswith('.png'):
                    caminho = os.path.join(raiz, nome)
                    z.write(caminho, os.path.relpath(caminho, ASSETS))
                    n += 1
    print(f'sprites.zip reempacotado: {n} PNGs (skin1)')


if __name__ == '__main__':
    main()
