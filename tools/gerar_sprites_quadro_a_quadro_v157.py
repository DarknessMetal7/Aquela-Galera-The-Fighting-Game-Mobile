#!/usr/bin/env python3
"""QUADRO A QUADRO RESTANTE (0.157.0) -- Mobile.

Auditoria pos-0.156.0 (433 clips, 6630 subquadros,
60,1% das transicoes entre subquadros repetem a
mesma pose com transformacao interpolada por codigo
-- inbetween derivado, nao desenho por tick):
- Seis lutadores: assinatura (idle/idle2/idle3 + 3
  poses) e corpo (andar/correr/pular/agachar/
  bloquear/virar/dash/esquiva/tonto/apanhar/cair,
  48 poses) ja eram desenho novo das folhas
  aprovadas D/D/D/D/C/E + corpo v150/v151, com
  derivacoes pontuais declaradas (Alex esquiva2-4/
  tonto, Nuscas tonto2, Piu bloquear3, Batuta
  esquiva2 recolorida, levantar = cair6 em todos).
  Restavam 10 poses antigas por personagem
  (soco/soco2/chute/chute2/especial/especial2/
  taunt/taunt2/vitoria/vitoria2), harmonizadas em
  cor mas com defeitos: Batuta musculoso, Nuscas
  especial/vitoria com janela de computador, Alex
  especial minusculo, Piu especial2 minusculo e
  cordao fora do centro, Darkness vitoria antiga.
- Sombra: so 18 desenhos (assinatura D 6 + corpo
  12) pra 65 poses; 47 variantes derivadas por
  inclinacao/escala, com duplicatas exatas
  (andar=virar, andar3=idle2=vitoria2, chute2=
  correr, d_garra=especial, d_guarda2=especial2,
  cair6=levantar).

Folhas novas geradas nesta leva (tools/folhas-v157/,
8 linhas x 6 quadros, conferidas visualmente com
zoom de rosto/maos/corpo contra o idle aprovado):
1. Sombra corpo inteiro: andar/correr/pular/
   agachar-bloquear/virar-dash/esquiva-tonto/
   apanhar/cair -- 48 quadros desenhados substituem
   as variantes derivadas do corpo dele.
2. Darkness+Batuta, 3. Nuscas+Alex, 4. Piu+Mushi:
   soco/chute/especial/taunt-vitoria por personagem
   (24 quadros cada); mapa pose -> quadro:
   soco2=f2 soco=f4 chute2=f2 chute=f4
   especial2=f2 especial=f4 taunt2=f1 taunt=f2
   vitoria2=f4 vitoria=f5 (Mushi soco=f3, palma
   aberta; o f4 dele fechou o punho).

Rejeicoes/contaminacoes conferidas e NAO aplicadas:
- Nuscas linha taunt/vitoria: f2/f4/f5/f6 vieram
  Alex; so f1 (taunt2) e f3 (vitoria2) sao Nuscas.
  taunt/vitoria dele viram a pose de assinatura
  aprovada n_chama no tamanho de tela da pose
  (mesmo recurso das levas v145/v147/v149; mata a
  janela de computador da vitoria antiga).
- Piu linha taunt/vitoria: f2-f6 vieram Mushi e o
  f1 veio sem bone; nenhum entra. taunt/taunt2/
  vitoria/vitoria2 do Piu seguem as antigas (o
  clip proprio dele ja usa p_aponta).
- Alex especial f6 veio Nuscas: fora (nao usado).
- Batuta taunt f1/f3 sem barba cheia: taunt2 dele
  segue a antiga; taunt=f2 (barba, apontando) entra.
  Vitoria/vitoria2 dele vieram cortadas na cintura
  pela borda da linha da folha: rejeitadas, seguem
  as antigas de corpo inteiro.
- Darkness veio de calca branca rasgada e garra
  metalica clara: recolorido por codigo (calca ->
  preta preservando o sombreado/rasgos, garra ->
  roxo-escuro), identidade/pose do desenho, so cor
  -- mesmo recurso da regata do Batuta na v151.
- Nuscas especial f4 veio de calca azul: recolorida
  pra cargo escura por codigo, so a cor.

Recorte por flood-fill de gradiente por linha
(mesmo metodo v150/v151/v156), 6 componentes
principais por linha, pedacos soltos (arco/folha/
nota/poeira) no quadro dono. Normalizacao: altura
em pe de referencia da folha -> 434px (proporcao
do Darkness, igual idle/andar), tela de cada pose
com altura 440*fatorPose ja existente, pes na base,
figura encolhida so se passar da tela da pose.
Nenhum nome de pose novo, nenhum clip/tick/caixa/
dano/frame data muda: so os arquivos PNG das poses
substituidas. PvP/replay/save/super 70/HUD/logo
intactos.

Honestidade: desenho novo sao os quadros das
folhas aplicados; os subquadros intermediarios dos
clips seguem derivados por codigo (dx/dy/escX/
escY/rot/ghost/smear + inbetween), as derivacoes
pontuais antigas seguem, e taunt/vitoria do Piu +
taunt2 do Batuta seguem poses antigas. Nao e
desenho a mao quadro a quadro padrao KOF 2002 nem
100%, nem igual ao video comprovado. Backup:
tools/sprites-antes-v157-quadro-a-quadro.zip.
"""
import pathlib
import statistics

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHAS = RAIZ / 'tools' / 'folhas-v157'
SPRITES = RAIZ / 'app/src/main/assets/sprites'
ALTURA_PE = 434

