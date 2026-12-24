#!/usr/bin/env python3
"""Limpa o respingo roxo solto dos golpes do Darkness (Mobile
0.34.1 / R36S v1.10.1).

Bug do Guigo (render 217, painel ATIVO): particulas roxas
destacadas do sprite `guigo/soco` respingavam sobre o rosto do
Alex (bloquear espelhado) e o rosto ficava "bugado"; o Alex
sozinho estava normal.

Regra da limpeza, sem redesenhar nada:
- so apaga componentes DESLIGADOS do corpo (o componente
  principal fica pixel a pixel igual: corpo, rosto, mao/garra
  e a chama roxa ligada a mao nao mudam);
- so componentes roxos pequenos (<= 260 px com alfa > 10):
  sao as particulas soltas ao redor da mao. Os fragmentos
  grandes do arco das garras do `especial` (> 260 px) sao o
  efeito do golpe e ficam;
- apaga tambem a franja roxa quase transparente (alfa <= 40)
  a ate 2 px da particula removida, pra nao sobrar fantasma;
- salva na paleta original de cada sprite (modo P +
  transparencia originais), mesmo tamanho, sem borrao e sem
  bola roxa. Darkness continua magrinho, mao/garra intacta.

Poses conferidas: soco, soco2, especial, especial2 (golpes)
e chute, chute2, vitoria, vitoria2, taunt, taunt2 (respingo
pequeno tambem saiu onde havia; vitoria/taunt nao tinham).

Backup de antes (180 PNGs):
tools/sprites-antes-limpeza-respingo-roxo-v341.zip
Depois sincroniza byte a byte pro R36S
(r36s-ports/aquela-galera/gamedata/sprites/guigo/skin1) e
reempacota tools/sprites.zip (180 PNGs skin1). O R36S nao tem
sprites.zip proprio (so backups antigos em tools/).
NAO mexe no 3DS (outro agente cuida).
"""
import pathlib
import shutil
import zipfile

import numpy as np
from PIL import Image
from scipy import ndimage

H = pathlib.Path.home()
MOB = H / 'workspace/jogo-luta-3ds/mobile'
SPR_M = MOB / 'app/src/main/assets/sprites'
GUIGO_M = SPR_M / 'guigo/skin1'
GUIGO_R = (H / 'workspace/r36s-ports/aquela-galera/gamedata/'
           'sprites/guigo/skin1')
POSES = ['soco', 'soco2', 'especial', 'especial2',
         'chute', 'chute2', 'vitoria', 'vitoria2',
         'taunt', 'taunt2']
LIMITE = 260  # px: acima disso e fragmento do arco do especial


def mascara_respingo(rgba):
    """(mascara a apagar, px do nucleo, px de franja)."""
    alfa = rgba[:, :, 3]
    lab, num = ndimage.label(alfa > 10, structure=np.ones((3, 3)))
    if num == 0:
        return np.zeros(alfa.shape, bool), 0, 0
    tamanhos = ndimage.sum(alfa > 10, lab, range(1, num + 1))
    principal = 1 + int(np.argmax(tamanhos))
    nucleo = np.zeros(alfa.shape, bool)
    mantidos = lab == principal
    for i in range(1, num + 1):
        if i == principal:
            continue
        m = lab == i
        if m.sum() > LIMITE:
            mantidos |= m  # arco grande do especial: nao tocar
            continue
        media = rgba[m][:, :3].mean(axis=0)
        roxo = (media[2] > media[0] + 20 and media[2] > 55
                and media[1] < media[0] + 10)
        if roxo:
            nucleo |= m
    if not nucleo.any():
        return nucleo, 0, 0
    r = rgba[:, :, 0].astype(int)
    b = rgba[:, :, 2].astype(int)
    # franja nunca come pixel de componente mantido (corpo/arco),
    # senao soltaria fragmento novo da borda do arco
    franja = (ndimage.binary_dilation(nucleo, iterations=2)
              & ~nucleo & ~mantidos
              & (alfa > 0) & (alfa <= 40) & (b > r + 10))
    return nucleo | franja, int(nucleo.sum()), int(franja.sum())


def limpar(caminho):
    original = Image.open(caminho)
    assert original.mode == 'P', (caminho, original.mode)
    paleta = original.getpalette()
    transparencia = original.info.get('transparency')
    rgba = np.array(original.convert('RGBA'))
    mascara, nucleo, franja = mascara_respingo(rgba)
    if nucleo == 0:
        print(f'{caminho.name}: sem respingo, intacto')
        return 0
    indices = np.array(original)
    # indice totalmente transparente da paleta original
    idx_transparente = int(np.argmin(
        np.frombuffer(transparencia, dtype=np.uint8)))
    assert transparencia[idx_transparente] == 0
    indices[mascara] = idx_transparente
    saida = Image.fromarray(indices, mode='P')
    saida.putpalette(paleta)
    saida.save(caminho, transparency=transparencia)
    print(f'{caminho.name}: -{nucleo} px de particula '
          f'-{franja} px de franja roxa')
    return nucleo + franja


def main():
    total = 0
    for pose in POSES:
        total += limpar(GUIGO_M / f'{pose}.png')
    # sincroniza byte a byte pro R36S (so as poses conferidas)
    for pose in POSES:
        shutil.copyfile(GUIGO_M / f'{pose}.png',
                        GUIGO_R / f'{pose}.png')
    print('R36S sincronizado byte a byte (guigo/skin1)')
    # reempacota o sprites.zip do Mobile (180 PNGs skin1)
    arquivos = sorted(SPR_M.rglob('*.png'))
    assert len(arquivos) == 180, len(arquivos)
    destino = MOB / 'tools/sprites.zip'
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in arquivos:
            z.write(p, 'sprites/' + str(p.relative_to(SPR_M)))
    with zipfile.ZipFile(destino) as z:
        assert z.testzip() is None and len(z.namelist()) == 180
    print(f'sprites.zip reempacotado: 180 PNGs; '
          f'total apagado: {total} px')


if __name__ == '__main__':
    main()
