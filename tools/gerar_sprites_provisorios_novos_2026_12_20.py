#!/usr/bin/env python3
"""Sprites PROVISORIOS dos 5 novos lutadores (2026-12-20).

Sem foto local nem folha A-E aprovada: NAO e rosto/likeness
definitivo de ninguem. Cada pacote deriva dos frames de um
lutador existente apenas como base de animacao, com:
- paleta propria (roupa/cabelo/acessorio remapeados pela
  luminancia, sombreado preservado);
- silhueta ajustada (Jonathan largo/gordinho, Rafael
  estreito/magrao, demais perto da proporcao do elenco);
- rosto pixelado (cluster de pele da cabeca) pra nao
  reutilizar o rosto do amigo-base como se fosse o novo.
Intermediarios derivados declarados: nao e desenho a mao
quadro a quadro padrao KOF. Trocar tudo quando o Guigo
aprovar a folha A-E de cada um, um de cada vez.

65 PNGs por lutador: 62 poses comuns (mesmos nomes dos
atuais) + 3 de assinatura com prefixo proprio.
"""
import colorsys
import pathlib
from collections import deque

import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPRITES = RAIZ / 'app/src/main/assets/sprites'

# pasta nova -> (base, cor alvo RGB, fator largura silhueta,
#               renomeio das 3 poses de assinatura)
NOVOS = {
    'joao': ('nuscas', (32, 178, 170), 0.97, {
        'n_chama': 'js_placa', 'n_giro_alto': 'js_upgrade',
        'n_giro_baixo': 'js_diagnostico'}),
    'jonathan': ('mushi', (242, 108, 18), 1.20, {
        'm_agarra': 'jc_abraco', 'm_judo': 'jc_turno',
        'm_palma': 'jc_pisada'}),
    'rafael': ('alex', (196, 64, 210), 0.84, {
        'a_aponta': 'rn_fala', 'a_corte': 'rn_compasso',
        'a_sumico': 'rn_cutucada'}),
    'gil': ('piu', (74, 200, 84), 1.00, {
        'p_aponta': 'gm_ritmo', 'p_rastro': 'gm_passo',
        'p_soco': 'gm_subida'}),
    'pv': ('rodolpho', (228, 48, 52), 0.95, {
        'b_carga': 'pv_acelerado', 'b_punho': 'pv_marcha',
        'b_retorno': 'pv_corte'}),
}


def mascara_pele(arr):
    r, g, b, a = (arr[:, :, i].astype(float) / 255
                  for i in range(4))
    return (a > 0.16) & (r > 0.30) & (r > g) & (g > b) & \
        (g / np.maximum(r, 1e-6) > 0.52) & \
        (g / np.maximum(r, 1e-6) < 0.94) & \
        (b / np.maximum(r, 1e-6) > 0.32) & \
        (b / np.maximum(r, 1e-6) < 0.88) & (r - b > 0.05)


