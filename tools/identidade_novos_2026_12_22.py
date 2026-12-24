#!/usr/bin/env python3
"""Identidade visual propria dos 5 novos (Guigo 2026-12-22):
estavam parecidos com os originais (Joao~Nuscas, Jonathan~Mushi,
Rafael~Alex, Gil~Piu, PV~Batuta). Paleta/roupa/padrao/acessorio
proprios a partir de docs/novos-lutadores-2026-12-20.md, SEM
inventar rosto (rosto pixelado/provisorio continua igual):
- JOAO SEQUELA, O AGENTE SECO: flanela xadrez vermelha/preta
  (grunge), calca grafite, fone de ouvido de tecnico/gamer,
  cracha no peito.
- JONATHAN COUTINHO, O TANQUE TRABALHADOR: capacete amarelo de
  obra, colete refletivo amarelo com faixas prata, jeans escuro.
- RAFAEL NAZARIO, O MAGRAO CHATO: bandana amarela, camisa
  listrada roxo/preto, cachecol longo listrado voando atras.
- GIL MARVILA (PROVISORIO): gorro listrado preto/verde-limao,
  roupa preta com detalhes lima, faixa no braco.
- PV / PAULO VITOR (PROVISORIO): faixa de testa vermelha,
  regata branca com faixa vermelha, shorts preto, tenis claro.
Backup: tools/sprites-novos-antes-identidade-2026-12-22.zip
"""
import colorsys
import os
import numpy as np
from PIL import Image, ImageDraw

BASE = os.path.join(os.path.dirname(__file__), "..",
                    "app/src/main/assets/sprites")


def hsv(a):
    rgb = a[..., :3].astype(float) / 255.0
    mx = rgb.max(axis=2); mn = rgb.min(axis=2)
    d = mx - mn
    h = np.zeros_like(mx)
    m = d > 1e-6
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    idx = m & (mx == r); h[idx] = ((g - b)[idx] / d[idx]) % 6
    idx = m & (mx == g); h[idx] = (b - r)[idx] / d[idx] + 2
    idx = m & (mx == b); h[idx] = (r - g)[idx] / d[idx] + 4
    h = h * 60
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    return h, s, mx


def set_hsv(a, mask, hue=None, sat=None, val=None):
    """Recolore mantendo sombreado: hue/sat novos, val escalado."""
    h, s, v = hsv(a)
    if hue is not None: h = np.where(mask, hue, h)
    if sat is not None: s = np.where(mask, sat, s)
    if val is not None: v = np.where(mask, np.clip(v * val, 0, 1), v)
    # hsv->rgb vetorizado
    c = v * s; x = c * (1 - np.abs((h / 60) % 2 - 1)); m0 = v - c
    z = np.zeros_like(h)
    conds = [(h < 60, (c, x, z)), (h < 120, (x, c, z)),
              (h < 180, (z, c, x)), (h < 240, (z, x, c)),
              (h < 300, (x, z, c)), (h >= 300, (c, z, x))]
    rgb = np.stack([np.select([k for k, _ in conds],
                               [t[i] for _, t in conds])
                    for i in range(3)], axis=2) + m0[..., None]
    out = a.copy()
    out[..., :3] = np.where(mask[..., None],
                            np.clip(rgb * 255, 0, 255),
                            a[..., :3]).astype(np.uint8)
    return out


def pele(a):
    r, g, b = [a[..., i].astype(int) for i in range(3)]
    return (a[..., 3] > 128) & (r > 100) & (r > g + 14) & \
        (g > b + 4) & (r - b > 32)


def cabeca(a):
    """Centro/largura da cabeca: cluster alfa nas linhas do topo.
    None em pose deitada/girando (cair/esquiva) -- sem acessorio
    flutuando."""
    al = a[..., 3] > 128
    ys, xs = np.where(al)
    if len(ys) == 0: return None
    top, bot = ys.min(), ys.max()
    if bot - top < 240: return None
    faixa = al[top:top + int((bot - top) * 0.20)]
    fy, fx = np.where(faixa)
    if len(fx) < 200: return None
    # cluster principal: mediana + percentis robustos
    cx = float(np.median(fx))
    perto = fx[np.abs(fx - cx) < 90]
    if len(perto) < 150: return None
    x0, x1 = np.percentile(perto, 4), np.percentile(perto, 96)
    return cx, float(top), float(x1 - x0), float(bot - top)


