#!/usr/bin/env python3
"""Renders-espelho internos 584-586 da 0.161.0.

Contact sheets das sequencias religadas (poses reais dos
assets aprovados, sem midia nova): nao sao captura de
aparelho. Guardados, nao mostrar (regra das 3 imagens).
"""
import pathlib

from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
CHARS = [('Darkness D', 'guigo'), ('Batuta D', 'rodolpho'),
         ('Nuscas D', 'nuscas'), ('Alex D', 'alex'),
         ('Piu C', 'piu'), ('Mushi E', 'mushi'),
         ('Sombra D', 'sombra')]


def tira(nome_arquivo, titulo, sequencias):
    """sequencias: [(rotulo, pasta, [poses])] uma por linha."""
    cols = max(len(s[2]) for s in sequencias)
    W, H = 150, 185
    img = Image.new('RGB', (W * cols, H * len(sequencias) + 34),
                    (32, 32, 44))
    d = ImageDraw.Draw(img)
    d.text((8, 8), titulo, fill=(255, 255, 0))
    for i, (rotulo, pasta, poses) in enumerate(sequencias):
        d.text((6, 36 + i * H), rotulo, fill=(255, 255, 255))
        for j, pose in enumerate(poses):
            f = SPR / pasta / 'skin1' / f'{pose}.png'
            im = Image.open(f).convert('RGBA')
            im.thumbnail((W - 10, H - 42))
            x = j * W + (W - im.width) // 2
            y = 34 + i * H + (H - 24 - im.height)
            img.paste(im, (x, y), im)
            d.text((j * W + 6, 34 + (i + 1) * H - 18), pose,
                   fill=(180, 220, 255))
    img.save(RAIZ / 'renders' / nome_arquivo)
    print(nome_arquivo, img.size)


# 584: agachar/descer/subir + levantar dos sete
seq = []
for nome, pasta in CHARS:
    seq.append((f'{nome} agachar', pasta,
                ['agachar2', 'agachar', 'agachar3',
                 'agachar3', 'agachar3', 'agachar',
                 'agachar2']))
    seq.append((f'{nome} levantar', pasta,
                ['cair5', 'cair6', 'cair6', 'levantar',
                 'levantar', 'pular6', 'idle2']))
tira('584-quadro-a-quadro-agachar-levantar-v161.png',
     'v161 agachar3 + cair6 religados (assets aprovados)',
     seq)

# 585: golpes baixos/rasteiras + aereos (antecipacao/
# ativo/recuperacao), um por personagem com o golpe dele
seq = [
    ('Darkness garra baixa', 'guigo',
     ['agachar2', 'agachar3', 'agachar3', 'agachar2',
      'agachar2', 'agachar3', 'idle2']),
    ('Batuta soco baixo', 'rodolpho',
     ['agachar2', 'agachar3', 'agachar3', 'agachar2',
      'agachar2', 'agachar3', 'idle2']),
    ('Nuscas rasteira', 'nuscas',
     ['agachar2', 'agachar3', 'agachar3', 'agachar2',
      'agachar2', 'agachar3', 'idle2']),
    ('Alex rasteira', 'alex',
     ['agachar2', 'agachar3', 'agachar3', 'chute',
      'chute', 'agachar3', 'idle2']),
    ('Piu rasteira', 'piu',
     ['agachar2', 'agachar3', 'agachar3', 'chute',
      'chute', 'agachar3', 'idle2']),
    ('Mushi rasteira judo', 'mushi',
     ['agachar2', 'agachar3', 'agachar3', 'chute',
      'chute', 'agachar3', 'idle']),
    ('Batuta soco aereo', 'rodolpho',
     ['pular2', 'pular', 'pular', 'soco', 'soco',
      'pular6', 'pular2']),
    ('Nuscas chute aereo', 'nuscas',
     ['pular2', 'pular', 'pular', 'chute', 'chute',
      'pular6', 'pular2']),
    ('Alex soco aereo', 'alex',
     ['pular2', 'pular', 'pular', 'soco', 'soco',
      'pular6', 'pular2']),
    ('Piu soco aereo', 'piu',
     ['pular2', 'pular', 'pular', 'p_soco', 'p_rastro',
      'pular6', 'pular2']),
    ('Mushi palma aerea', 'mushi',
     ['pular2', 'pular', 'pular', 'm_palma', 'm_palma',
      'pular6', 'pular2']),
]
tira('585-quadro-a-quadro-baixos-aereos-v161.png',
     'v161 baixos com agachar3, aereos com pular/pular6',
     seq)

# 586: idle Darkness/Batuta com idle3 + tonto dos sete
# (lacuna honesta: so 2 poses) + idle Sombra sem idle3
seq = [
    ('Darkness idle', 'guigo',
     ['idle', 'idle2', 'idle3', 'idle3', 'idle2', 'idle']),
    ('Batuta idle', 'rodolpho',
     ['idle', 'idle2', 'idle3', 'idle3', 'idle2', 'idle']),
    ('Sombra idle (sem idle3)', 'sombra',
     ['idle', 'idle2', 'idle2', 'idle', 'idle2', 'idle']),
]
for nome, pasta in CHARS:
    seq.append((f'{nome} tonto (2 poses)', pasta,
                ['tonto', 'tonto2', 'tonto', 'tonto2',
                 'tonto', 'tonto2']))
tira('586-quadro-a-quadro-idle-tonto-v161.png',
     'v161 idle3 Darkness/Batuta; tonto segue 2 poses',
     seq)