FOLHA = {
    'sombra': 'media-generation-create-one-new-sprite-'
              'animatio-0-3beac4d8-8490-49d3-847d-'
              '9120d075e635.webp',
    'darkness-batuta':
        'media-generation-create-one-new-sprite-'
        'animatio-0-9e2e99c4-0d4a-49ee-ac23-'
        '2fe0f89e1a87.webp',
    'nuscas-alex':
        'media-generation-create-one-new-sprite-'
        'animatio-0-f0d0dad6-b249-4d00-bec9-'
        '426379539fe5.webp',
    'piu-mushi':
        'media-generation-create-one-new-sprite-'
        'animatio-0-c9ca2a85-d1b8-4d83-a3de-'
        'a8b752984b20.webp'}

# fatorPose ja existente (MainActivity.kt)
FATOR = {
    'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
    'chute2': 0.96, 'especial': 0.97,
    'especial2': 0.97, 'taunt': 0.98, 'taunt2': 0.98,
    'vitoria': 1.0, 'vitoria2': 1.0,
    'andar': 1.0, 'andar2': 1.0, 'andar3': 1.0,
    'andar4': 1.0, 'andar5': 1.0, 'andar6': 1.0,
    'correr': 0.959, 'correr2': 0.964,
    'correr3': 0.966, 'correr4': 0.952,
    'correr5': 0.995, 'correr6': 0.932,
    'agachar': 0.875, 'agachar2': 0.914,
    'agachar3': 0.873, 'bloquear2': 1.036,
    'bloquear': 1.016, 'bloquear3': 1.007,
    'virar': 1.0, 'virar2': 1.016, 'dash': 0.805,
    'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850,
    'esquiva': 0.861, 'esquiva2': 0.907,
    'esquiva3': 0.927, 'esquiva4': 1.048,
    'tonto': 1.0, 'tonto2': 1.0,
    'pular3': 0.868, 'pular2': 0.986, 'pular': 0.939,
    'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973,
    'hit2': 0.952, 'hit3': 0.945, 'hit': 0.930,
    'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959,
    'cair3': 0.886, 'cair2': 0.766, 'cair4': 0.591,
    'cair': 0.484, 'cair5': 0.550, 'cair6': 0.805}

SOMBRA_LINHAS = [
    ['andar', 'andar2', 'andar3', 'andar4',
     'andar5', 'andar6'],
    ['correr', 'correr2', 'correr3', 'correr4',
     'correr5', 'correr6'],
    ['pular3', 'pular2', 'pular', 'pular4',
     'pular5', 'pular6'],
    ['agachar', 'agachar2', 'agachar3',
     'bloquear2', 'bloquear', 'bloquear3'],
    ['virar', 'virar2', 'dash', 'dash2',
     'dash3', 'dash4'],
    ['esquiva', 'esquiva2', 'esquiva3',
     'esquiva4', 'tonto', 'tonto2'],
    ['hit2', 'hit3', 'hit', 'hit4', 'hit5', 'hit6'],
    ['cair3', 'cair2', 'cair4', 'cair',
     'cair5', 'cair6']]


