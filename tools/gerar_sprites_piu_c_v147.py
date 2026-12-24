#!/usr/bin/env python3
"""DESENHO NOVO DO PIU -- OPCAO C (0.147.0).

O Guigo aprovou em 2026-12-19 21:47 a opcao C da
folha A-E do Piu (5/6, sombras mais profundas,
um pouco mais escura/contrastada -- respeitar
C, nao converter pra D): assinatura relaxada/
boba apontando o dedo de maos livres ->
preparacao agachado armando o soco -> golpe
saindo com nota musical no punho -> golpe
ativo com rastro de notas -> retorno -> guarda;
bone azul/branco pra tras, camiseta e jeans
azuis, CORDAO DOURADO RETO, simetrico e
centrado com pingente no centro do peito em
todos os quadros (nunca torto, sem embleminha
na manga), nota musical SO nos quadros do
golpe, nenhum teclado grudado no corpo,
magrinho na proporcao do Darkness, rosto
limpo, uma skin so, sem raposa. Este script:

1. Recorta os 6 quadros da folha C
   (../opcoes/desenho-novo-piu/
   opcao-c-piu-quadro-a-quadro.png) por
   flood-fill de gradiente a partir da borda do
   segmento (passo vizinho <=3). Vaos cercados
   pela figura (entre as pernas) ganham semente
   de flood. Buracos pequenos (<150px) tapados,
   linha do topo da folha e sombra do chao fora,
   componentes soltos fora. Mesma escala da
   folha pros 6 (altura da assinatura -> 440,
   pes na base): p_aponta=assinatura,
   idle2=preparacao, p_soco=golpe saindo,
   p_rastro=golpe ativo, idle3=retorno,
   idle=guarda. Os quadros do golpe ganham
   ancora propria (enche transparente na
   frente, corpo nao encolhe) pra ponta da
   nota/rastro cair perto da frente da hitbox
   atual do soco (HIT_SOCO frente +114).
2. Nas poses restantes dele, limpa o que o
   Guigo tirou do Piu e harmoniza pra paleta C
   (azul profundo da folha: mediana medida
   (27,63,108) contra (41,87,185) do azul
   antigo):
   - especial (teclado grudado + notas): vira o
     quadro p_rastro da folha C no mesmo
     tamanho de tela (teclado fora de tudo);
   - especial2 (notas em volta): vira o quadro
     p_soco da folha C no mesmo tamanho;
   - chute2: componentes soltos das notas
     apagados (alfa zerado so neles);
   - embleminha/faixa clara da manga
     (componentes claros alongados no tronco):
     repintado por difusao do tecido azul ao
     redor (alfa/silhueta/rosto intactos);
   - paleta C: gamma de sombra profunda +
     azul saturado remapeado pro azul profundo
     da folha, despill na borda, alfa/dimensoes
     intactos.
   Honestidade: essas poses seguem recombinacao
   fina das poses aprovadas com limpeza de cor,
   nao desenho novo; desenho novo mesmo sao os
   6 quadros da folha C (cordao reto garantido
   neles; nas restantes o cordao antigo segue
   como estava, so harmonizado).

Backup das 30 poses de antes:
tools/sprites-piu-antes-v147-piu-c.zip.
So o Piu (pasta piu): os outros cinco
lutadores nao sao tocados.
"""
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-piu' /
         'opcao-c-piu-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/piu/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha C 2048x308
# (fronteiras nos vaos de fundo entre os quadros;
# a fronteira 1425 corta so o fim do rastro de
# notas do golpe ativo, nao corpo)
SEGMENTOS = [(150, 419), (419, 615), (615, 1015),
             (1015, 1425), (1425, 1680), (1680, 2040)]
NOMES = ['p_aponta', 'idle2', 'p_soco',
         'p_rastro', 'idle3', 'idle']
# sementes dentro dos vaos cercados pela figura
# (coordenadas da folha; entre as pernas)
SEMENTES = [[(270, 240)], [(520, 250)],
            [(760, 260)], [(1120, 260)],
            [(1520, 250)], [(1880, 240)]]
