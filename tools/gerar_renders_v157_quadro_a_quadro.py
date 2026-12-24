#!/usr/bin/env python3
"""Renders-espelho 575-577 da 0.157.0 (QUADRO A
QUADRO RESTANTE). Espelho montado dos sprites reais
do jogo -- NAO e captura do aparelho. Guardados,
nao mostrar ainda (Regra das 3 imagens/3h)."""
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPRITES = RAIZ / 'app/src/main/assets/sprites'
RENDERS = RAIZ / 'renders'
W, H = 1280, 720


def fonte(tam):
    for caminho in (
            '/usr/share/fonts/truetype/dejavu/'
            'DejaVuSans-Bold.ttf',
            '/usr/share/fonts/truetype/dejavu/'
            'DejaVuSans.ttf'):
        if pathlib.Path(caminho).exists():
            return ImageFont.truetype(caminho, tam)
    return ImageFont.load_default()


def palco(titulo):
    im = Image.new('RGB', (W, H), (18, 16, 28))
    d = ImageDraw.Draw(im)
    for y in range(H):
        cor = (18 + y // 18, 14 + y // 30, 30 + y // 22)
        d.line([(0, y), (W, y)], fill=cor)
    d.rectangle([0, 590, W, H], fill=(34, 28, 44))
    d.line([(0, 590), (W, 590)], fill=(120, 90, 180),
           width=3)
    d.text((24, 18), titulo, fill=(255, 220, 120),
           font=fonte(30))
    d.text((24, H - 34),
           'espelho dos sprites reais - nao e captura '
           'do aparelho', fill=(180, 180, 200),
           font=fonte(18))
    return im, d


def lutador(im, pasta, pose, cx, altura=430,
            espelhar=False):
    s = Image.open(
        SPRITES / pasta / 'skin1' / f'{pose}.png'
    ).convert('RGBA')
    escala = altura / s.height
    s = s.resize((max(1, round(s.width * escala)),
                  altura), Image.LANCZOS)
    if espelhar:
        s = s.transpose(Image.FLIP_LEFT_RIGHT)
    # sombra no chao
    sombra = Image.new('RGBA', (s.width, 26),
                       (0, 0, 0, 0))
    ImageDraw.Draw(sombra).ellipse(
        [0, 0, s.width, 26], fill=(0, 0, 0, 110))
    im.paste(sombra, (cx - s.width // 2, 582), sombra)
    im.paste(s, (cx - s.width // 2, 595 - altura), s)


def barra(d, x, nome, frac, lado):
    d.rectangle([x, 64, x + 420, 88],
                outline=(220, 220, 220), width=2)
    larg = round(416 * frac)
    x0 = x + 2 if lado == 'esq' else x + 418 - larg
    d.rectangle([x0, 66, x0 + larg, 86],
                fill=(240, 200, 60))
    d.text((x, 92), nome, fill=(255, 255, 255),
           font=fonte(20))


def main():
    # 575: Sombra corpo desenhado (correr) x Darkness
    im, d = palco('SOMBRA - CORPO DESENHADO (0.157.0)')
    barra(d, 24, 'SOMBRA', 0.82, 'esq')
    barra(d, W - 444, 'DARKNESS', 0.64, 'dir')
    lutador(im, 'sombra', 'correr', 330)
    lutador(im, 'guigo', 'bloquear', 930, espelhar=True)
    im.save(RENDERS / '575-sombra-corpo-desenhado.png')

    # 576: soco/chute novos dos seis (tira)
    im, d = palco('SOCO/CHUTE NOVOS - SEIS (0.157.0)')
    poses = [('guigo', 'soco'), ('rodolpho', 'chute'),
             ('nuscas', 'soco'), ('alex', 'chute'),
             ('piu', 'soco'), ('mushi', 'chute')]
    for i, (pasta, pose) in enumerate(poses):
        lutador(im, pasta, pose, 115 + i * 212,
                altura=255)
    im.save(RENDERS / '576-seis-soco-chute-novos.png')

    # 577: especial Nuscas sem computador + Sombra cair
    im, d = palco('ESPECIAL NUSCAS / SOMBRA CAIR '
                  '(0.157.0)')
    barra(d, 24, 'NUSCAS', 0.71, 'esq')
    barra(d, W - 444, 'SOMBRA', 0.38, 'dir')
    lutador(im, 'nuscas', 'especial', 360)
    lutador(im, 'sombra', 'cair5', 920, altura=300,
            espelhar=True)
    im.save(RENDERS / '577-nuscas-especial-sombra-cair.png')
    print('renders 575-577 gravados em', RENDERS)


if __name__ == '__main__':
    main()
