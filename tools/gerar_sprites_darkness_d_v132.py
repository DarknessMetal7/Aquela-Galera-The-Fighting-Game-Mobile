#!/usr/bin/env python3
"""DESENHO NOVO DO DARKNESS -- OPCAO D (0.132.0).

O Guigo aprovou em 2026-12-19 18:00 a opcao D da
folha A-E (sombreado suave, rosto limpo, bracos
cruzados abrindo pras garras, sem chama roxa
embutida, mao sempre em garra). Este script:

1. Recorta os 6 quadros desenhados da folha D
   (../opcoes/desenho-novo-darkness/
   opcao-d-darkness-quadro-a-quadro.png) por
   distancia da cor do fundo (30,27,28), maior
   componente + buracos tapados + sombra do
   chao removida, normaliza pra altura 440 dos
   sprites atuais com os pes na base e instala:
   idle=d_cruzado, idle2=d_abrindo,
   idle3=d_guarda (poses que o jogo ja usa em
   idle/virar/vitoria/retrato HUD) e as poses
   novas d_guarda2/d_garra/d_cruzado2. A garra
   ganha ancora propria (corta a ponta do
   casaco/cabelo atras e enche a direita) pra
   ponta da mao cair perto da frente da hitbox
   atual, sem encolher o corpo.
2. Nas outras 27 poses aprovadas dele, aplica
   o sombreado suave da direcao D so na chama
   roxa viva embutida (violeta muito saturado):
   dessatura 45% e escurece 12%, sem tocar
   rosto, cabelo (roxo menos saturado), corpo
   nem alfa. Honestidade: essas 27 seguem sendo
   as poses aprovadas com tratamento de cor,
   nao desenho novo; desenho novo mesmo sao os
   6 quadros da folha D.

Backup das 30 poses de antes:
tools/sprites-guigo-antes-v132-darkness-d.zip.
So o Darkness (pasta guigo): os outros cinco
lutadores nao sao tocados.
"""
import colorsys
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageFilter

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-darkness' /
         'opcao-d-darkness-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha D 2048x307
SEGMENTOS = [(185, 350), (430, 660), (720, 970),
             (1020, 1290), (1305, 1770), (1780, 1975)]
NOMES = ['idle', 'idle2', 'idle3',
         'd_guarda2', 'd_garra', 'd_cruzado2']


def maior_componente(m):
    h, w = m.shape
    lab = np.zeros((h, w), np.int32)
    tam = {}
    cur = 0
    for sy in range(h):
        for sx in range(w):
            if m[sy, sx] and lab[sy, sx] == 0:
                cur += 1
                dq = deque([(sy, sx)])
                lab[sy, sx] = cur
                n = 0
                while dq:
                    y, x = dq.popleft()
                    n += 1
                    for dy in (-1, 0, 1):
                        for dx in (-1, 0, 1):
                            ny, nx = y + dy, x + dx
                            if (0 <= ny < h and 0 <= nx < w
                                    and m[ny, nx]
                                    and lab[ny, nx] == 0):
                                lab[ny, nx] = cur
                                dq.append((ny, nx))
                tam[cur] = n
    if not tam:
        return m
    maior = max(tam, key=tam.get)
    manter = {k for k, v in tam.items()
              if v >= max(40, tam[maior] * 0.02)}
    return np.isin(lab, list(manter))


def tapar_buracos(m):
    h, w = m.shape
    fora = np.zeros((h, w), bool)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if not m[y, x] and not fora[y, x]:
                fora[y, x] = True
                dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if not m[y, x] and not fora[y, x]:
                fora[y, x] = True
                dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if (0 <= ny < h and 0 <= nx < w
                    and not m[ny, nx] and not fora[ny, nx]):
                fora[ny, nx] = True
                dq.append((ny, nx))
    return ~fora