# transparente na frente pra ancorar a ponta da
# nota/rastro perto da frente da hitbox do soco,
# sem encolher o corpo (medido no teste v147)
ANCORA_FRENTE = {'p_soco': 250, 'p_rastro': 230}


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
        # do segmento (pe do retorno no rastro, fim
        # do rastro no retorno): fora
        for i in list(manter):
            ys, xs = np.where(lab == i)
            if len(ys) < tamanhos[maior - 1] * 0.08 and (
                    (xs.min() <= 2 and xs.max() < 80) or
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
    escala = ALTURA / quadros['p_aponta'].height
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


def limpar_embleminha(im):
    """Tira a faixa clara/embleminha da manga das
    poses restantes: componentes claros de baixa
    saturacao, alongados, no tronco/manga viram
    tecido azul por difusao das bordas. Retorna
    (imagem, pixels limpos)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, alfa = a[..., :3], a[..., 3]
    h = a.shape[0]
    mx, mn = rgb.max(2), rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    cand = (alfa > 200) & (mx > 150) & (sat < 0.22)
    lab, n = ndimage.label(cand)
    mascara = np.zeros_like(cand)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(ys) < 40:
            continue
        cy = ys.mean() / h
        larg = xs.max() - xs.min() + 1
        alt = ys.max() - ys.min() + 1
        # faixa da manga: tronco alto, bem mais
        # larga que alta; fora rosto/dentes/tenis
        if 0.14 <= cy <= 0.42 and larg >= 3 * alt \
                and larg >= 30:
            mascara[lab == i] = True
    limpos = int(mascara.sum())
    if mascara.any():
        dil = ndimage.binary_dilation(
            mascara, structure=np.ones((5, 5)))
        mascara = dil & (alfa > 200) & (sat < 0.35) \
            & (mx > 110)
        limpos = int(mascara.sum())
        # difusao: o tecido azul ao redor preenche
        # a faixa, interpolando cima/baixo e
        # esquerda/direita pra acompanhar a dobra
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
                        else np.array([30., 60., 110.])
                    cor_baixo = base[baixo, j] \
                        if baixo < m.shape[0] \
                        else cor_cima
                    for k, i in enumerate(g):
                        f = (k + 1) / (len(g) + 1)
                        t[i, j] = (cor_cima * (1 - f) +
                                   cor_baixo * f)
            trabalho = t if eixo == 0 else t.transpose(1, 0, 2)
        rgb = np.where(mascara[..., None], trabalho, rgb)
    saida = np.dstack([np.clip(rgb, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), limpos


def harmonizar_c(im):
    """Paleta C: sombra profunda (gamma) e azul
    saturado remapeado pro azul profundo da
    folha, preservando alfa. Retorna (imagem,
    pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    # gamma de sombra profunda da opcao C
    novo = 255.0 * np.power(np.clip(rgb, 0, 255) / 255.0, 1.10)
    # azul antigo (vivo) -> azul profundo da folha
    azul = (novo[..., 2] > novo[..., 0] + 35) & \
        (novo[..., 2] > 55) & (alfa > 0)
    fator = np.array([0.82, 0.80, 0.64], np.float32)
    novo = np.where(azul[..., None], novo * fator, novo)
    # despill na borda
    borda = (alfa > 0) & (alfa < 210)
    luma = (0.299 * novo[..., 0] + 0.587 * novo[..., 1]
            + 0.114 * novo[..., 2])[..., None]
    novo = np.where(borda[..., None],
                    luma + (novo - luma) * 0.65, novo)
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def apagar_notas_soltas(im):
    """chute2: apaga os componentes soltos (notas
    longe do corpo), mantendo o corpo e as
    dimensoes. Retorna (imagem, pixels apagados)."""
    a = np.asarray(im.convert('RGBA')).copy()
    m = a[..., 3] > 40
    lab, n = ndimage.label(m)
    tamanhos = ndimage.sum(m, lab, range(1, n + 1))
    maior = int(np.argmax(tamanhos)) + 1
    soltos = np.isin(lab, [i + 1 for i in range(n)
                           if i + 1 != maior])
    apagados = int(soltos.sum())
    a[soltos] = 0
    return Image.fromarray(a), apagados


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
          '(quadro C, sem teclado/nota solta)')


def main():
    quadros = normalizar(recortar_quadros())
    for nome, img in quadros.items():
        img.save(DESTINO / f'{nome}.png')
        print(f'{nome}.png {img.width}x{img.height} '
              '(quadro novo da folha C)')
    # especial/especial2: teclado e notas fora;
    # viram os quadros do golpe da folha C
    encaixar(quadros['p_rastro'], 'especial')
    encaixar(quadros['p_soco'], 'especial2')
    total_limpos = total_harm = total_notas = 0
    restantes = 0
    for caminho in sorted(DESTINO.glob('*.png')):
        if caminho.stem in NOMES or \
                caminho.stem in ('especial', 'especial2'):
            continue
        restantes += 1
        img = Image.open(caminho)
        if caminho.stem == 'chute2':
            img, apagados = apagar_notas_soltas(img)
            total_notas += apagados
            print(f'chute2.png: {apagados} pixels de '
                  'notas soltas apagados')
        img, limpos = limpar_embleminha(img)
        img, mudados = harmonizar_c(img)
        img.save(caminho)
        total_limpos += limpos
        total_harm += mudados
        print(f'{caminho.name}: {limpos} pixels de '
              f'embleminha limpos, {mudados} '
              'harmonizados pra paleta C')
    print(f'total: {total_limpos} pixels de '
          f'embleminha limpos, {total_notas} de notas '
          f'soltas apagados e {total_harm} '
          f'harmonizados nas {restantes} poses '
          'restantes do Piu')


if __name__ == '__main__':
    main()