def pixelar_rosto(im):
    """Pixeliza a cabeca pra nao reutilizar rosto de
    amigo: em pe, caixa no topo do sprite centrada nos
    pixels opacos das primeiras linhas; caido, cluster
    de pele mais alto. Bloco grande = placeholder claro."""
    arr = np.array(im)
    opaco = arr[:, :, 3] > 40
    ys, xs = np.nonzero(opaco)
    if len(ys) == 0:
        return im
    topo, base = ys.min(), ys.max()
    altura = base - topo + 1
    if altura > 300:
        faixa = opaco[topo:topo + int(altura * 0.14)]
        _, fx = np.nonzero(faixa)
        cx = int(np.median(fx)) if len(fx) else arr.shape[1] // 2
        largura_caixa = int((xs.max() - xs.min()) * 0.30)
        x0 = max(0, cx - largura_caixa // 2)
        x1 = min(arr.shape[1], cx + largura_caixa // 2)
        y0, y1 = topo, topo + int(altura * 0.21)
    else:
        pele = mascara_pele(arr)
        pys, pxs = np.nonzero(pele)
        if len(pys) == 0:
            return im
        y0 = int(pys.min())
        perto = pxs[pys < y0 + 40]
        cx = int(np.median(perto)) if len(perto) else int(pxs[0])
        x0 = max(0, cx - 42)
        x1 = min(arr.shape[1], cx + 42)
        y1 = min(arr.shape[0], y0 + 84)
    bloco = 13
    for by in range(y0, y1, bloco):
        for bx in range(x0, x1, bloco):
            recorte = arr[by:min(by + bloco, y1),
                          bx:min(bx + bloco, x1)]
            opacos = recorte[:, :, 3] > 40
            if not opacos.any():
                continue
            media = recorte[opacos].mean(axis=0).astype(np.uint8)
            recorte[opacos] = media
    return Image.fromarray(arr, 'RGBA')


def repaleta(im, cor_alvo):
    """Roupa/cabelo/acessorio (nao-pele) viram a familia
    de cor do lutador em dois tons: peca clara/saturada
    na cor cheia, peca escura (calca/cabelo/tenis) no
    tom fechado da mesma familia. Luminancia original
    manda no sombreado. Pele fica (rosto pixelado)."""
    arr = np.array(im).astype(float)
    r, g, b, a = (arr[:, :, i] / 255 for i in range(4))
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    dif = mx - mn
    sat = np.where(mx > 0, dif / np.maximum(mx, 1e-6), 0)
    pele = mascara_pele(np.array(im))
    th, ts, _ = colorsys.rgb_to_hsv(*(c / 255 for c in cor_alvo))
    # tom fechado: mesma matiz, menos saturacao/valor
    escura = mx < 0.42
    s_nova = np.where(escura,
                      np.minimum(0.90, ts * (0.78 + 0.4 * sat)),
                      np.minimum(0.95, ts * (0.45 + 0.75 * sat)))
    v_nova = np.where(escura,
                      0.21 + mx * 0.88,
                      np.minimum(1.0, 0.12 + mx * 0.95))
    # HSV->RGB vetorizado com matiz fixa do alvo
    i = int(th * 6) % 6
    f = th * 6 - int(th * 6)
    pv_ = v_nova * (1 - s_nova)
    qv = v_nova * (1 - f * s_nova)
    tv = v_nova * (1 - (1 - f) * s_nova)
    canais = [(v_nova, tv, pv_), (qv, v_nova, pv_),
              (pv_, v_nova, tv), (pv_, qv, v_nova),
              (tv, pv_, v_nova), (v_nova, pv_, qv)][i]
    saida = np.array(im)
    mascara = (a > 0.16) & ~pele
    for canal in range(3):
        saida[:, :, canal] = np.where(
            mascara,
            np.clip(canais[canal] * 255, 0, 255),
            saida[:, :, canal]).astype(np.uint8)
    return Image.fromarray(saida, 'RGBA')


def silhueta(im, fator_largura):
    if abs(fator_largura - 1.0) < 0.01:
        return im
    caixa = im.getchannel('A').getbbox()
    if not caixa:
        return im
    conteudo = im.crop(caixa)
    nova_w = max(1, round(conteudo.width * fator_largura))
    conteudo = conteudo.resize((nova_w, conteudo.height),
                               Image.LANCZOS)
    saida = Image.new('RGBA', im.size, (0, 0, 0, 0))
    centro_x = (caixa[0] + caixa[2]) // 2
    saida.alpha_composite(
        conteudo,
        (centro_x - nova_w // 2, caixa[1]))
    return saida


def main():
    for pasta, (base, cor, fator, renomeio) in NOVOS.items():
        origem = SPRITES / base / 'skin1'
        destino = SPRITES / pasta / 'skin1'
        destino.mkdir(parents=True, exist_ok=True)
        arquivos = sorted(origem.glob('*.png'))
        assert len(arquivos) == 65, (base, len(arquivos))
        for arq in arquivos:
            nome = renomeio.get(arq.stem, arq.stem)
            im = Image.open(arq).convert('RGBA')
            im = repaleta(im, cor)
            im = pixelar_rosto(im)
            im = silhueta(im, fator)
            # placeholder claro: pixelizacao leve do
            # sprite inteiro (rosto nao fica reconhecivel
            # em pose nenhuma; folha A-E troca tudo)
            im = im.resize(
                (max(1, int(im.width * 0.62)),
                 max(1, int(im.height * 0.62))),
                Image.NEAREST).resize(im.size, Image.NEAREST)
            im.save(destino / f'{nome}.png')
        print(pasta, 'base', base, '->',
              len(list(destino.glob("*.png"))), 'PNGs')


if __name__ == '__main__':
    main()
