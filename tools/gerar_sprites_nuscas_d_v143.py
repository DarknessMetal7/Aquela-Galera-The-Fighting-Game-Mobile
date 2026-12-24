#!/usr/bin/env python3
"""DESENHO NOVO DO NUSCAS -- OPCAO D (0.143.0).

O Guigo aprovou em 2026-12-19 20:52 a opcao D da
folha A-E do Nuscas (3/6, luz de borda fria
azulada no cabelo/ombros, sombreado suave, rosto
limpo): assinatura relaxada tipo Ramon chamando
com a mao aberta -> preparacao agachado torcendo
o tronco -> inicio do giro com chute baixo e
rastro de folhas de samambaia -> giro ativo com
chute alto e anel de folhas -> retorno/pouso com
folhas assentando -> guarda de luta; camiseta
verde/oliva lisa, calca cargo escura, cabelo
cacheado preto volumoso, barba cheia, magrinho
na proporcao do Darkness, ZERO computador/
janela de erro, zero casaco/touca, sem raposa,
uma skin so. Este script:

1. Recorta os 6 quadros da folha D
   (../opcoes/desenho-novo-nuscas/
   opcao-d-nuscas-quadro-a-quadro.png). A calca
   cargo escura tem quase a cor do fundo
   (mediana 27,26,29 contra fundo 28,28,30),
   entao o recorte e flood-fill por gradiente a
   partir da borda do segmento (passo vizinho
   <=3; na guarda, onde o flood vazava pra perna
   da frente, passo <=2 + erosao de 1px pra tirar
   a franja). Os vaos cercados pela figura (entre
   as pernas no retorno/guarda, dentro do anel
   de folhas no giro alto) nao sao alcancados
   pelo flood da borda: retorno/guarda ganham
   semente de flood dentro do vao e o giro alto
   perde a cunha escura do interior do anel por
   poligono documentado, preservando as folhas
   verdes soltas dentro dela. Buracos pequenos
   (<150px) tapados, linha do topo da folha e
   sombra do chao fora, componentes soltos fora.
   Mesma escala da folha pros 6 (altura da
   assinatura -> 440, pes na base):
   n_chama=assinatura, idle2=preparacao,
   n_giro_baixo=inicio do giro,
   n_giro_alto=giro ativo, idle3=retorno,
   idle=guarda. O giro alto ganha ancora propria
   (enche transparente na frente, corpo nao
   encolhe nem alarga) pra ponta do chute cair
   perto da frente da hitbox atual (HIT_ESP
   frente +120, HIT_CHUTE +116); o giro baixo
   ancora o corpo na mesma posicao do alto pra
   nao saltar entre preparacao e ativo.
2. Nas 27 poses restantes dele, harmoniza a
   paleta pra direcao D (saturacao mediana das
   poses aprovadas 0,24-0,46): compressao de
   croma preservando luma (saturado mantem 82%
   no pico, rampa 0,45-0,85; despill na borda
   semitransparente), alfa/dimensoes/silhueta/
   rosto/pose intactos. As poses especial/
   especial2/vitoria seguem fora de todos os
   clips dele (janela de computador embutida,
   tema tirado dele na 0.30.0; o Assombrado
   copiando usa os clips limpos dele).
   Honestidade: essas 27 seguem recombinacao
   fina das poses aprovadas com tratamento de
   cor, nao desenho novo; desenho novo mesmo
   sao os 6 quadros da folha D.

Backup das 30 poses de antes:
tools/sprites-nuscas-antes-v143-nuscas-d.zip.
So o Nuscas (pasta nuscas): os outros cinco
lutadores nao sao tocados.
"""
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-nuscas' /
         'opcao-d-nuscas-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/nuscas/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha D 2048x307
SEGMENTOS = [(150, 390), (390, 640), (640, 1010),
             (1010, 1405), (1405, 1730), (1730, 2040)]
NOMES = ['n_chama', 'idle2', 'n_giro_baixo',
         'n_giro_alto', 'idle3', 'idle']
# passo do flood por quadro (guarda vaza com 3)
PASSOS = [3, 3, 3, 3, 3, 2]
# sementes dentro dos vaos cercados pela figura
# (coordenadas da folha; entre as pernas)
SEMENTES = [[], [], [(820, 278), (800, 285),
                      (858, 272)], [],
            [(1535, 262)], [(1888, 252)]]
# cunha escura do interior do anel de folhas do
# giro alto (coordenadas da folha): sai por
# poligono, folhas verdes dentro dela ficam; a
# borda esquerda respeita a perna de apoio
CUNHA_GIRO_ALTO = [(1174, 192), (1246, 154),
                   (1330, 120), (1348, 164),
                   (1302, 228), (1222, 264),
                   (1170, 270), (1166, 218)]
# transparente na frente pra ancorar a ponta do
# chute perto da frente da hitbox, sem encolher
# o corpo (medido no teste v143)
ANCORA_FRENTE = {'n_giro_alto': 230,
                 'n_giro_baixo': 150}


