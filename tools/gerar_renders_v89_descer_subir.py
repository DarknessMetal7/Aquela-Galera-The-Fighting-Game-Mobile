#!/usr/bin/env python3
"""Renders-espelho 380-382 (Mobile 0.89.0 clips de
descer/subir -- agachar <-> em pe). Sprites reais
aprovados nas poses/alturas (fatorPose x escY) dos
clips + paineis. NAO sao capturas do aparelho.
Guardados, nao mostrar ainda (3 img/3h)."""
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
FATOR = {'idle2': 1.0, 'idle3': 1.0, 'agachar': 0.72,
         'agachar2': 0.80, 'bloquear': 0.97,
         'bloquear2': 0.97}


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
    for k, (pose, escy, rot) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 34, chao - 3, cx + 34, chao + 8],
                  fill=(0, 0, 0, 140))
        sprite(im, quem, pose, cx, chao,
               int(altura * FATOR[pose] * escy), rot)
        texto(d, f'f{k}', cx, chao + 18, 16, AZUL)


DESCER = [('idle2', 1.00, 0), ('idle3', 0.97, 1),
          ('idle3', 0.93, 2), ('agachar2', 1.02, 2.5),
          ('agachar2', 0.98, 2), ('agachar', 1.03, 1.5),
          ('agachar', 0.99, 0.5), ('agachar', 1.00, 0)]
SUBIR = list(reversed(DESCER))
DESCER_DEFESA = [('bloquear', 1.00, 0),
                 ('bloquear2', 0.96, -1),
                 ('bloquear2', 0.92, -1.5),
                 ('agachar2', 1.02, -1),
                 ('agachar2', 0.98, 0),
                 ('agachar', 1.03, 0.5),
                 ('agachar', 0.99, 0.5),
                 ('agachar', 1.00, 0)]
SUBIR_DEFESA = list(reversed(DESCER_DEFESA))

# 380 tiras do descer e do subir (neutro)
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'DESCER E SUBIR — AGACHAR COM CLIP (0.89.0)',
      480, 40, 29, AMARELO)
tira(im, d, DESCER, 'guigo', 252, 128,
     'descer: 8 ticks, guarda dobra ate o fundo')
tira(im, d, SUBIR, 'rodolpho', 478, 128,
     'subir: espelho exato, assenta na guarda')
texto(d, 'agachado mecânico troca na hora · caixa do estado real',
      480, 522, 18, BRANCO)
im.save(OUT / '380-descer-subir-tiras.png')

# 381 tiras defendendo + troca de postura na pressao
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ ALEX 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'TROCAR A POSTURA DEFENDENDO (0.89.0)',
      480, 122, 27, AMARELO)
tira(im, d, DESCER_DEFESA, 'piu', 302, 105,
     'guarda em pé dobra pra guarda baixa, sem soltar o trás')
lutador(im, 'alex', 'idle2', 215, altura=162)
sprite(im, 'guigo', 'agachar2', 600, CHAO + 4,
       int(162 * 0.80 * 1.02), rot=-1, alfa=70)
sprite(im, 'guigo', 'agachar', 600, CHAO + 4,
       int(162 * 0.72))
d.rounded_rectangle([130, 494, 830, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mixup alto/baixo: a postura se lê no corpo',
      480, 512, 19, AMARELO)
im.save(OUT / '381-descer-subir-defesa-tira-luta.png')

# 382 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'AGACHAR: ANTES × AGORA (0.89.0)')
linha(d, 148, 'Antes', 'troca seca de loop + fantasma 0,08s',
      AMARELO)
linha(d, 192, 'Descer/subir', 'clip de 8 ticks, altura em degraus')
linha(d, 236, 'Defendendo', 'guarda dobra e volta sem soltar o trás')
linha(d, 280, 'No blockstun', 'troca a postura pro mixup alto/baixo')
linha(d, 324, 'Golpe/hit/dash/pulo', 'cancela o desenho, snap de sempre',
      AZUL)
linha(d, 368, 'Caixa por frame', 'a do estado real, dx = 0', AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo',
      AZUL)
texto(d, '533 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '382-descer-subir-antes-agora.png')
print('renders 380-382 ok')
