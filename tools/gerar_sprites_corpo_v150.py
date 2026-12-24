#!/usr/bin/env python3
"""DESENHO NOVO DE ANDAR/PULAR/APANHAR/CAIR (0.150.0).

Folhas-fonte compartilhadas ja geradas e conferidas
(../opcoes/desenho-novo-<personagem>/corpo-<acao>.png,
2048x308, 6 quadros por linha), nas direcoes aprovadas
pelo Guigo: Darkness D, Batuta D, Nuscas D, Alex D,
Piu C, Mushi E. Andar/pular/apanhar/cair eram
recombinacao fina das poses aprovadas; agora sao os
quadros desenhados das folhas, pros seis, na ordem
Darkness -> Batuta -> Nuscas -> Alex -> Piu -> Mushi.

Recorte por flood-fill de gradiente a partir da borda
(passo vizinho <=3, mesmo metodo das folhas D/C/E;
aqui via componentes conexos do grafo de vizinhos,
resultado identico ao flood e rapido). Rotulo da
linha fora, componentes pequenos de vazamento da
linha de cima fora, sombra do chao fica no fundo
(gradiente suave). Os 6 maiores componentes sao os
quadros; pedacos soltos da figura (ponta do casaco
do Darkness) entram no quadro cujo retangulo os
contem.

NORMALIZACAO: a escala das folhas varia um pouco
entre personagens (altura em pe no andar: Alex
~288px, Piu ~300px na folha). Cada personagem e
reescalado pra altura em pe de 434px (mediana dos
6 quadros de andar), igual pra todos, na proporcao
do Darkness. Tela de cada pose com altura
440*fatorPose(pose) e largura comum da acao
(centro estavel entre quadros), figura com os pes/
base na base da tela: a escala desenhada fica
uniforme (355/440) em todas as poses, sem encolher
o corpo no pular/apanhar/cair. fatorPose novo no
MainActivity.kt casa com a altura de tela de cada
pose (ver FATOR abaixo).

Espelhos do cair (quadros desenhados com a cabeca
pra direita, invertidos em relacao aos outros):
Batuta q3-q5, Nuscas q3-q4 e Alex q1-q4 sao
espelhados na aplicacao. Alex q5 (sentando) e q6
(ajoelhado) ja nascem com a cabeca pra esquerda/
virado pra frente, igual aos outros cinco, entao
nao espelham (espelhar viraria ele de costas no
levantar). Piu: cordao reto/centrado da folha C
preservado como desenhado (em apanhar q2-q4 ele
acompanha o tronco, aceitavel, nao piorado).

Mapa quadro -> pose (nomes antigos reaproveitados
no papel que ja tinham nos clips, nomes novos pros
quadros que faltavam):
  andar q1-q6   -> andar, andar2..andar6
                   (correr/correr2/correr3 = q1-q3,
                   correr usa as mesmas poses)
  pular q1-q6   -> pular3 (impulso), pular2 (subida),
                   pular (topo), pular4 (descida),
                   pular5 (pouso), pular6 (guarda)
  apanhar q1-q6 -> hit2 (leve), hit3, hit (forte),
                   hit4 (aereo), hit5 (dobrado),
                   hit6 (guarda)
  cair q1-q6    -> cair3 (inicio), cair2 (caindo),
                   cair4 (impacto), cair (chao),
                   cair5 (sentando), cair6 (ajoelhado)
                   e levantar = q6

Honestidade: desenho novo sao os 24 quadros das
folhas por personagem; os intermediarios dos clips
seguem derivados por codigo (dx/dy/escX/escY/rot/
ghost/smear dos QuadroAnim, intocados). Nao e
desenho a mao quadro a quadro padrao KOF 2002 nem
100%. Backup de antes:
tools/sprites-antes-v150-corpo.zip.
"""
import pathlib
import statistics

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage, sparse
from scipy.sparse.csgraph import connected_components

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OPCOES = RAIZ.parent / 'opcoes'
# (folha, pasta de sprites) na ordem do Guigo
PERSONAGENS = [('darkness', 'guigo'),
               ('batuta', 'rodolpho'),
               ('nuscas', 'nuscas'),
               ('alex', 'alex'),
               ('piu', 'piu'),
               ('mushi', 'mushi')]
ALTURA_PE = 434  # altura em pe normalizada (px)
# quadros do cair espelhados (indices 0-based)
ESPELHAR_CAIR = {'batuta': {2, 3, 4},
                 'nuscas': {2, 3},
                 'alex': {0, 1, 2, 3}}
# pose -> (acao da folha, indice do quadro)
POSES = {}
for _i in range(6):
    POSES['andar' if _i == 0 else f'andar{_i + 1}'] = \
        ('andar', _i)
POSES.update({'correr': ('andar', 0),
              'correr2': ('andar', 1),
              'correr3': ('andar', 2),
              'pular3': ('pular', 0),
              'pular2': ('pular', 1),
              'pular': ('pular', 2),
              'pular4': ('pular', 3),
              'pular5': ('pular', 4),
              'pular6': ('pular', 5),
              'hit2': ('apanhar', 0),
              'hit3': ('apanhar', 1),
              'hit': ('apanhar', 2),
              'hit4': ('apanhar', 3),
              'hit5': ('apanhar', 4),
              'hit6': ('apanhar', 5),
              'cair3': ('cair', 0),
              'cair2': ('cair', 1),
              'cair4': ('cair', 2),
              'cair': ('cair', 3),
              'cair5': ('cair', 4),
              'cair6': ('cair', 5),
              'levantar': ('cair', 5)})