def fundo_gradiente(a, passo=3):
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
    im = Image.open(FOLHAS / FOLHA[folha]).convert('RGB')
    a = np.asarray(im)
    rh = a.shape[0] // 8
    strip = a[linha * rh:(linha + 1) * rh]
    m = ~fundo_gradiente(strip, passo=3)
    m = ndimage.binary_closing(
        m, structure=np.ones((3, 3)))
    lab, n = ndimage.label(m)
    tamanhos = ndimage.sum(m, lab, range(1, n + 1))
    ordem = np.argsort(tamanhos)[::-1]
    principais = sorted(
        ordem[:6],
        key=lambda i: np.where(lab == i + 1)[1].mean())
    assert len(principais) == 6, (folha, linha, n)
    caixas = []
    for i in principais:
        ys, xs = np.where(lab == i + 1)
        caixas.append([xs.min(), xs.max(),
                       ys.min(), ys.max()])
    manter = {int(i) + 1 for i in principais}
    dono = {int(i) + 1: k for k, i in enumerate(principais)}
    for i in ordem[6:]:
        if tamanhos[i] < 25:
            continue
        ys, xs = np.where(lab == i + 1)
        if ys.max() - ys.min() < 14 and \
                xs.max() - xs.min() > 40:
            continue  # sombra do chao
        cx, cy = xs.mean(), ys.mean()
        # dono = quadro cuja caixa (expandida 25px)
        # contem o centro do pedaco; pedaco acima do
        # topo do quadro e vazamento da linha de cima
        # da folha (sapato do vizinho) e fica fora --
        # arco/folha/nota longe do corpo tambem fica
        # fora, pra ponta visual nao passar da hitbox
        for k, (x0, x1, y0, y1) in enumerate(caixas):
            if x0 - 25 <= cx <= x1 + 25 and \
                    y0 - 10 <= cy <= y1 + 25:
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
        # sombra eliptica do chao: escuro neutro na
        # faixa de baixo sai (o jogo desenha a sombra)
        h = rgba.shape[0]
        faixa = np.zeros((h, rgba.shape[1]), bool)
        faixa[int(h * 0.90):, :] = True
        escuro = ((rgba[..., 0] < 40) &
                  (rgba[..., 1] < 40) &
                  (rgba[..., 2] < 46))
        rgba[faixa & escuro, 3] = 0
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros.append(crop.crop(caixa))
    _cache[(folha, linha)] = quadros
    return quadros


def recolorir_darkness(im):
    """Calca branca -> preta e garra metalica clara
    -> roxo-escuro, preservando sombreado/alfa.
    Claro e pouco saturado = calca/garra; pele e
    saturada (laranja) e fica, cabelo roxo fica."""
    a = np.asarray(im).astype(np.float32)
    r, g, b, alfa = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    claro = (mx > 105) & (mx - mn < 42) & (alfa > 40)
    lum = 0.35 * r + 0.5 * g + 0.15 * b
    h = a.shape[0]
    baixo = np.zeros_like(claro)
    baixo[int(h * 0.42):, :] = True
    calca = claro & baixo
    garra = claro & ~baixo
    for canal, fator in ((0, 0.16), (1, 0.15), (2, 0.20)):
        a[..., canal] = np.where(
            calca, 14 + lum * fator, a[..., canal])
    for canal, fator in ((0, 0.30), (1, 0.22), (2, 0.42)):
        a[..., canal] = np.where(
            garra, 10 + lum * fator, a[..., canal])
    return Image.fromarray(a.astype(np.uint8))


def recolorir_calca_azul(im):
    """Nuscas especial: calca azul -> cargo escura."""
    a = np.asarray(im).astype(np.float32)
    r, g, b, alfa = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    h = a.shape[0]
    baixo = np.zeros(r.shape, bool)
    baixo[int(h * 0.35):, :] = True
    azul = (b > r + 18) & (b > g + 8) & baixo & (alfa > 40)
    lum = 0.35 * r + 0.5 * g + 0.15 * b
    for canal, fator in ((0, 0.42), (1, 0.44), (2, 0.48)):
        a[..., canal] = np.where(
            azul, lum * fator, a[..., canal])
    return Image.fromarray(a.astype(np.uint8))


def gravar(pasta, pose, figura):
    altura_tela = round(440 * FATOR.get(pose, 1.0))
    if figura.height > altura_tela:
        nova_w = max(1, round(
            figura.width * altura_tela / figura.height))
        figura = figura.resize(
            (nova_w, altura_tela), Image.LANCZOS)
    largura = figura.width + 4
    tela = Image.new('RGBA', (largura, altura_tela),
                     (0, 0, 0, 0))
    tela.paste(figura,
               ((largura - figura.width) // 2,
                altura_tela - figura.height), figura)
    tela.save(SPRITES / pasta / 'skin1' / f'{pose}.png')
    return tela.size


