#!/usr/bin/env python3
"""SOMBRA LETRA D + CORPO INTEIRO (0.156.0).

Folha D aprovada pelo Guigo em 2026-12-20
(../opcoes/desenho-novo-sombra/
opcao-d-sombra-quadro-a-quadro.png, 6 poses de
assinatura: capuz escuro, rosto preto, olhos
vermelhos, magrinho na proporcao do Darkness,
maos sempre em garra, uma skin so, sem raposa e
sem bola roxa) + duas folhas de corpo geradas na
mesma direcao D e conferidas visualmente
(corpo-sombra-d-a.png: andar/correr/pular/
agachar/bloquear/dash; corpo-sombra-d-b.png:
apanhar/cair voando/caido/levantar/tonto/
esquiva), 6 poses cada.

Desenho novo mesmo: 6 poses da folha D + 12 poses
de corpo = 18 poses. As demais poses da pasta
sombra/skin1 (variantes andar2-6, correr2-6,
hit2-6, cair3-6, esquiva2-4, dash2-4, virar,
taunt/vitoria/soco/chute/especial de reserva)
sao DERIVADAS dessas 18 por inclinacao/escala
suave em torno dos pes (recombinacao fina, igual
ao resto do elenco): nao e desenho novo quadro a
quadro padrao KOF 2002 nem 100%.

Recorte por flood de gradiente a partir da borda
(passo vizinho <=3, mesmo metodo das folhas
D/C/E e do corpo v150/v151): a sombra do chao e
as linhas separadoras ficam no fundo. Cada folha
usa UMA escala (altura em pe de referencia ->
438px) pra proporcao nao saltar entre poses.
Tela de cada pose com altura 440*fatorPose(pose)
(fatorPose ja existente no MainActivity.kt, nomes
de pose iguais aos do Darkness) e pes na base:
a escala desenhada fica uniforme, sem encolher o
corpo no cair/agachar.

Destino: app/src/main/assets/sprites/sombra/
skin1/ com 65 poses (mesma contagem dos outros
seis). Nenhum sprite dos seis e tocado.
"""
import pathlib

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage, sparse
from scipy.sparse.csgraph import connected_components

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OPCOES = RAIZ.parent / 'opcoes' / 'desenho-novo-sombra'
DESTINO = (RAIZ / 'app/src/main/assets/sprites' /
           'sombra' / 'skin1')
ALTURA_PE = 438

# fatorPose ja existente (MainActivity.kt)
FATOR = {
    'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
    'chute2': 0.96, 'especial': 0.97,
    'especial2': 0.97, 'taunt': 0.98, 'taunt2': 0.98,
    'correr': 0.959, 'correr2': 0.964,
    'correr3': 0.966, 'correr4': 0.952,
    'correr5': 0.995, 'correr6': 0.932,
    'agachar': 0.875, 'agachar2': 0.914,
    'agachar3': 0.873, 'bloquear': 1.016,
    'bloquear2': 1.036, 'bloquear3': 1.007,
    'virar': 1.0, 'virar2': 1.016, 'dash': 0.805,
    'dash2': 0.832, 'dash3': 0.970, 'dash4': 0.850,
    'esquiva': 0.861, 'esquiva2': 0.907,
    'esquiva3': 0.927, 'esquiva4': 1.048,
    'pular3': 0.868, 'pular2': 0.986, 'pular': 0.939,
    'pular4': 1.009, 'pular5': 0.816, 'pular6': 0.973,
    'hit2': 0.952, 'hit3': 0.945, 'hit': 0.930,
    'hit4': 0.932, 'hit5': 0.864, 'hit6': 0.959,
    'cair3': 0.886, 'cair2': 0.766, 'cair4': 0.591,
    'cair': 0.484, 'cair5': 0.550, 'cair6': 0.805,
    'levantar': 0.805, 'd_guarda2': 0.97,
    'd_garra': 0.97,
}


def fundo_gradiente(a, passo=3):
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


SEPARADORES = {
    'opcao-d-sombra-quadro-a-quadro.png':
        [124, 417, 717, 1025, 1440, 1755, 2048],
    'corpo-sombra-d-a.png':
        [0, 301, 666, 1003, 1308, 1594, 2048],
    'corpo-sombra-d-b.png':
        [0, 333, 684, 1057, 1403, 1706, 2048],
}


