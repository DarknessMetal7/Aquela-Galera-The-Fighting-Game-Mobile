#!/usr/bin/env python3
"""Pixel art nativa estilo SNK/KOF (arte nossa, sem asset copiado).

ATENCAO (0.24.0): o MOBILE voltou pra arte anterior v22 nos
personagens -- NAO rodar o trecho mobile deste script nele.
(3DS/R36S seguem pixel; este script continua valendo pra eles.)

Lutadores: altura nativa ~128px (440 -> 128, fator uniforme p/ preservar
proporcao entre poses), paleta limitada por sprite, alfa duro, contorno
escuro de 1px, saturacao/contraste de arcade. O jogo amplia com NEAREST,
entao o pixel aparece de verdade como sprite de arcade/MUGEN.
Cenarios: 320x180, paleta 64 cores, ampliado nearest de volta ao tamanho
do asset (pixel chunky de fundo KOF, sem blur fotografico).
"""
from PIL import Image, ImageEnhance
import io, os, sys, zipfile, glob

FATOR = 128 / 440  # altura de referencia idle 440 -> 128 nativo

def pixel_sprite(im, fator=FATOR, cores=48):
    im = im.convert('RGBA')
    w = max(1, round(im.width * fator)); h = max(1, round(im.height * fator))
    small = im.resize((w, h), Image.LANCZOS)
    alfa = small.getchannel('A').point(lambda v: 255 if v > 110 else 0)
    rgb = ImageEnhance.Color(small.convert('RGB')).enhance(1.18)
    rgb = ImageEnhance.Contrast(rgb).enhance(1.10)
    q = rgb.quantize(colors=cores, method=Image.MEDIANCUT).convert('RGB')
    out = q.convert('RGBA'); out.putalpha(alfa)
    px = out.load(); a = alfa.load()
    for y in range(h):
        for x in range(w):
            if a[x, y] and (x == 0 or y == 0 or x == w - 1 or y == h - 1
                            or not a[x-1, y] or not a[x+1, y]
                            or not a[x, y-1] or not a[x, y+1]):
                r, g, b, _ = px[x, y]
                px[x, y] = (int(r*.35), int(g*.35), int(b*.45), 255)
    return out

def pixel_cenario(im, largura=320, cores=64):
    im = im.convert('RGB')
    h = max(1, round(im.height * largura / im.width))
    small = im.resize((largura, h), Image.LANCZOS)
    small = ImageEnhance.Color(small).enhance(1.12)
    small = ImageEnhance.Contrast(small).enhance(1.06)
    q = small.quantize(colors=cores, method=Image.MEDIANCUT).convert('RGB')
    return q.resize(im.size, Image.NEAREST)

def salvar(im, caminho):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    im.save(caminho, optimize=True)

if __name__ == '__main__':
    raiz = os.path.join(os.path.dirname(__file__), '..', '..', '..')
    # Mobile: assets + zip (900 sprites)
    assets = os.path.join(raiz, 'jogo-luta-3ds/mobile/app/src/main/assets')
    n = 0
    for p in glob.glob(os.path.join(assets, 'sprites/*/*/*.png')):
        salvar(pixel_sprite(Image.open(p)), p); n += 1
    for p in glob.glob(os.path.join(assets, 'cenarios/*.png')):
        salvar(pixel_cenario(Image.open(p)), p)
    zip_path = os.path.join(raiz, 'jogo-luta-3ds/mobile/tools/sprites.zip')
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in sorted(glob.glob(os.path.join(assets, 'sprites/*/*/*.png'))):
            if '/skin6/' in p or '/skin7/' in p: continue  # fora do seletor
            z.write(p, 'sprites/' + os.path.relpath(p, os.path.join(assets, 'sprites')))
    print('mobile sprites', n)
    # R36S: mesmos sprites pixel
    n = 0
    for p in glob.glob(os.path.join(raiz, 'r36s-ports/aquela-galera/gamedata/sprites/*/*/*.png')):
        salvar(pixel_sprite(Image.open(p)), p); n += 1
    print('r36s sprites', n)
    # 3DS: frames do atlas (208 -> ~128 no mesmo fator relativo 128/208
    # so nos frames; cenarios pixel; logo/banner/icon intactos)
    gfx = os.path.join(raiz, 'jogo-luta-3ds/3ds/gfx')
    n = 0
    for p in glob.glob(os.path.join(gfx, '*_f*.png')):
        salvar(pixel_sprite(Image.open(p), fator=128/208), p); n += 1
    for p in glob.glob(os.path.join(gfx, 'cenario_*.png')):
        salvar(pixel_cenario(Image.open(p)), p)
    print('3ds frames', n)