def aplicar(pasta, poses_quadros, ref_altura,
            transformar=None):
    escala = ALTURA_PE / ref_altura
    gravadas = []
    for pose, quadro in poses_quadros.items():
        if transformar:
            quadro = transformar(pose, quadro)
        novo = quadro.resize(
            (max(1, round(quadro.width * escala)),
             max(1, round(quadro.height * escala))),
            Image.LANCZOS)
        gravadas.append((pose, gravar(pasta, pose, novo)))
    print(pasta, 'ref', round(ref_altura, 1),
          'escala', round(escala, 3), gravadas)
    return [p for p, _ in gravadas]


def main():
    total = {}
    # ---- Sombra: 48 quadros de corpo desenhados ----
    linhas = [quadros_linha('sombra', i) for i in range(8)]
    # referencia em pe: virar2 + bloquear/bloquear3
    ref = statistics.median([
        linhas[4][1].height, linhas[3][4].height,
        linhas[3][5].height])
    poses = {}
    for poses_linha, quadros in zip(SOMBRA_LINHAS, linhas):
        poses.update(zip(poses_linha, quadros))
    assert len(poses) == 48
    total['sombra'] = aplicar('sombra', poses, ref)

    # ---- Seis: soco/chute/especial/taunt/vitoria ----
    # (folha, linha inicial, pasta, excecoes)
    pares = [
        ('darkness-batuta', 0, 'guigo', {}),
        ('darkness-batuta', 4, 'rodolpho',
         {'sem': ['taunt2', 'vitoria', 'vitoria2']}),
        ('nuscas-alex', 0, 'nuscas',
         {'sem': ['taunt', 'vitoria']}),
        ('nuscas-alex', 4, 'alex', {}),
        ('piu-mushi', 0, 'piu',
         {'sem': ['taunt', 'taunt2', 'vitoria', 'vitoria2']}),
        ('piu-mushi', 4, 'mushi', {'soco_f3': True}),
    ]
    for folha, base, pasta, exc in pares:
        ls = [quadros_linha(folha, base + i)
              for i in range(4)]
        # referencia em pe: guarda do soco (f1/f2) e
        # taunt2/vitoria2 quando sao do personagem
        candidatos = [ls[0][0].height, ls[0][1].height,
                      ls[1][0].height]
        if pasta not in ('nuscas', 'piu'):
            candidatos += [ls[3][0].height,
                           ls[3][3].height]
        ref = statistics.median(candidatos)
        mapa = {
            'soco2': ls[0][1],
            'soco': ls[0][2] if exc.get('soco_f3')
                    else ls[0][3],
            'chute2': ls[1][1], 'chute': ls[1][3],
            'especial2': ls[2][1], 'especial': ls[2][3],
            'taunt2': ls[3][0], 'taunt': ls[3][1],
            'vitoria2': ls[3][3], 'vitoria': ls[3][4],
        }
        for pose in exc.get('sem', []):
            mapa.pop(pose, None)
        if pasta == 'nuscas':
            # f4 da linha e Alex contaminado; o f3
            # (retorno em pe dele) e o vitoria2
            mapa['vitoria2'] = ls[3][2]

        def transformar(pose, quadro, pasta=pasta):
            if pasta == 'guigo':
                return recolorir_darkness(quadro)
            if pasta == 'nuscas' and pose == 'especial':
                return recolorir_calca_azul(quadro)
            return quadro

        total[pasta] = aplicar(pasta, mapa, ref,
                               transformar)

    # Nuscas taunt/vitoria: assinatura aprovada
    # n_chama no tamanho de tela da pose (mata a
    # janela de computador; nao e desenho novo)
    assinatura = Image.open(
        SPRITES / 'nuscas/skin1/n_chama.png')
    caixa = assinatura.getchannel('A').point(
        lambda v: 255 if v > 40 else 0).getbbox()
    figura = assinatura.crop(caixa)
    for pose in ('taunt', 'vitoria'):
        print('nuscas', pose, gravar('nuscas', pose, figura))
    total['nuscas'] += ['taunt', 'vitoria']

    print('TOTAL poses gravadas:',
          {k: len(v) for k, v in total.items()},
          sum(len(v) for v in total.values()))


if __name__ == '__main__':
    main()
