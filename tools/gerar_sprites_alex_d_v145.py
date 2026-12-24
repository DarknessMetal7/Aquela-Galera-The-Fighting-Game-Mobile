#!/usr/bin/env python3
"""DESENHO NOVO DO ALEX -- OPCAO D (0.145.0).

O Guigo aprovou em 2026-12-19 21:22 a opcao D da
folha A-E do Alex (4/6, sombreado suave, rosto
limpo, luz de borda azul fria): assinatura poser
apontando -> preparacao baixa -> avanco/sumico
com fantasmas azuis -> corte pelas costas com
arco azul -> retorno -> guarda; bandana azul,
camiseta preta lisa SEM escrita METAL, sem
paleto mafioso/chapeu/chama, magrinho na
proporcao do Darkness, sem raposa, uma skin so.
Este script:

1. Recorta os 6 quadros da folha D
   (../opcoes/desenho-novo-alex/
   opcao-d-alex-quadro-a-quadro.png) por
   flood-fill de gradiente a partir da borda do
   segmento (passo vizinho <=3; a camiseta preta
   e os fantasmas azuis tem contorno/luz de
   borda que bloqueia). Vaos cercados pela
   figura (entre as pernas) ganham semente de
   flood. Buracos pequenos (<150px) tapados,
   linha do topo da folha e sombra do chao fora,
   componentes soltos fora. Mesma escala da
   folha pros 6 (altura da assinatura -> 440,
   pes na base): a_aponta=assinatura,
   idle2=preparacao, a_sumico=avanco/sumico,
   a_corte=corte, idle3=retorno, idle=guarda.
   O corte ganha ancora propria (enche
   transparente na frente, corpo nao encolhe)
   pra ponta do arco cair perto da frente da
   hitbox atual (HIT_ESP frente +120); o sumico
   ancora o corpo na mesma posicao pra nao
   saltar entre preparacao e ativo.
2. Nas 27 poses restantes dele, limpa o que o
   Guigo tirou do Alex e harmoniza pra paleta D:
   - estampa METAL/caveira (componentes claros
     de baixa saturacao no tronco): repintada
     pra camiseta preta lisa por difusao das
     bordas do tecido (alfa/silhueta/rosto
     intactos);
   - camiseta branca (bloquear2/hit/hit2/taunt/
     taunt2/vitoria/vitoria2): luminancia
     remapeada pra preto preservando as dobras;
   - especial (punho de fogo): vira o quadro
     a_corte da folha D no mesmo tamanho de
     tela (o fogo saiu dele; nenhum clip dele
     usa especial/especial2/taunt/taunt2/
     vitoria/vitoria2/hit/hit2/bloquear2);
   - croma comprimido pra direcao D (saturado
     mantem 82% no pico, rampa 0,45-0,85;
     despill na borda), alfa/dimensoes intactos.
   Honestidade: essas 27 seguem recombinacao
   fina das poses aprovadas com limpeza de cor,
   nao desenho novo; desenho novo mesmo sao os
   6 quadros da folha D.

Backup das 30 poses de antes:
tools/sprites-alex-antes-v145-alex-d.zip.
So o Alex (pasta alex): os outros cinco
lutadores nao sao tocados.
"""
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-alex' /
         'opcao-d-alex-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/alex/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha D 2048x307
# (fronteiras nos vaos de fundo entre os quadros;
# corte/retorno se encostam nos rastros azuis e a
# fronteira 1385 corta so rastro, nao corpo)
SEGMENTOS = [(150, 412), (412, 612), (612, 1003),
             (1003, 1385), (1385, 1695), (1695, 2040)]
NOMES = ['a_aponta', 'idle2', 'a_sumico',
         'a_corte', 'idle3', 'idle']
# sementes dentro dos vaos cercados pela figura
# (coordenadas da folha; entre as pernas)
SEMENTES = [[(275, 235)], [(500, 240)],
            [(800, 262), (930, 255)],
            [(1180, 245)], [(1520, 245)],
            [(1840, 240)]]
# transparente na frente pra ancorar a ponta do
# arco perto da frente da hitbox, sem encolher
# o corpo (medido no teste v145)
ANCORA_FRENTE = {'a_corte': 190, 'a_sumico': 160}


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
    for (x0, x1), nome, sementes in zip(
            SEGMENTOS, NOMES, SEMENTES):
        seg = a[:, x0:x1]
        sem = [(sx - x0, sy) for sx, sy in sementes]
        m = ~flood_fundo(seg, passo=3, sementes=sem)
        m[:8, :] = False  # linha do topo da folha
        m = ndimage.binary_closing(
            m, structure=np.ones((3, 3)))
        # so buracos pequenos: os vaos entre as
        # pernas sao fundo de verdade, nao buraco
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
                  if s >= max(60, tamanhos[maior - 1] * 0.008)}
        # filete do quadro vizinho colado na borda
        # esquerda do segmento (ponta do arco do
        # corte no retorno): fora
        for i in list(manter):
            ys, xs = np.where(lab == i)
            if xs.min() <= 2 and xs.max() < 35 and \
                    len(ys) < tamanhos[maior - 1] * 0.05:
                manter.discard(i)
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
    escala = ALTURA / quadros['a_aponta'].height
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


