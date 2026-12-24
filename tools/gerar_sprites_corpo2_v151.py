#!/usr/bin/env python3
"""DESENHO NOVO DO RESTO DO CORPO (0.151.0).

Auditoria pos-0.150.0 (andar/pular/apanhar/cair
desenhados): correr reusava andar, agachar/bloquear
eram poses antigas (Darkness bloquear2 com bola
roxa perto do rosto, agachar2 de alguns musculosos),
virar/dash/esquiva/rolamento eram recombinacao de
idle/andar/agachar/cair e tonto reusava apanhar.
Levantar ja era desenho novo (cair5/levantar/
pular6 da 0.150.0) e fica.

Folhas-fonte novas geradas e conferidas visualmente
(zoom rosto/maos) em opcoes/desenho-novo-corpo2/
(4 folhas 8 linhas x 6 quadros, 2 personagens por
folha + folha de reparo), nas direcoes aprovadas:
Darkness D, Batuta D, Nuscas D, Alex D, Piu C,
Mushi E. Cada personagem: CORRER sprint x6,
AGACHAR/BLOQUEAR x6 (agachar/agachar2/agachar3
baixo, bloquear2/bloquear/bloquear3 em pe),
VIRAR/DASH x6 (virar/virar2, dash/dash2 frente,
dash3/dash4 tras), ESQUIVA/TONTO x6 (esquiva..
esquiva4 rolando/desviando, tonto/tonto2).
Identidade: todos magrinhos na proporcao do
Darkness, rosto limpo, uma skin, sem raposa;
Darkness cabelao cacheado roxo, bigode+cavanhaque,
lapis/sombra, maos sempre em garra aberta (folha
de reparo linha 7), nunca punho, sem bola roxa;
Batuta barba/degrade/alargador/tatuagem/regata e
bermuda pretas; Nuscas verde/oliva sem computador/
casaco/touca; Alex bandana azul, camiseta preta
lisa sem METAL, sem paleto/chapeu; Piu azul, bone
pra tras, cordao dourado reto centrado, sem
teclado/nota; Mushi vermelha lisa, sem avental,
sem raio azul.

Quadros contaminados das folhas (personagem trocado
na linha esquiva/tonto) foram rejeitados e trocados
pelos da folha de reparo. Derivacoes pontuais
honestas, declaradas: Batuta esquiva2 = quadro de
reparo com a regata verde recolorida pra preta por
codigo (pose/identidade dele, so a cor da regata);
Alex esquiva2 = esquiva dele girada por codigo,
esquiva3 = dash4 dele (ajoelhado), esquiva4 =
dash3 dele (salto pra tras), tonto = tonto2 dele
espelhado; Nuscas tonto2 = tonto dele espelhado
(o quadro gerado tinha rosto sem barba); Piu
bloquear3 = bloquear dele repetido (o quadro
gerado tinha barba/tatuagem do Batuta). O resto e
quadro desenhado direto da folha.

Recorte por flood-fill de gradiente por linha
(mesmo metodo da 0.150.0), 6 componentes principais
por linha, pedacos soltos no quadro dono, rotulo da
folha Nuscas/Alex fora, sombra do chao no fundo.
Altura em pe normalizada igual pros seis (434px,
referencia = quadros em pe da mesma folha, escala
uniforme igual a do idle/andar). Tela de cada pose
com altura comum pros seis = 440*fatorPose novo e
largura comum da acao por personagem, pes/base na
base da tela. Tiras corpo2-<acao>.png por
personagem gravadas em opcoes/desenho-novo-<nome>/
a partir dos quadros finais, pra compartilhar com
3DS/R36S.

Honestidade: desenho novo sao os quadros das
folhas; intermediarios dos clips e as derivacoes
pontuais acima seguem derivados por codigo. Nao e
desenho a mao quadro a quadro padrao KOF 2002 nem
100%. Backup de antes:
tools/sprites-antes-v151-corpo2.zip."""
import pathlib
import statistics

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OPCOES = RAIZ.parent / 'opcoes'
FOLHAS = {
    'S1': 'media-generation-create-one-new-sprite-'
          'animatio-0-07730d53-a34d-4cfc-a0a1-'
          '574e9d21e2ed.webp',
    'S2': 'media-generation-create-one-new-sprite-'
          'animatio-0-94f09dfc-55cd-406f-981d-'
          '05b312fc70b1.webp',
    'S3': 'media-generation-create-one-new-sprite-'
          'animatio-0-42b3a3e5-014d-47d5-b9d5-'
          'c2a373b6d3be.webp',
    'S4': 'media-generation-create-one-new-sprite-'
          'animatio-0-081c5c81-5a71-4105-870f-'
          '0a245f205ac7.webp'}
