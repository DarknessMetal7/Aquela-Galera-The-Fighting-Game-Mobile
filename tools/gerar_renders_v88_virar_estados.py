#!/usr/bin/env python3
"""Renders-espelho 377-379 (Mobile 0.88.0 clips de
virar agachado/defendendo/correndo). Sprites reais
aprovados nas poses/escX/viradas dos clips + paineis.
NAO sao capturas do aparelho. Guardados, nao mostrar
ainda (3 img/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           alfa=255, flip=False, escx=1.0):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    sp = sp.resize((max(8, int(altura * escx)), altura),
                   Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:
        sp = sp.rotate(-rot if not flip else rot,
                       resample=Image.BICUBIC, expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def painel(im, titulo):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
    d.rounded_rectangle([60, 46, 900, 494], 18,
                        fill=(18, 14, 36, 240),
                        outline=AMARELO, width=3)
    texto(d, titulo, 480, 86, 29, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


def tira(im, d, filme, quem, chao, altura, rotulo):
    texto(d, rotulo, 480, chao - altura - 26, 20, ROXO)
    n = len(filme)
    passo = 880 // n
    x0 = 480 - passo * (n - 1) // 2
    for k, (pose, escx, rot, flip) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 34, chao - 3, cx + 34, chao + 8],
                  fill=(0, 0, 0, 140))
        sprite(im, quem, pose, cx, chao, altura, rot,
               flip=flip, escx=escx)
        texto(d, f'f{k}', cx, chao + 18, 16, AZUL)
    d.line([480, chao - altura - 8, 480, chao - altura + 26],
           fill=(250, 204, 21, 200), width=3)


AGACHADO = [('agachar', 1.00, 0, False),
            ('agachar', 0.84, -2, False),
            ('agachar2', 0.66, -2, False),
            ('agachar2', 0.52, -1, False),
            ('agachar2', 0.52, 1, True),
            ('agachar2', 0.66, 2, True),
            ('agachar', 0.84, 2, True),
            ('agachar', 1.00, 0, True)]
DEFESA = [('bloquear', 1.00, 0, False),
          ('bloquear', 0.85, -3, False),
          ('bloquear2', 0.67, -2, False),
          ('bloquear2', 0.54, -1, False),
          ('bloquear2', 0.54, 1, True),
          ('bloquear2', 0.67, 2, True),
          ('bloquear', 0.85, 3, True),
          ('bloquear', 1.00, 0, True)]
CORRIDA = [('correr', 1.00, 4, False),
           ('correr', 0.88, 3, False),
           ('correr3', 0.72, 1, False),
           ('correr2', 0.60, -1, False),
           ('andar3', 0.50, -2, False),
           ('andar3', 0.50, -2, True),
           ('correr2', 0.60, -1, True),
           ('correr3', 0.72, 1, True),
           ('correr', 0.88, 3, True),
           ('correr', 1.00, 4, True)]

# 377 tiras do virar agachado e defendendo
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'VIRAR AGACHADO E DEFENDENDO (0.88.0)', 480, 40, 30,
      AMARELO)
tira(im, d, AGACHADO, 'guigo', 252, 128,
     'agachado: 8 ticks, perfil 0,52 — vale pra defesa baixa')
tira(im, d, DEFESA, 'rodolpho', 478, 128,
     'defendendo: 8 ticks, guarda levantada girando')
texto(d, '1ª metade virada antiga · espelha no perfil · caixa do estado real',
      480, 522, 18, BRANCO)
im.save(OUT / '377-virar-agachado-defesa-tiras.png')

# 378 tira da corrida + cruzado correndo em luta
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ ALEX 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'VIRAR CORRENDO — FREIA E REACELERA (0.88.0)', 480, 122,
      27, AMARELO)
tira(im, d, CORRIDA, 'piu', 302, 105,
     'corrida: 10 ticks, perfil 0,50, tronco freando no meio')
lutador(im, 'alex', 'idle2', 215, altura=162)
sprite(im, 'guigo', 'correr2', 600, CHAO + 4, 162, alfa=45,
       escx=0.72)
sprite(im, 'guigo', 'andar3', 600, CHAO + 4, 162, rot=-2,
       flip=True, escx=0.50)
d.rounded_rectangle([150, 494, 810, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Alex cruzou: Darkness freia, vira e reacelera',
      480, 512, 19, AMARELO)
im.save(OUT / '378-virar-corrida-tira-luta.png')

# 379 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'VIRAR NOS ESTADOS: ANTES × AGORA (0.88.0)')
linha(d, 148, 'Antes', 'espelho seco + squash de 0,09s', AMARELO)
linha(d, 192, 'Agachado/defesa baixa', 'clip de 8 ticks, perfil 0,52')
linha(d, 236, 'Defendendo em pé', 'clip de 8 ticks, perfil 0,54')
linha(d, 280, 'Correndo', 'clip de 10 ticks, freia e reacelera')
linha(d, 324, 'Dash/levantando/tonto', 'squash antigo, sem clip', AZUL)
linha(d, 368, 'Caixa por frame', 'a do estado real, dx = 0', AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo', AZUL)
texto(d, '501 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '379-virar-estados-antes-agora.png')
print('renders 377-379 ok')