def limpar_estampa(im):
    """Tira a estampa METAL/caveira e a camiseta
    branca das poses restantes: componentes
    claros de baixa saturacao no tronco viram
    camiseta preta lisa. Componente grande
    (camiseta branca) remapeia a luminancia
    preservando dobras; componente pequeno
    (estampa) repinta por difusao do tecido ao
    redor. Retorna (imagem, pixels limpos)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, alfa = a[..., :3], a[..., 3]
    h = a.shape[0]
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    cand = (alfa > 200) & (mx > 105) & (sat < 0.28)
    lab, n = ndimage.label(cand)
    mascara = np.zeros_like(cand)
    branca = np.zeros_like(cand)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < 25:
            continue
        cy, ymax = ys.mean() / h, ys.max() / h
        # tronco: fora dentes/olhos (topo) e tenis
        if 0.20 <= cy <= 0.62 and ymax < 0.75:
            if len(ys) > 3000:
                branca[lab == i] = True
            else:
                mascara[lab == i] = True
    limpos = int(mascara.sum() + branca.sum())
    if branca.any():
        luma = (0.299 * rgb[..., 0] + 0.587 * rgb[..., 1]
                + 0.114 * rgb[..., 2])
        escuro = np.clip(14 + (luma - 150) * 0.22, 14, 54)
        for c, k in enumerate((1.05, 1.0, 0.95)):
            rgb[..., c] = np.where(
                branca, escuro * k, rgb[..., c])
    if mascara.any():
        # dilata 2px pegando o cinza escuro da
        # borda da estampa, so dentro do sprite
        dil = ndimage.binary_dilation(
            mascara, structure=np.ones((7, 7)))
        mascara = dil & (alfa > 200) & (sat < 0.35) \
            & (mx > 45)
        limpos = int(mascara.sum() + branca.sum())
        # difusao: o tecido ao redor (preto com
        # sombreado) preenche a estampa; comeca do
        # tom mediano da borda do tecido pra nao
        # sobrar fantasma claro da estampa
        # repinta por interpolacao do tecido na
        # mesma coluna (cima/baixo da estampa) e
        # na mesma linha (esquerda/direita): o tom
        # acompanha as dobras sem fantasma
        trabalho = rgb.copy()
        for eixo in (0, 1):
            m = mascara if eixo == 0 else mascara.T
            t = trabalho if eixo == 0 else trabalho.transpose(1, 0, 2)
            base = rgb if eixo == 0 else rgb.transpose(1, 0, 2)
            alf = alfa if eixo == 0 else alfa.T
            for j in range(m.shape[1]):
                col = m[:, j]
                if not col.any():
                    continue
                idx = np.where(col)[0]
                grupos = np.split(
                    idx, np.where(np.diff(idx) > 1)[0] + 1)
                for g in grupos:
                    a0, a1 = g[0], g[-1]
                    cima = a0 - 1
                    while cima >= 0 and (m[cima, j] or
                                         alf[cima, j] <= 200):
                        cima -= 1
                    baixo = a1 + 1
                    while baixo < m.shape[0] and \
                            (m[baixo, j] or
                             alf[baixo, j] <= 200):
                        baixo += 1
                    cor_cima = base[cima, j] if cima >= 0 \
                        else np.array([30., 29., 32.])
                    cor_baixo = base[baixo, j] \
                        if baixo < m.shape[0] \
                        else cor_cima
                    for k, i in enumerate(g):
                        f = (k + 1) / (len(g) + 1)
                        t[i, j] = (cor_cima * (1 - f) +
                                   cor_baixo * f)
            trabalho = t if eixo == 0 else t.transpose(1, 0, 2)
        # media dos dois eixos ja esta em trabalho
        # (segundo eixo parte do primeiro); teto de
        # luminancia pra camiseta preta lisa
        teto = np.maximum(trabalho.max(2), 1)
        trabalho = trabalho * np.minimum(
            1, 52 / teto)[..., None]
        rgb = np.where(mascara[..., None], trabalho, rgb)
    saida = np.dstack([np.clip(rgb, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), limpos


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
    # especial: o punho de fogo sai; vira o corte
    # D na mesma tela de antes (457x402, pes na base)
    velho = Image.open(DESTINO / 'especial.png')
    corte = quadros['a_corte']
    escala = min(velho.height / ALTURA,
                 velho.width / corte.width)
    redim = corte.resize(
        (round(corte.width * escala),
         round(ALTURA * escala)), Image.LANCZOS)
    tela = Image.new('RGBA', velho.size, (0, 0, 0, 0))
    tela.paste(redim, (0, velho.height - redim.height),
               redim)
    tela.save(DESTINO / 'especial.png')
    print(f'especial.png {tela.width}x{tela.height} '
          '(corte D, sem punho de fogo)')
    total_limpos = total_harm = 0
    restantes = 0
    for caminho in sorted(DESTINO.glob('*.png')):
        if caminho.stem in NOMES or \
                caminho.stem == 'especial':
            continue
        restantes += 1
        img, limpos = limpar_estampa(Image.open(caminho))
        img, mudados = harmonizar(img)
        img.save(caminho)
        total_limpos += limpos
        total_harm += mudados
        print(f'{caminho.name}: {limpos} pixels de '
              f'estampa/branca limpos, {mudados} '
              'harmonizados pra paleta D')
    print(f'total: {total_limpos} pixels limpos e '
          f'{total_harm} harmonizados nas {restantes} '
          'poses restantes do Alex')


if __name__ == '__main__':
    main()