def recortar_folha(caminho, rotulo_fora=0):
    """6 quadros RGBA, um por celula da folha (os
    separadores verticais ficam fora; sem isso o
    arco roxo da garra ligava a folha inteira)."""
    im = Image.open(caminho).convert('RGB')
    a = np.asarray(im)
    seps = SEPARADORES[pathlib.Path(caminho).name]
    quadros = []
    for k in range(6):
        x0, x1 = seps[k] + 2, seps[k + 1] - 2
        celula = a[:, x0:x1]
        m = ~fundo_gradiente(celula, passo=3)
        m = ndimage.binary_closing(
            m, structure=np.ones((3, 3)))
        lab, n = ndimage.label(m)
        tamanhos = ndimage.sum(m, lab, range(1, n + 1))
        maior = tamanhos.max()
        manter = [i + 1 for i, t in enumerate(tamanhos)
                  if t >= max(40, maior * 0.02)]
        mascara = np.isin(lab, manter)
        alfa = Image.fromarray(
            (mascara * 255).astype(np.uint8)).filter(
                ImageFilter.GaussianBlur(0.7))
        rgba = np.dstack([celula, np.asarray(alfa)])
        # sombra eliptica do chao da folha: roxo
        # quase preto na faixa de baixo (o jogo ja
        # desenha a sombra do lutador); pes/pele e
        # faixa das pernas sao mais claros e ficam
        h = rgba.shape[0]
        faixa = np.zeros((h, rgba.shape[1]), bool)
        faixa[int(h * 0.88):, :] = True
        escuro = ((rgba[..., 0] < 34) &
                  (rgba[..., 1] < 24) &
                  (rgba[..., 2] < 58))
        rgba[faixa & escuro, 3] = 0
        crop = Image.fromarray(rgba)
        caixa = crop.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        quadros.append(crop.crop(caixa))
    return quadros


def escalar(quadros, ref_idx):
    escala = ALTURA_PE / quadros[ref_idx].height
    return [q.resize((max(1, round(q.width * escala)),
                      max(1, round(q.height * escala))),
                     Image.LANCZOS) for q in quadros], escala


def derivar(base, rot=0.0, esc_y=1.0):
    """Variante derivada: inclinacao/escala suave em
    torno dos pes (centro da base), sem deformar o
    rosto alem do giro inteiro da figura."""
    if rot == 0.0 and esc_y == 1.0:
        return base.copy()
    img = base
    if esc_y != 1.0:
        img = img.resize(
            (img.width, max(1, round(img.height * esc_y))),
            Image.LANCZOS)
    if rot != 0.0:
        img = img.rotate(rot, resample=Image.BICUBIC,
                         center=(img.width / 2, img.height))
        caixa = img.getchannel('A').point(
            lambda v: 255 if v > 40 else 0).getbbox()
        if caixa:
            img = img.crop(caixa)
    return img