def torso(a):
    al = a[..., 3] > 128
    ys, xs = np.where(al)
    top, bot = ys.min(), ys.max()
    y0 = top + (bot - top) * 0.30; y1 = top + (bot - top) * 0.55
    m = al.copy(); m[:int(y0)] = False; m[int(y1):] = False
    yy, xx = np.where(m & ~pele(a))
    if len(xx) < 200: return None
    return float(np.median(xx)), float(np.median(yy)), bot - top


def desenho(a):
    im = Image.fromarray(a)
    return im, ImageDraw.Draw(im, "RGBA")


def joao(a, pose):
    h, s, v = hsv(a); al = a[..., 3] > 128; sk = pele(a)
    # calca teal -> grafite azulado escuro
    teal = al & ~sk & (h > 150) & (h < 205) & (s > 0.25)
    a = set_hsv(a, teal, hue=222, sat=0.32, val=0.62)
    # camisa oliva -> flanela xadrez vermelho escuro/preto
    oliva = al & ~sk & (h > 32) & (h < 115) & (s > 0.14) & (v > 0.12)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    xadrez = ((xx // 16) + (yy // 16)) % 2 == 0
    a = set_hsv(a, oliva & xadrez, hue=355, sat=0.62, val=0.85)
    a = set_hsv(a, oliva & ~xadrez, hue=350, sat=0.35, val=0.38)
    cab = cabeca(a)
    if cab:
        cx, top, larg, alt = cab
        im, d = desenho(a)
        r = min(46.0, max(26.0, larg * 0.46))
        # fone de ouvido: arco sobre o cabelo + conchas laterais
        d.arc([cx - r, top - 4, cx + r, top + r * 1.55],
              180, 360, fill=(18, 20, 28, 255), width=9)
        d.arc([cx - r, top - 4, cx + r, top + r * 1.55],
              195, 345, fill=(45, 212, 191, 255), width=3)
        for lado in (-1, 1):
            ex = cx + lado * r
            d.rounded_rectangle([ex - 11, top + r * 0.62,
                                 ex + 11, top + r * 1.18], 8,
                                fill=(18, 20, 28, 255),
                                outline=(45, 212, 191, 255), width=3)
        a = np.asarray(im)
    tor = torso(a)
    if tor and cab:
        tx, ty, alt = tor
        im, d = desenho(a)
        # cracha de tecnico no peito (cartao branco + faixa teal)
        d.rounded_rectangle([tx + 6, ty - 6, tx + 34, ty + 30], 4,
                            fill=(240, 244, 248, 255),
                            outline=(20, 24, 32, 255), width=3)
        d.rectangle([tx + 6, ty - 6, tx + 34, ty + 4],
                    fill=(45, 212, 191, 255))
        d.line([tx + 12, ty + 14, tx + 28, ty + 14],
               fill=(60, 70, 84, 255), width=3)
        d.line([tx + 12, ty + 21, tx + 24, ty + 21],
               fill=(60, 70, 84, 255), width=3)
        a = np.asarray(im)
    return a


def jonathan(a, pose):
    h, s, v = hsv(a); al = a[..., 3] > 128; sk = pele(a)
    # camisa laranja -> colete refletivo amarelo (faixas prata)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    # camisa laranja tem tom de pele: mascara pela faixa do
    # tronco + saturacao alta, fora da cabeca
    laranja = al & (h > 12) & (h < 48) & (s > 0.55) & (v > 0.35) & \
        (yy > a.shape[0] * 0.20) & (yy < a.shape[0] * 0.62)
    faixa = (yy % 64) < 13
    a = set_hsv(a, laranja & ~faixa, hue=52, sat=0.92, val=1.12)
    a = set_hsv(a, laranja & faixa, hue=210, sat=0.08, val=1.55)
    # calca marrom -> jeans azul escuro
    marrom = al & ~sk & (h > 8) & (h < 45) & (s > 0.25) & (v <= 0.42)
    a = set_hsv(a, marrom, hue=218, sat=0.45, val=0.95)
    cab = cabeca(a)
    if cab:
        cx, top, larg, alt = cab
        im, d = desenho(a)
        r = min(50.0, max(30.0, larg * 0.52))
        # JHONATAN BEAT BOX: bone preto virado pra tras com
        # aba laranja + fone no pescoco (trabalhador do beat)
        d.pieslice([cx - r, top - 8, cx + r, top + r * 1.2],
                   180, 360, fill=(22, 22, 30, 255),
                   outline=(249, 115, 22, 255), width=3)
        d.rounded_rectangle([cx - r - 34, top + r * 0.42,
                             cx - r + 16, top + r * 0.42 + 12], 6,
                            fill=(249, 115, 22, 255),
                            outline=(154, 52, 18, 255), width=3)
        d.arc([cx - r * 0.72, top + alt * 0.20,
               cx + r * 0.78, top + alt * 0.34],
              15, 165, fill=(22, 22, 30, 255), width=8)
        for lado in (-1, 1):
            ex = cx + lado * r * 0.68
            d.rounded_rectangle(
                [ex - 10, top + alt * 0.24, ex + 10,
                 top + alt * 0.24 + 24], 7,
                fill=(249, 115, 22, 255),
                outline=(22, 22, 30, 255), width=3)
        a = np.asarray(im)
    return a


def rafael(a, pose):
    h, s, v = hsv(a); al = a[..., 3] > 128; sk = pele(a)
    roxo = al & ~sk & (h > 255) & (h < 320) & (s > 0.3)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    # bandana (topo) roxa -> amarela
    cab0 = cabeca(a)
    if cab0:
        cx0, top0, larg0, alt0 = cab0
        regiao = (np.abs(xx - cx0) < larg0 * 0.85) & \
            (yy < top0 + alt0 * 0.26)
    else:
        regiao = np.zeros_like(roxo)
    bandana = roxo & regiao
    a = set_hsv(a, bandana, hue=48, sat=0.95, val=1.25)
    # camisa roxa -> listras roxo/preto; calca roxa -> preta
    resto = roxo & ~bandana
    camisa = resto & (yy > a.shape[0] * 0.18) & \
        (yy < a.shape[0] * 0.58)
    listra = (yy % 40) < 13
    a = set_hsv(a, camisa & listra, hue=285, sat=0.30, val=0.42)
    a = set_hsv(a, camisa & ~listra, hue=288, sat=0.72, val=0.92)
    a = set_hsv(a, resto & (yy >= a.shape[0] * 0.58),
                hue=272, sat=0.42, val=0.52)
    cab = cabeca(a)
    if cab:
        cx, top, larg, alt = cab
        im, d = desenho(a)
        # cachecol longo listrado voando pra tras (silhueta dele)
        y0 = top + alt * 0.24
        pts = [(cx - larg * 0.30, y0),
               (cx - larg * 0.30 - 62, y0 + 10),
               (cx - larg * 0.30 - 104, y0 + 30),
               (cx - larg * 0.30 - 96, y0 + 52),
               (cx - larg * 0.30 - 48, y0 + 40),
               (cx - larg * 0.28, y0 + 30)]
        d.polygon(pts, fill=(217, 70, 239, 255),
                  outline=(90, 20, 110, 255))
        for k in range(1, 4):
            x = cx - larg * 0.30 - k * 30
            d.line([x, y0 + 6 + k * 7, x - 6, y0 + 36 + k * 4],
                   fill=(250, 204, 21, 255), width=6)
        # volta do cachecol no pescoco
        d.rounded_rectangle([cx - larg * 0.34, y0 - 8,
                             cx + larg * 0.30, y0 + 16], 9,
                            fill=(192, 38, 211, 255),
                            outline=(90, 20, 110, 255), width=3)
        a = np.asarray(im)
    return a


def gil(a, pose):
    h, s, v = hsv(a); al = a[..., 3] > 128; sk = pele(a)
    verde = al & ~sk & (h > 95) & (h < 165) & (s > 0.3)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    ys = np.where(al)[0]; top = ys.min() if len(ys) else 0
    # bone (topo) -> gorro listrado preto/verde-limao, so na
    # regiao da cabeca (nunca braco/perna levantados nem deitado)
    cab0 = cabeca(a)
    if cab0:
        cx0, top0, larg0, alt0 = cab0
        regiao = (np.abs(xx - cx0) < larg0 * 0.75) & \
            (yy < top0 + alt0 * 0.24)
    else:
        regiao = np.zeros_like(verde)
    bone = verde & regiao
    listra = (xx % 30) < 14
    a = set_hsv(a, bone & listra, hue=95, sat=0.85, val=1.05)
    a = set_hsv(a, bone & ~listra, hue=120, sat=0.25, val=0.30)
    # roupa verde -> preta/grafite com detalhe lima nas bordas
    roupa = verde & ~bone
    a = set_hsv(a, roupa & (yy < a.shape[0] * 0.60),
                hue=130, sat=0.22, val=0.34)
    a = set_hsv(a, roupa & (yy >= a.shape[0] * 0.60),
                hue=140, sat=0.30, val=0.48)
    cab = cabeca(a)
    if cab:
        cx, top, larg, alt = cab
        im, d = desenho(a)
        # pompom do gorro
        d.ellipse([cx - 13, top - 16, cx + 13, top + 8],
                  fill=(163, 230, 53, 255),
                  outline=(54, 83, 20, 255), width=3)
        a = np.asarray(im)
    tor = torso(a)
    if tor and cab:
        tx, ty, alt = tor
        im, d = desenho(a)
        # faixa lima no peito (detalhe do all-rounder provisorio)
        d.line([tx - 52, ty + 18, tx + 58, ty - 8],
               fill=(163, 230, 53, 255), width=10)
        a = np.asarray(im)
    return a


def pv(a, pose):
    h, s, v = hsv(a); al = a[..., 3] > 128; sk = pele(a)
    vinho = al & ~sk & ((h < 18) | (h > 335)) & (s > 0.3) & (v > 0.08)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    # regata (tronco) vinho -> branca com faixa vermelha
    tronco = vinho & (yy > a.shape[0] * 0.16) & (yy < a.shape[0] * 0.58)
    faixa = (yy % 72) < 16
    a = set_hsv(a, tronco & ~faixa, hue=210, sat=0.06, val=2.6)
    a = set_hsv(a, tronco & faixa, hue=358, sat=0.85, val=1.5)
    # shorts vinho -> preto; tenis -> claro com detalhe vermelho
    baixo = vinho & (yy >= a.shape[0] * 0.58)
    a = set_hsv(a, baixo & (yy < a.shape[0] * 0.88),
                hue=230, sat=0.25, val=0.36)
    a = set_hsv(a, baixo & (yy >= a.shape[0] * 0.88),
                hue=210, sat=0.10, val=2.2)
    cab = cabeca(a)
    if cab:
        cx, top, larg, alt = cab
        im, d = desenho(a)
        r = min(44.0, max(26.0, larg * 0.48))
        # faixa de testa vermelha com ponta voando atras
        d.rounded_rectangle([cx - r, top + alt * 0.055,
                             cx + r, top + alt * 0.055 + 20], 8,
                            fill=(220, 38, 38, 255),
                            outline=(127, 29, 29, 255), width=3)
        d.polygon([(cx - r, top + alt * 0.055 + 4),
                   (cx - r - 58, top + alt * 0.055 + 22),
                   (cx - r - 46, top + alt * 0.055 + 42),
                   (cx - r + 4, top + alt * 0.055 + 18)],
                  fill=(185, 28, 28, 255),
                  outline=(127, 29, 29, 255))
        d.ellipse([cx + r * 0.35, top + alt * 0.055 + 3,
                   cx + r * 0.35 + 14, top + alt * 0.055 + 17],
                  fill=(255, 255, 255, 255))
        a = np.asarray(im)
    return a


FUNCOES = {"joao": joao, "jonathan": jonathan, "rafael": rafael,
           "gil": gil, "pv": pv}

def _aplicar(tarefa):
    pasta, nome = tarefa
    p = os.path.join(BASE, pasta, "skin1", nome)
    a = np.asarray(Image.open(p).convert("RGBA"))
    Image.fromarray(FUNCOES[pasta](a, nome[:-4])).save(
        p, optimize=True)
    return p


if __name__ == "__main__":
    from multiprocessing import Pool
    pastas = os.environ.get("PASTAS", "").split(",") or list(FUNCOES)
    tarefas = [(pasta, nome) for pasta in pastas if pasta
               for nome in sorted(os.listdir(
                   os.path.join(BASE, pasta, "skin1")))
               if nome.endswith(".png")]
    with Pool(4) as pool:
        feitos = pool.map(_aplicar, tarefas)
    print("sprites alterados:", len(feitos))