# personagem: (folha principal, linha inicial, pasta)
PRINCIPAL = {'darkness': ('S1', 0, 'guigo'),
             'mushi': ('S1', 4, 'mushi'),
             'batuta': ('S2', 0, 'rodolpho'),
             'piu': ('S2', 4, 'piu'),
             'nuscas': ('S3', 0, 'nuscas'),
             'alex': ('S3', 4, 'alex')}
ORDEM = ['darkness', 'batuta', 'nuscas', 'alex',
         'piu', 'mushi']
ALTURA_PE = 434
ACOES = ['correr', 'agachar-bloquear', 'virar-dash',
         'esquiva-tonto']
POSES_ACAO = {
    'correr': ['correr', 'correr2', 'correr3',
               'correr4', 'correr5', 'correr6'],
    'agachar-bloquear': ['agachar', 'agachar2',
                         'agachar3', 'bloquear2',
                         'bloquear', 'bloquear3'],
    'virar-dash': ['virar', 'virar2', 'dash', 'dash2',
                   'dash3', 'dash4'],
    'esquiva-tonto': ['esquiva', 'esquiva2',
                      'esquiva3', 'esquiva4',
                      'tonto', 'tonto2']}


def fundo_gradiente(a, passo=3):
    """Mesmo flood da 0.150.0 (componentes conexos
    do grafo de vizinhos com passo <=3)."""
    from scipy import sparse
    from scipy.sparse.csgraph import connected_components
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


_cache = {}


def quadros_linha(folha, linha):
    """6 quadros RGBA recortados da linha da folha."""
    if (folha, linha) in _cache:
        return _cache[(folha, linha)]
    im = Image.open(OPCOES / 'desenho-novo-corpo2' /
                    FOLHAS[folha]).convert('RGB')
    a = np.asarray(im)
    rh = a.shape[0] // 8
    strip = a[linha * rh:(linha + 1) * rh]
    m = ~fundo_gradiente(strip, passo=3)
    if folha == 'S3':
        m[:, :70] = False  # rotulo da folha
    m = ndimage.binary_closing(
        m, structure=np.ones((3, 3)))
    lab, n = ndimage.label(m)
    tamanhos = ndimage.sum(m, lab, range(1, n + 1))
    ordem = np.argsort(tamanhos)[::-1]
    principais = sorted(
        ordem[:6],
        key=lambda i: np.where(lab == i + 1)[1].mean())
    assert len(principais) == 6, (folha, linha)
    caixas = []
    for i in principais:
        ys, xs = np.where(lab == i + 1)
        caixas.append([xs.min(), xs.max(),
                       ys.min(), ys.max()])
    manter = {int(i) + 1 for i in principais}
    dono = {int(i) + 1: k for k, i in enumerate(principais)}
    for i in ordem[6:]:
        if tamanhos[i] < 40:
            continue
        ys, xs = np.where(lab == i + 1)
        if ys.max() - ys.min() < 14 and \
                xs.max() - xs.min() > 40:
            continue  # sombra do chao
        cx, cy = xs.mean(), ys.mean()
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
        rgba = np.dstack([strip, np.asarray(alfa)])
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros.append(crop.crop(caixa))
    _cache[(folha, linha)] = quadros
    return quadros


def recolorir_verde_preto(im):
    """Batuta esquiva2: regata verde do quadro de
    reparo vira preta preservando o sombreado."""
    a = np.asarray(im).astype(np.float32)
    r, g, b, alfa = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    verde = (g > b + 25) & (r - g < 35) & (r - g > -10) & (g < 170) & (alfa > 40)
    lum = (0.35 * r + 0.5 * g + 0.15 * b)
    for canal, fator in ((0, 0.32), (1, 0.32), (2, 0.36)):
        a[..., canal] = np.where(
            verde, lum * fator, a[..., canal])
    return Image.fromarray(a.astype(np.uint8))