def gravar(pose, figura):
    altura_tela = round(440 * FATOR.get(pose, 1.0))
    largura = figura.width + 4
    tela = Image.new('RGBA', (largura, altura_tela),
                     (0, 0, 0, 0))
    y = altura_tela - figura.height
    if y < 0:  # figura mais alta que a tela: encolhe
        # so o suficiente pra caber (poses baixas com
        # figura em pe de reserva)
        nova_h = altura_tela
        nova_w = max(1, round(figura.width * nova_h /
                              figura.height))
        figura = figura.resize((nova_w, nova_h),
                               Image.LANCZOS)
        largura = nova_w + 4
        tela = Image.new('RGBA', (largura, altura_tela),
                         (0, 0, 0, 0))
        y = 0
    # garra: os arcos roxos ocupam a direita da
    # tela; ancora o CORPO perto do centro (igual
    # ao ajuste de ancora do d_garra do Darkness)
    pad_esq = 160 if pose in ('d_garra', 'especial') else 0
    if pad_esq:
        nova = Image.new('RGBA',
                         (largura + pad_esq, altura_tela),
                         (0, 0, 0, 0))
        nova.paste(figura, (pad_esq + 2, y), figura)
        tela = nova
    else:
        tela.paste(figura,
                   ((largura - figura.width) // 2, y),
                   figura)
    tela.save(DESTINO / f'{pose}.png')
    return tela.size


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    # folha D aprovada: letra D fora (x<170)
    ass = recortar_folha(
        OPCOES / 'opcao-d-sombra-quadro-a-quadro.png',
        rotulo_fora=170)
    ass, esc_a = escalar(ass, 0)  # q1 em pe = referencia
    # folhas de corpo geradas tem escala um pouco
    # diferente por celula (levantar/dash maiores):
    # cada pose desenhada normaliza pra altura da
    # postura, na proporcao do Darkness em pe
    corpo_a = recortar_folha(OPCOES / 'corpo-sombra-d-a.png')
    alvos_a = [438, 410, 430, 360, 430, 340]
    corpo_a = [q.resize(
        (max(1, round(q.width * alvo / q.height)), alvo),
        Image.LANCZOS)
        for q, alvo in zip(corpo_a, alvos_a)]
    corpo_b = recortar_folha(OPCOES / 'corpo-sombra-d-b.png')
    alvos_b = [410, 380, 170, 300, 438, 300]
    corpo_b = [q.resize(
        (max(1, round(q.width * alvo / q.height)), alvo),
        Image.LANCZOS)
        for q, alvo in zip(corpo_b, alvos_b)]
    print(f'escala assinatura {esc_a:.3f}')
    for nome, qs in (('assinatura', ass),
                     ('corpoA', corpo_a), ('corpoB', corpo_b)):
        print(nome, [f'{q.width}x{q.height}' for q in qs])

    # poses desenhadas (18) e derivadas
    # assinatura D: q1..q6
    s1, s2, s3, s4, s5, s6 = ass
    # corpo A: andar correr pular agachar bloquear dash
    andar, correr, pular, agachar, bloquear, dash = corpo_a
    # corpo B: apanhar cair-voando caido levantar
    #          tonto esquiva
    hit, cair_voo, caido, levantar, tonto, esquiva = corpo_b

    poses = {
        # assinatura (desenho novo D)
        'idle': s1, 'idle2': s6, 'idle3': s3,
        'd_guarda2': s5, 'd_garra': s4, 'd_cruzado2': s2,
        'vitoria': s5, 'vitoria2': s6,
        'taunt': s2, 'taunt2': s3,
        # reserva de golpe (na luta o golpe e do
        # estilo copiado; isto so cobre fallback)
        'soco': s5, 'soco2': s3, 'especial': s4,
        'especial2': s5, 'chute': dash, 'chute2': correr,
        # corpo desenhado
        'andar': andar, 'correr': correr, 'pular': pular,
        'agachar': agachar, 'bloquear': bloquear,
        'dash': dash, 'hit': hit, 'cair2': cair_voo,
        'cair': caido, 'levantar': levantar,
        'tonto': tonto, 'esquiva': esquiva,
        # derivadas (inclinacao/escala suaves)
        'andar2': derivar(andar, rot=-2.0),
        'andar3': s6,
        'andar4': derivar(andar, rot=2.0),
        'andar5': derivar(s6, rot=-2.0),
        'andar6': derivar(andar, rot=1.0, esc_y=0.99),
        'correr2': derivar(correr, rot=-2.5),
        'correr3': dash,
        'correr4': derivar(correr, rot=2.5),
        'correr5': derivar(dash, rot=-2.0),
        'correr6': derivar(correr, esc_y=0.97),
        'pular3': agachar, 'pular2': derivar(pular, rot=-2.0),
        'pular4': derivar(pular, rot=3.0),
        'pular5': derivar(agachar, esc_y=0.95),
        'pular6': s3,
        'agachar2': derivar(agachar, esc_y=1.04),
        'agachar3': derivar(agachar, esc_y=0.96),
        'bloquear2': derivar(bloquear, rot=-1.5),
        'bloquear3': derivar(bloquear, rot=1.5),
        'dash2': derivar(dash, rot=-2.0),
        'dash3': derivar(esquiva, rot=2.0),
        'dash4': derivar(agachar, rot=3.0),
        'esquiva2': derivar(esquiva, rot=-4.0),
        'esquiva3': dash,
        'esquiva4': s3,
        'tonto2': derivar(tonto, rot=3.0),
        'virar': andar, 'virar2': s1,
        'hit2': derivar(hit, rot=-2.0),
        'hit3': cair_voo,
        'hit4': derivar(cair_voo, rot=3.0),
        'hit5': derivar(agachar, rot=4.0),
        'hit6': s3,
        'cair3': hit,
        'cair4': derivar(caido, esc_y=1.05),
        'cair5': derivar(levantar, esc_y=0.92),
        'cair6': levantar,
    }
    assert len(poses) == 65, len(poses)
    for pose, figura in sorted(poses.items()):
        print(pose, gravar(pose, figura))
    print(f'{len(poses)} poses gravadas em {DESTINO}')


if __name__ == '__main__':
    main()
