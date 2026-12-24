#!/usr/bin/env python3
"""DESENHO NOVO DO MUSHI -- OPCAO E (0.149.0).

O Guigo aprovou em 2026-12-19 22:23 a opcao E da
folha A-E do Mushi (6/6, ultimo; luz de borda
quente dourada, dramatica, na direcao de
sombreado suave/rosto limpo): assinatura de judo
de maos abertas -> preparo agachado alcancando o
agarrao -> agarrao agachado segurando -> palma
de judo estendida -> retorno -> guarda; camiseta
vermelha lisa, SEM avental de tatuador, SEM raio
azul, cabelo preto cacheado, bigode/cavanhaque
leves, magrinho na proporcao do Darkness, uma
skin so, rosto limpo, sem raposa, sem membro
extra. Este script:

1. Recorta os 6 quadros da folha E
   (../opcoes/desenho-novo-mushi/
   opcao-e-mushi-quadro-a-quadro.png) por
   flood-fill de gradiente a partir da borda do
   segmento (passo vizinho <=3), mesmo metodo do
   Piu C (0.147.0). Vaos cercados pela figura
   (entre as pernas) ganham semente de flood.
   Buracos pequenos (<150px) tapados, linha do
   topo da folha e sombra do chao fora,
   componentes soltos fora. Mesma escala da folha
   pros 6 (altura da assinatura -> 440, pes na
   base): m_judo=assinatura, idle2=preparo,
   m_agarra=agarrao, m_palma=palma,
   idle3=retorno, idle=guarda. A palma ganha
   ancora propria (enche transparente na frente,
   corpo nao encolhe) pra ponta da mao cair perto
   da frente da hitbox atual do soco (HIT_SOCO
   frente +114).
2. Nas poses restantes dele, tira o raio azul e
   harmoniza pra paleta E (luz quente dourada):
   - especial (raio azul na mao): vira o quadro
     m_palma da folha E no mesmo tamanho de tela;
   - especial2 (raio azul nas duas maos): vira o
     quadro m_agarra da folha E no mesmo tamanho;
   - vitoria (raio azul): vira o quadro m_judo
     da folha E no mesmo tamanho;
   - paleta E: grade quente (vermelho/dourado
     sobe, azul desce) + luz de borda dourada nos
     pixels da silhueta, despill na borda,
     alfa/dimensoes intactos.
   Honestidade: essas poses seguem recombinacao
   fina das poses aprovadas com limpeza de cor,
   nao desenho novo; desenho novo mesmo sao os
   6 quadros da folha E.

Backup das 30 poses de antes:
tools/sprites-mushi-antes-v149-mushi-e.zip.
So o Mushi (pasta mushi): os outros cinco
lutadores nao sao tocados.
"""
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-mushi' /
         'opcao-e-mushi-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/mushi/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha E 2048x307
# (fronteiras nos vaos de fundo entre os quadros,
# medidos no brilho por coluna e conferidos no
# recorte ampliado: maos do preparo terminam
# ~635 e o pe do agarrao comeca ~640)
SEGMENTOS = [(130, 390), (390, 665), (615, 950),
             (950, 1380), (1380, 1675), (1675, 2040)]
NOMES = ['m_judo', 'idle2', 'm_agarra',
         'm_palma', 'idle3', 'idle']
# sementes dentro dos vaos cercados pela figura
# (coordenadas da folha; entre as pernas)
SEMENTES = [[(255, 240)], [(520, 250)],
            [(760, 255)], [(1120, 255)],
            [(1500, 245)], [(1830, 240)]]
# zonas do vizinho que invadem o segmento
# sobreposto (coordenadas da folha): pe do
# agarrao no canto do preparo e maos do preparo
# no canto do agarrao -- fora da mascara
ZONAS_FORA = {'idle2': (626, 240, 665, 307),
              'm_agarra': (615, 0, 642, 240)}
