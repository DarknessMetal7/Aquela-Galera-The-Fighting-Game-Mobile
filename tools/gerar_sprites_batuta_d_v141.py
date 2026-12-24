#!/usr/bin/env python3
"""DESENHO NOVO DO BATUTA -- OPCAO D (0.141.0).

O Guigo aprovou em 2026-12-19 20:28 a opcao D da
folha A-E do Batuta (2/6, luz de borda fria
discreta, dentro da direcao D do Darkness:
sombreado suave, rosto limpo): guarda assinatura
-> preparacao -> carga agachada -> punho estendido
com rachadura/poeira -> retorno -> guarda, regata/
bermuda pretas, barba cheia, alargador, braco
tatuado, pulseiras de tachas, sem bola roxa, sem
raposa. Este script:

1. Recorta os 6 quadros da folha D
   (../opcoes/desenho-novo-batuta/
   opcao-d-batuta-quadro-a-quadro.png). A roupa
   preta tem quase a cor do fundo (mediana 29,29,30
   contra fundo 28,28,30), entao distancia fixa de
   cor furava a bermuda: o recorte e flood-fill por
   gradiente a partir da borda do segmento (passo
   vizinho <=4), que segue fundo/sombra suaves e
   para no contorno da figura; poeira marrom do
   chao (y>=252) e a linha/sombra do chao saem,
   buracos tapados, componentes soltos fora.
   Mesma escala da folha pros 6 (altura do quadro 1
   -> 440, pes na base): idle=guarda, idle2=
   preparacao, idle3=guarda do retorno e as poses
   novas b_carga/b_punho/b_retorno. O punho ganha
   ancora propria (enche transparente na frente,
   corpo nao encolhe nem alarga) pra ponta do
   punho cair perto da frente da hitbox atual
   (HIT_SOCO frente +114, HIT_ESP +120).
2. Nas 27 poses restantes dele, harmoniza a
   paleta pra direcao D (saturacao mediana das
   poses aprovadas 0,32-0,58 contra 0,27-0,43 nos
   quadros D): compressao de croma preservando
   luma (saturado mantem 82% no pico, rampa
   0,45-0,85; despill na borda semitransparente),
   alfa/dimensoes/silhueta/rosto/pose intactos.
   Honestidade: essas 27 seguem recombinacao fina
   das poses aprovadas com tratamento de cor, nao
   desenho novo; desenho novo mesmo sao os 6
   quadros da folha D.

Backup das 30 poses de antes:
tools/sprites-rodolpho-antes-v141-batuta-d.zip.
So o Batuta (pasta rodolpho): os outros cinco
lutadores nao sao tocados.
"""
import pathlib
from collections import deque

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FOLHA = (RAIZ.parent / 'opcoes' / 'desenho-novo-batuta' /
         'opcao-d-batuta-quadro-a-quadro.png')
DESTINO = RAIZ / 'app/src/main/assets/sprites/rodolpho/skin1'
ALTURA = 440
# (x0, x1) de cada quadro na folha D 2048x307
SEGMENTOS = [(165, 385), (400, 680), (680, 980),
             (980, 1370), (1370, 1750), (1750, 2040)]
NOMES = ['idle', 'idle2', 'b_carga',
         'b_punho', 'b_retorno', 'idle3']
# transparente na frente pra ancorar o punho
# perto da frente da hitbox, sem encolher o corpo
ANCORA_FRENTE = {'b_punho': 176, 'b_retorno': 180}


def flood_fundo(seg, passo=4):
    """Fundo+sombra da folha: flood a partir da
    borda seguindo gradiente suave (passo vizinho
    pequeno); o contorno da figura bloqueia."""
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
    for (x0, x1), nome in zip(SEGMENTOS, NOMES):
        seg = a[:, x0:x1]
        m = ~flood_fundo(seg)
        m[294:, :] = False  # linha/sombra do chao
        # poeira marrom do chao da folha (a pele e
        # mais clara; a bermuda nao e marrom)
        r, g, b = seg[..., 0], seg[..., 1], seg[..., 2]
        poeira = np.zeros_like(m)
        poeira[252:, :] = True
        poeira &= (r > g + 6) & (g > b + 3) & (r < 150)
        m &= ~poeira
        m = ndimage.binary_closing(
            m, structure=np.ones((3, 3)))
        m = ndimage.binary_fill_holes(m)
        m = ndimage.binary_opening(
            m, structure=np.ones((2, 2)))
        lab, n = ndimage.label(m)
        tamanhos = ndimage.sum(m, lab, range(1, n + 1))
        maior = int(np.argmax(tamanhos)) + 1
        manter = {i + 1 for i, s in enumerate(tamanhos)
                  if s >= max(150, tamanhos[maior - 1] * 0.03)}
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
          'restantes do Batuta')


if __name__ == '__main__':
    main()