def fontes(personagem):
    """pose -> (quadro RGBA, referencia em pe da
    folha de origem)."""
    folha, base, _ = PRINCIPAL[personagem]
    linhas = {acao: quadros_linha(folha, base + i)
              for i, acao in enumerate(ACOES)}
    # referencia em pe da folha principal: quadros
    # em pe (virar, virar2, bloquear2)
    ref = statistics.median([
        linhas['virar-dash'][0].height,
        linhas['virar-dash'][1].height,
        linhas['agachar-bloquear'][3].height])
    resultado = {}
    for acao in ACOES:
        for pose, quadro in zip(POSES_ACAO[acao],
                                linhas[acao]):
            resultado[pose] = (quadro, ref)

    def reparo(linha, poses, candidatos):
        quadros = quadros_linha('S4', linha)
        ref_r = statistics.median(
            [quadros[i].height for i in candidatos])
        for pose, i in poses.items():
            resultado[pose] = (quadros[i], ref_r)
        return quadros, ref_r

    if personagem == 'darkness':
        # esquiva/tonto e agachar/bloquear de garra
        # aberta da folha de reparo
        reparo(0, {p: i for i, p in enumerate(
            POSES_ACAO['esquiva-tonto'])}, [3, 5])
        reparo(6, {p: i for i, p in enumerate(
            POSES_ACAO['agachar-bloquear'])}, [3, 4, 5])
    elif personagem == 'mushi':
        # esquiva3/tonto/tonto2 do reparo (cabelo
        # preto curto); esquiva/esquiva2/esquiva4 da
        # folha principal ja estavam certos
        reparo(4, {'esquiva3': 2, 'tonto': 4,
                   'tonto2': 5}, [5])
    elif personagem == 'batuta':
        quadros, ref_r = reparo(
            1, {'esquiva': 0, 'esquiva3': 2,
                'esquiva4': 3, 'tonto': 4,
                'tonto2': 5}, [3, 5])
        resultado['esquiva2'] = (
            recolorir_verde_preto(quadros[1]), ref_r)
    elif personagem == 'nuscas':
        quadros, ref_r = reparo(
            2, {'esquiva': 0, 'esquiva2': 1,
                'esquiva3': 2, 'esquiva4': 3,
                'tonto': 4}, [3])
        resultado['tonto2'] = (
            quadros[4].transpose(Image.FLIP_LEFT_RIGHT),
            ref_r)
    elif personagem == 'alex':
        reparo(7, {'agachar': 0, 'agachar2': 1,
                   'bloquear2': 3, 'bloquear': 4,
                   'bloquear3': 5}, [3, 4, 5])
        quadros, ref_r = reparo(
            3, {'esquiva': 0, 'tonto2': 5}, [5])
        girada = quadros[0].rotate(
            -130, expand=True, resample=Image.BICUBIC)
        caixa = girada.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        resultado['esquiva2'] = (
            girada.crop(caixa), ref_r)
        resultado['tonto'] = (
            quadros[5].transpose(Image.FLIP_LEFT_RIGHT),
            ref_r)
        # esquiva3 = dash4 (ajoelhado, saida do
        # rolamento), esquiva4 = dash3 (salto pra tras)
        resultado['esquiva3'] = resultado['dash4']
        resultado['esquiva4'] = resultado['dash3']
    elif personagem == 'piu':
        # bloquear3 gerado tinha barba/tatuagem:
        # repete o bloquear desenhado dele
        resultado['bloquear3'] = resultado['bloquear']
    return resultado


def main():
    # 1) recorta e normaliza todos, mede a tela comum
    normalizados = {}
    for personagem in ORDEM:
        pasta = PRINCIPAL[personagem][2]
        normalizados[pasta] = {}
        for pose, (quadro, ref) in \
                fontes(personagem).items():
            escala = ALTURA_PE / ref
            novo = quadro.resize(
                (round(quadro.width * escala),
                 round(quadro.height * escala)),
                Image.LANCZOS)
            normalizados[pasta][pose] = novo
        print(personagem, 'ok')
    # altura de tela comum por pose (fatorPose)
    altura_tela = {}
    for acao in ACOES:
        for pose in POSES_ACAO[acao]:
            altura_tela[pose] = max(
                normalizados[PRINCIPAL[p][2]][pose].height
                for p in ORDEM) + 6
    # 2) grava sprites + tiras por personagem
    for personagem in ORDEM:
        pasta = PRINCIPAL[personagem][2]
        destino = (RAIZ / 'app/src/main/assets/sprites' /
                   pasta / 'skin1')
        largura = {}
        for acao in ACOES:
            largura[acao] = max(
                normalizados[pasta][pose].width
                for pose in POSES_ACAO[acao]) + 4
        for acao in ACOES:
            tira = Image.new(
                'RGB', (largura[acao] * 6,
                        max(altura_tela[p]
                            for p in POSES_ACAO[acao])),
                (42, 36, 56))
            for k, pose in enumerate(POSES_ACAO[acao]):
                novo = normalizados[pasta][pose]
                tela = Image.new(
                    'RGBA', (largura[acao],
                             altura_tela[pose]),
                    (0, 0, 0, 0))
                tela.paste(
                    novo,
                    ((largura[acao] - novo.width) // 2,
                     altura_tela[pose] - novo.height),
                    novo)
                tela.save(destino / f'{pose}.png')
                tira.paste(
                    tela, (k * largura[acao],
                           tira.height -
                           altura_tela[pose]), tela)
            tira.save(OPCOES / f'desenho-novo-{personagem}' /
                      f'corpo2-{acao}.png')
        print(f'{personagem} ({pasta}): larguras '
              f'{largura}')
    print('fatorPose (altura da tela/440):')
    for acao in ACOES:
        for pose in POSES_ACAO[acao]:
            print(f'  "{pose}" -> '
                  f'{altura_tela[pose] / 440:.3f}f'
                  f'  (tela {altura_tela[pose]})')


if __name__ == '__main__':
    main()