def flood_fundo(seg, passo=3, sementes=()):
    """Fundo+sombra da folha: flood a partir da
    borda (e das sementes nos vaos cercados)
    seguindo gradiente suave; o contorno da
    figura bloqueia."""
    h, w, _ = seg.shape
    fundo = np.zeros((h, w), bool)
    dq = deque()
    for x in range(w):
        for y in (0, h - 1):
            if not fundo[y, x]:
                fundo[y, x] = True
                dq.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if not fundo[y, x]:
                fundo[y, x] = True
                dq.append((y, x))
    for sx, sy in sementes:
        if not fundo[sy, sx]:
            fundo[sy, sx] = True
            dq.append((sy, sx))
    while dq:
        y, x = dq.popleft()
        c = seg[y, x]
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if (0 <= ny < h and 0 <= nx < w
                    and not fundo[ny, nx]
                    and np.abs(seg[ny, nx] - c).max() <= passo):
                fundo[ny, nx] = True
                dq.append((ny, nx))
    return fundo


def recortar_quadros():
    im = Image.open(FOLHA).convert('RGB')
    a = np.asarray(im).astype(np.float32)
    quadros = {}
    for (x0, x1), nome, passo, sementes in zip(
            SEGMENTOS, NOMES, PASSOS, SEMENTES):
        seg = a[:, x0:x1]
        sem = [(sx - x0, sy) for sx, sy in sementes]
        m = ~flood_fundo(seg, passo=passo, sementes=sem)
        m[:8, :] = False  # linha do topo da folha
        if nome == 'n_giro_alto':
            # cunha do interior do anel: fora, menos
            # as folhas verdes soltas dentro dela
            poli = Image.new('L', (x1 - x0, seg.shape[0]), 0)
            ImageDraw.Draw(poli).polygon(
                [(px - x0, py) for px, py in CUNHA_GIRO_ALTO],
                fill=255)
            dentro = np.asarray(poli) > 0
            r, g, b = seg[..., 0], seg[..., 1], seg[..., 2]
            folha_verde = (g > r + 12) & (g > b + 6)
            m &= ~(dentro & ~folha_verde)
        if nome == 'idle':
            # franja do fundo que o passo 2 deixou e
            # a sombra do chao entre/ao redor dos pes
            # (so os tenis ficam abaixo da linha 288)
            m = ndimage.binary_erosion(
                m, structure=np.ones((3, 3)))
            tenis = np.zeros_like(m)
            tenis[288:, 55:110] = True
            tenis[288:, 160:230] = True
            m[288:, :] &= tenis[288:, :]
        m = ndimage.binary_closing(
            m, structure=np.ones((3, 3)))
        # so buracos pequenos: o interior do anel
        # de folhas e os vaos entre as pernas sao
        # fundo de verdade, nao buraco
        inv = ~m
        lab, n = ndimage.label(inv)
        tamanhos = ndimage.sum(inv, lab, range(1, n + 1))
        borda = set(np.unique(np.concatenate(
            [lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        pequenos = [i + 1 for i, s in enumerate(tamanhos)
                    if s < 150 and (i + 1) not in borda]
        m = m | np.isin(lab, pequenos)
        m[295:, :] = False  # linha/sombra do chao
        m = ndimage.binary_opening(
            m, structure=np.ones((2, 2)))
        lab, n = ndimage.label(m)
        tamanhos = ndimage.sum(m, lab, range(1, n + 1))
        maior = int(np.argmax(tamanhos)) + 1
        manter = {i + 1 for i, s in enumerate(tamanhos)
                  if s >= max(80, tamanhos[maior - 1] * 0.01)}
        m = np.isin(lab, list(manter))
        alfa = Image.fromarray(
            (m * 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(0.7))
        rgba = np.dstack([np.asarray(im)[:, x0:x1],
                          np.asarray(alfa)])
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros[nome] = crop.crop(caixa)
    return quadros


def normalizar(quadros):
    # mesma escala da folha pros 6 (proporcao dele
    # intacta); pes na base da tela de 440
    escala = ALTURA / quadros['n_chama'].height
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
    for nome, frente in ANCORA_FRENTE.items():
        q = prontos[nome]
        tela = Image.new('RGBA', (q.width + frente, ALTURA),
                         (0, 0, 0, 0))
        tela.paste(q, (0, 0), q)
        prontos[nome] = tela
    return prontos


def harmonizar(im):
    """Comprime o croma pra paleta D preservando
    luma e alfa. Retorna (imagem, pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    mx = rgb.max(2)
    mn = rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    rampa = np.clip((sat - 0.45) / 0.40, 0, 1)
    k = 1 - 0.18 * rampa
    borda = (alfa > 0) & (alfa < 210)
    k = np.where(borda, np.minimum(k, 0.65), k)
    luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
            + 0.114 * rgb[..., 2])[..., None]
    novo = luma + (rgb - luma) * k[..., None]
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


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
        img, mudados = harmonizar(Image.open(caminho))
        img.save(caminho)
        total += mudados
        print(f'{caminho.name}: {mudados} pixels '
              'harmonizados pra paleta D')
    print(f'total: {total} pixels nas 27 poses '
          'restantes do Nuscas')


if __name__ == '__main__':
    main()
