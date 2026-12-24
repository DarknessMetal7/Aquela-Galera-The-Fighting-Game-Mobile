#!/usr/bin/env python3
"""Alex sem camisa de metal (pedido do Guigo 2026-12-17):
ele e normal, nao forte/musculoso de camisa de metal -- a
skin principal vira CAMISETA COMUM lisa (cinza claro, sem
estampa de caveira/METAL). A proporcao magrinha vem da
larguraEscala no codigo (0.30.3); aqui so a roupa muda,
rosto/bandana/jeans/tenis pixel a pixel iguais.

Metodo: a camisa preta + estampa sao pixels neutros
(saturacao baixa, sem azul do jeans) na faixa do tronco;
o maior componente dessa mascara e a camisa. Recolore com
cinza comum usando o brilho BORRADO (sigma 10) comprimido,
entao as dobras largas ficam e o desenho da estampa some.
Buracos internos preenchidos e dilatacao restrita comem os
restos pretos da borda. Aplica nas 5 skins (nenhuma fica
com camisa de metal) e reempacota tools/sprites.zip.
Backup dos originais em sprites-alex-antes-camiseta.zip.
"""
import io, os, zipfile
import numpy as np
from PIL import Image
from scipy import ndimage

RAIZ = os.path.join(os.path.dirname(__file__), '..')
ALEX = os.path.join(RAIZ, 'app/src/main/assets/sprites/alex')
BACKUP = os.path.join(RAIZ, 'tools/sprites-alex-antes-camiseta.zip')
BASE = np.array([210., 208., 205.])  # cinza comum


def mascara_camisa(im):
    """Mascara da camisa (preta + estampa neutra) do Alex."""
    h, w = im.shape[:2]
    r, g, b = im[:, :, 0], im[:, :, 1], im[:, :, 2]
    mx = im[:, :, :3].max(2)
    mn = im[:, :, :3].min(2)
    yy, _ = np.mgrid[0:h, 0:w]
    # Neutro sem o azul do jeans/bandana e sem a pele saturada
    mask = ((im[:, :, 3] > 180) & (mx >= 20) & (mx <= 220) &
            ((mx - mn) < 26) & (b < r + 12) &
            (yy > 0.13 * h) & (yy < 0.70 * h))
    lab, n = ndimage.label(mask)
    keep = np.zeros_like(mask)
    for i in range(1, n + 1):
        comp = lab == i
        if comp.sum() >= 550:
            cy = np.where(comp)[0].mean() / h
            if cy < 0.62:
                keep |= comp
    keep = ndimage.binary_fill_holes(keep) & (im[:, :, 3] > 180)
    keep &= ((mx - mn) < 45) | (mx < 60)
    # Dilatacao restrita: come resto preto/estampa da borda
    # sem invadir pele (saturada) nem jeans (azul)
    vizinho = ndimage.binary_dilation(keep, iterations=3)
    keep |= vizinho & (im[:, :, 3] > 180) & (mx < 95) & \
        ((mx - mn) < 40) & (b < r + 12) & (yy > 0.13 * h) & \
        (yy < 0.72 * h)
    return keep


def camiseta_comum(path, mascara=None):
    im = np.array(Image.open(path).convert('RGBA')).astype(float)
    # As 5 skins sao a mesma arte recolorida: a mascara vem
    # sempre da skin1 original (na skin4 o jeans e cinza
    # neutro igual a estampa e a mascara propria vazava
    # pras pernas; na skin5 a estampa escapava)
    keep = mascara if mascara is not None else mascara_camisa(im)
    lum = im[:, :, :3].mean(2)
    blur = ndimage.gaussian_filter(lum, 10)
    fator = np.clip(0.74 + 0.24 * blur / 150.0, 0.74, 0.99)
    for c in range(3):
        im[:, :, c] = np.where(keep, BASE[c] * fator, im[:, :, c])
    Image.fromarray(np.clip(im, 0, 255).astype('uint8'),
                    'RGBA').save(path)
    return int(keep.sum())


def main():
    arquivos = []
    for skin in sorted(os.listdir(ALEX)):
        pasta = os.path.join(ALEX, skin)
        for nome in sorted(os.listdir(pasta)):
            if nome.endswith('.png'):
                arquivos.append(os.path.join(pasta, nome))
    if not os.path.exists(BACKUP):
        with zipfile.ZipFile(BACKUP, 'w',
                             zipfile.ZIP_DEFLATED) as z:
            for p in arquivos:
                z.write(p, os.path.relpath(p, os.path.join(
                    RAIZ, 'app/src/main/assets')))
        print(f'backup: {BACKUP} ({len(arquivos)} sprites)')
    # Mascara por pose a partir da skin1 ORIGINAL do backup
    mascaras = {}
    with zipfile.ZipFile(BACKUP) as z:
        for nome in z.namelist():
            if '/skin1/' in nome:
                im = np.array(Image.open(io.BytesIO(
                    z.read(nome))).convert('RGBA')).astype(float)
                mascaras[os.path.basename(nome)] = \
                    mascara_camisa(im)
    total = 0
    for p in arquivos:
        total += camiseta_comum(
            p, mascaras[os.path.basename(p)])
    print(f'{len(arquivos)} sprites do Alex com camiseta '
          f'comum ({total} px de camisa recoloridos)')
    # Reempacota o sprites.zip inteiro (900 PNGs)
    assets = os.path.join(RAIZ, 'app/src/main/assets/sprites')
    destino = os.path.join(RAIZ, 'tools/sprites.zip')
    n = 0
    with zipfile.ZipFile(destino, 'w',
                         zipfile.ZIP_DEFLATED) as z:
        for raiz, _, nomes in os.walk(assets):
            for nome in sorted(nomes):
                if nome.endswith('.png'):
                    p = os.path.join(raiz, nome)
                    z.write(p, os.path.relpath(
                        p, os.path.join(RAIZ,
                                        'app/src/main/assets')))
                    n += 1
    print(f'sprites.zip reempacotado: {n} PNGs')


if __name__ == '__main__':
    main()
