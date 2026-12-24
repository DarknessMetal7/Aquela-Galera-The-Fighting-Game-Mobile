#!/usr/bin/env python3
"""CORPO DO DARKNESS NA DIRECAO D (0.133.0).

A folha D aprovada (2026-12-19 18:00) so tem 6
quadros em pe (cruzado/abrindo/guarda/garra):
nao ha andar/pular/apanhar/cair desenhados nela,
e derivar essas poses recortando tronco/perna
da folha viraria Frankenstein (tronco 3/4 da
folha nao casa com perna de perfil das poses
aprovadas) -- arte ruim inventada, nao fazer.

A lacuna real auditada e a QUEBRA de leitura
entre o idle D novo e o corpo restante: medido
nos sprites, o roxo das poses aprovadas tem
saturacao mediana 0,62-0,87 (cabelo/chama neon,
halo roxo na borda do alfa) contra 0,42-0,50
nos 6 quadros D (sombreado suave, rosto limpo).
Andar/correr/pular/apanhar/bloquear/cair/
agachar/levantar e os golpes restantes dele
estouravam de cor ao sair do idle cruzado D.

Este script harmoniza as 27 poses restantes
dele (pasta guigo, fora os 6 quadros D, que
ficam byte a byte) pra paleta D, sem redesenhar
nada: compressao de croma preservando luma --
roxo/magenta mantem 52% do croma no pico de
saturacao (rampa suave 0,30-0,75), o resto
saturado mantem 82% (rampa 0,45-0,85) e a
borda semitransparente roxa ganha despill
(40% do croma) pra matar o halo. Alfa,
dimensoes, silhueta, rosto e pose intactos;
cabelo segue roxo, so sem neon.

Honestidade: NAO e desenho novo nem quadro a
quadro KOF 2002 -- e a mesma recombinacao fina
das poses aprovadas, agora na mesma paleta do
desenho D. Andar/pular/apanhar/cair desenhados
de verdade dependem de folha nova aprovada
pelo Guigo. Backup das 33 poses de antes:
tools/sprites-guigo-antes-v133-darkness-corpo-d.zip.
So o Darkness: os outros cinco nao sao tocados.
"""
import pathlib

import numpy as np
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
DESTINO = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
QUADROS_D = {'idle', 'idle2', 'idle3',
             'd_guarda2', 'd_garra', 'd_cruzado2'}


def harmonizar(im):
    """Comprime o croma pra paleta D preservando
    luma e alfa. Retorna (imagem, pixels mudados)."""
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb = a[..., :3]
    alfa = a[..., 3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = rgb.max(2)
    mn = rgb.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    roxo = (b >= r) & (r >= g) & (b > g + 8)

    def rampa(s0, s1):
        return np.clip((sat - s0) / (s1 - s0), 0, 1)

    k = np.ones_like(sat)
    k = np.where(roxo, 1 - 0.48 * rampa(0.30, 0.75), k)
    k = np.where(~roxo, 1 - 0.18 * rampa(0.45, 0.85), k)
    borda = (alfa > 0) & (alfa < 210) & roxo
    k = np.where(borda, np.minimum(k, 0.40), k)
    luma = (0.299 * r + 0.587 * g + 0.114 * b)[..., None]
    novo = luma + (rgb - luma) * k[..., None]
    mudados = int(((np.abs(novo - rgb).max(2) > 1)
                   & (alfa > 0)).sum())
    saida = np.dstack([np.clip(novo, 0, 255), alfa])
    return Image.fromarray(saida.astype(np.uint8)), mudados


def main():
    total = 0
    for caminho in sorted(DESTINO.glob('*.png')):
        if caminho.stem in QUADROS_D:
            print(f'{caminho.name}: quadro D, intacto')
            continue
        img, mudados = harmonizar(Image.open(caminho))
        img.save(caminho)
        total += mudados
        print(f'{caminho.name}: {mudados} pixels '
              'harmonizados pra paleta D')
    print(f'total: {total} pixels nas 27 poses '
          'restantes do Darkness')


if __name__ == '__main__':
    main()