# transparente na frente pra ancorar a ponta da
# palma perto da frente da hitbox do soco, sem
# encolher o corpo (medido no teste v149)
ANCORA_FRENTE = {'m_palma': 190}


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
        m = ~flood_fundo(seg, passo=6, sementes=sem)
        m[:8, :] = False  # linha do topo da folha
        if nome in ZONAS_FORA:
            zx0, zy0, zx1, zy1 = ZONAS_FORA[nome]
            m[zy0:zy1, zx0 - x0:zx1 - x0] = False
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
        # do segmento: fora
        for i in list(manter):
            ys, xs = np.where(lab == i)
            if len(ys) < tamanhos[maior - 1] * 0.08 and (
                    (xs.min() <= 35 and xs.max() < 80) or
                    (xs.max() >= m.shape[1] - 3 and
                     xs.min() > m.shape[1] - 80)):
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
    escala = ALTURA / quadros['m_judo'].height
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


def harmonizar_e(im):
    """Paleta E: grade quente dourada e luz de
    borda dourada na silhueta, preservando alfa.
    Retorna (imagem, pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    # grade quente da opcao E: vermelho/dourado
    # sobe um fio, azul desce (sem estourar a pele)
    novo = rgb * np.array([1.045, 1.012, 0.90],
                          np.float32)
    # luz de borda dourada: pixels opacos a ate
    # 2px do transparente ganham o dourado da
    # folha, mais forte onde ja sao claros
    opaco = alfa > 200
    perto = ndimage.binary_dilation(
        ~opaco, structure=np.ones((5, 5)))
    borda = opaco & perto
    luma = (0.299 * novo[..., 0] + 0.587 * novo[..., 1]
            + 0.114 * novo[..., 2]) / 255.0
    forca = (0.16 + 0.30 * luma)[..., None]
    dourado = np.array([255., 178., 74.], np.float32)
    novo = np.where(borda[..., None],
                    novo * (1 - forca) + dourado * forca,
                    novo)
    # despill na borda semitransparente
    semi = (alfa > 0) & (alfa < 210)
    luma3 = (0.299 * novo[..., 0] + 0.587 * novo[..., 1]
             + 0.114 * novo[..., 2])[..., None]
    novo = np.where(semi[..., None],
                    luma3 + (novo - luma3) * 0.65, novo)
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def encaixar(quadro, destino_nome):
    """Quadro da folha na mesma tela da pose velha
    (pes na base), sem esticar."""
    velho = Image.open(DESTINO / f'{destino_nome}.png')
    caixa = quadro.getchannel('A').point(
        lambda v: 255 if v > 40 else 0).getbbox()
    quadro = quadro.crop(caixa)
    escala = min(velho.height / ALTURA,
                 velho.width / quadro.width)
    redim = quadro.resize(
        (round(quadro.width * escala),
         round(ALTURA * escala)), Image.LANCZOS)
    tela = Image.new('RGBA', velho.size, (0, 0, 0, 0))
    tela.paste(redim, (0, velho.height - redim.height),
               redim)
    tela.save(DESTINO / f'{destino_nome}.png')
    print(f'{destino_nome}.png {tela.width}x{tela.height} '
          '(quadro E, sem raio azul)')


def main():
    quadros = normalizar(recortar_quadros())
    for nome, img in quadros.items():
        img.save(DESTINO / f'{nome}.png')
        print(f'{nome}.png {img.width}x{img.height} '
              '(quadro novo da folha E)')
    # especial/especial2/vitoria: raio azul fora;
    # viram os quadros da folha E
    encaixar(quadros['m_palma'], 'especial')
    encaixar(quadros['m_agarra'], 'especial2')
    encaixar(quadros['m_judo'], 'vitoria')
    total_harm = 0
    restantes = 0
    for caminho in sorted(DESTINO.glob('*.png')):
        if caminho.stem in NOMES or caminho.stem in (
                'especial', 'especial2', 'vitoria'):
            continue
        restantes += 1
        img = Image.open(caminho)
        img, mudados = harmonizar_e(img)
        img.save(caminho)
        total_harm += mudados
        print(f'{caminho.name}: {mudados} '
              'harmonizados pra paleta E')
    print(f'total: {total_harm} pixels harmonizados '
          f'nas {restantes} poses restantes do Mushi')


if __name__ == '__main__':
    main()