# altura da tela de cada pose = 440 * fatorPose
# (fatorPose no MainActivity.kt; andar/correr 1.0)
FATOR = {'pular3': 0.868, 'pular2': 0.986,
         'pular': 0.939, 'pular4': 1.009,
         'pular5': 0.816, 'pular6': 0.973,
         'hit2': 0.952, 'hit3': 0.945, 'hit': 0.930,
         'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959,
         'cair3': 0.886, 'cair2': 0.766,
         'cair4': 0.591, 'cair': 0.484,
         'cair5': 0.550, 'cair6': 0.805,
         'levantar': 0.805}


def fundo_gradiente(a, passo=3):
    """Fundo da folha: flood a partir da borda
    seguindo gradiente suave (passo vizinho <=3);
    o contorno da figura bloqueia. Via componentes
    conexos: mesmo resultado do flood, sem laco
    pixel a pixel em Python."""
    h, w, _ = a.shape
    ai = a.astype(np.int16)
    dh = np.abs(ai[:, :-1] - ai[:, 1:]).max(2) <= passo
    dv = np.abs(ai[:-1] - ai[1:]).max(2) <= passo
    idx = np.arange(h * w).reshape(h, w)
    r1, c1 = idx[:, :-1][dh], idx[:, 1:][dh]
    r2, c2 = idx[:-1][dv], idx[1:][dv]
    r = np.concatenate([r1, c1, r2, c2])
    c = np.concatenate([c1, r1, c2, r2])
    grafo = sparse.csr_matrix(
        (np.ones(len(r), bool), (r, c)),
        shape=(h * w, h * w))
    _, lab = connected_components(grafo, directed=False)
    lab = lab.reshape(h, w)
    borda = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    return np.isin(lab, list(borda))


def recortar_linha(folha, acao):
    """6 quadros RGBA recortados da linha da folha
    (sem escala ainda), na ordem q1..q6."""
    im = Image.open(
        OPCOES / f'desenho-novo-{folha}' /
        f'corpo-{acao}.png').convert('RGB')
    a = np.asarray(im)
    m = ~fundo_gradiente(a, passo=3)
    m[:, :95] = False  # rotulo ANDAR/PULAR/... da folha
    m = ndimage.binary_closing(m, structure=np.ones((3, 3)))
    lab, n = ndimage.label(m)
    tamanhos = ndimage.sum(m, lab, range(1, n + 1))
    ordem = np.argsort(tamanhos)[::-1]
    principais = sorted(
        ordem[:6],
        key=lambda i: np.where(lab == i + 1)[1].mean())
    assert len(principais) == 6
    caixas = []
    for i in principais:
        ys, xs = np.where(lab == i + 1)
        caixas.append([xs.min(), xs.max(),
                       ys.min(), ys.max()])
    # pedacos soltos da figura entram no quadro cujo
    # retangulo (com folga) contem o centro deles;
    # vazamento da linha de cima (y<25, pequeno) e
    # resto de rotulo ficam fora
    manter = {int(i) + 1 for i in principais}
    dono = {int(i) + 1: k for k, i in enumerate(principais)}
    for i in ordem[6:]:
        if tamanhos[i] < 40:
            continue
        ys, xs = np.where(lab == i + 1)
        cx, cy = xs.mean(), ys.mean()
        if ys.min() < 25 and tamanhos[i] < 1500:
            continue  # vazamento da linha de cima
        for k, (x0, x1, y0, y1) in enumerate(caixas):
            if (x0 - 15 <= cx <= x1 + 15 and
                    y0 - 15 <= cy <= y1 + 15):
                manter.add(int(i) + 1)
                dono[int(i) + 1] = k
                break
    quadros = []
    for k, i in enumerate(principais):
        mascara = np.isin(
            lab, [j for j in manter if dono[j] == k])
        alfa = Image.fromarray(
            (mascara * 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(0.7))
        rgba = np.dstack([a, np.asarray(alfa)])
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros.append(crop.crop(caixa))
    return quadros


def gerar_personagem(folha, pasta):
    destino = (RAIZ / 'app/src/main/assets/sprites' /
               pasta / 'skin1')
    linhas = {acao: recortar_linha(folha, acao)
              for acao in ('andar', 'pular',
                           'apanhar', 'cair')}
    for i in ESPELHAR_CAIR.get(folha, ()):
        linhas['cair'][i] = linhas['cair'][i].transpose(
            Image.FLIP_LEFT_RIGHT)
    # normalizacao: altura em pe igual pra todos
    ref = statistics.median(
        q.height for q in linhas['andar'])
    escala = ALTURA_PE / ref
    # largura comum por acao: centro estavel no clip
    largura = {}
    for acao, quadros in linhas.items():
        largura[acao] = round(
            max(q.width for q in quadros) * escala) + 4
    for pose, (acao, i) in POSES.items():
        q = linhas[acao][i]
        novo = q.resize(
            (round(q.width * escala),
             round(q.height * escala)), Image.LANCZOS)
        altura_tela = round(440 * FATOR.get(pose, 1.0))
        tela = Image.new(
            'RGBA', (largura[acao], altura_tela),
            (0, 0, 0, 0))
        tela.paste(
            novo,
            ((largura[acao] - novo.width) // 2,
             altura_tela - novo.height), novo)
        tela.save(destino / f'{pose}.png')
    print(f'{folha} ({pasta}): ref em pe {ref:.0f}px '
          f'escala {escala:.4f}, larguras {largura}, '
          f'{len(POSES)} poses gravadas')


def main():
    for folha, pasta in PERSONAGENS:
        gerar_personagem(folha, pasta)


if __name__ == '__main__':
    main()