def recortar_quadros():
    im = Image.open(FOLHA).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    fundo = np.array([30, 27, 28], dtype=np.float32)
    dist = np.sqrt(((a - fundo) ** 2).sum(2))
    quadros = {}
    for (x0, x1), nome in zip(SEGMENTOS, NOMES):
        m = dist[:, x0:x1] > 9
        m[298:, :] = False  # linha/sombra do chao da folha
        m = maior_componente(m)
        m = tapar_buracos(m)
        # sombra do chao entre as pernas: quase a cor
        # do fundo na metade de baixo
        baixo = np.zeros_like(m)
        baixo[int(m.shape[0] * 0.45):, :] = True
        m = m & ~(baixo & (dist[:, x0:x1] < 11))
        m = maior_componente(m)
        alfa = Image.fromarray(
            (m * 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(0.7))
        rgba = np.dstack([np.asarray(im)[:, x0:x1],
                          np.asarray(alfa)])
        # linha separadora da folha no topo: fileira
        # com alfa espalhado pela largura toda
        arr = np.asarray(alfa)
        for y in range(min(8, arr.shape[0])):
            if (arr[y] > 40).mean() > 0.8:
                rgba[y, :, 3] = 0
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros[nome] = crop.crop(caixa)
    return quadros


def normalizar(quadros):
    # mesma escala da folha pros 6 (proporcao dele
    # intacta); pes na base da tela de 440
    escala = ALTURA / quadros['idle'].height
    prontos = {}
    for nome, q in quadros.items():
        novo = q.resize(
            (round(q.width * escala),
             round(q.height * escala)),
            Image.LANCZOS)
        tela = Image.new('RGBA',
                         (novo.width, ALTURA), (0, 0, 0, 0))
        tela.paste(novo, (0, ALTURA - novo.height), novo)
        prontos[nome] = tela
    # Garra: ancora a ponta da mao perto da frente
    # da hitbox atual (especial desenhava a mao a
    # ~+150px do centro; a folha crua daria ~+270).
    # Corta 110px de ponta de casaco/cabelo atras
    # e enche 170px transparentes na frente: o
    # corpo nao encolhe, so a ancora muda.
    g = prontos['d_garra']
    g = g.crop((110, 0, g.width, ALTURA))
    tela = Image.new('RGBA', (g.width + 170, ALTURA),
                     (0, 0, 0, 0))
    tela.paste(g, (0, 0), g)
    prontos['d_garra'] = tela
    return prontos


def suavizar_chama(caminho):
    """Sombreado suave D na chama roxa viva das
    poses aprovadas: so violeta muito saturado
    dessatura/escurece; rosto/cabelo/corpo/alfa
    intactos. Retorna quantos pixels mudaram."""
    im = Image.open(caminho).convert('RGBA')
    px = np.asarray(im).astype(np.float32)
    r, g, b, alfa = px[..., 0], px[..., 1], px[..., 2], px[..., 3]
    mx = px[..., :3].max(2)
    mn = px[..., :3].min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    # violeta: azul alto, verde bem baixo, vermelho
    # entre os dois; chama viva = saturacao alta
    chama = ((alfa > 200) & (sat > 0.72) & (b > 70) &
             (g < b * 0.35) & (r > g) & (r < b))
    mudados = int(chama.sum())
    if mudados:
        media = px[..., :3].mean(2, keepdims=True)
        suave = (media + (px[..., :3] - media) * 0.55) * 0.88
        px[..., :3] = np.where(chama[..., None], suave,
                               px[..., :3])
        Image.fromarray(
            np.clip(px, 0, 255).astype(np.uint8)).save(caminho)
    return mudados


def main():
    quadros = normalizar(recortar_quadros())
    for nome, img in quadros.items():
        img.save(DESTINO / f'{nome}.png')
        print(f'{nome}.png {img.width}x{img.height} '
              '(quadro novo da folha D)')
    total = 0
    for caminho in sorted(DESTINO.glob('*.png')):
        if caminho.stem in NOMES:
            continue
        n = suavizar_chama(caminho)
        total += n
        print(f'{caminho.name}: chama suavizada '
              f'em {n} pixels')
    print(f'total chama suavizada: {total} pixels '
          'nas poses aprovadas')


if __name__ == '__main__':
    main()
