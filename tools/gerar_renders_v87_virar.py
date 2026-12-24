#!/usr/bin/env python3
"""Renders-espelho 374-376 (Mobile 0.87.0 clip de
virar de lado). Sprites reais aprovados nas poses/
escX/viradas do CLIP_VIRAR + paineis. NAO sao
capturas do aparelho. Guardados, nao mostrar ainda
(3 img/3h)."""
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
    texto(d, titulo, 480, 86, 30, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


# 374 tira de filme do virar (quadro, pose, escX, dy,
# rot, virada antiga f0-3 / nova f4-7)
FILME = [(0, 'idle2', 1.00, 0, 0, False),
         (1, 'idle3', 0.86, -1, -1, False),
         (2, 'andar', 0.68, -2, -2, False),
         (3, 'andar3', 0.55, -3, -1, False),
         (4, 'andar3', 0.55, -3, 1, True),
         (5, 'andar', 0.68, -2, 2, True),
         (6, 'idle3', 0.86, -1, 1, True),
         (7, 'idle2', 1.00, 0, 0, True)]
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 120))
texto(d, 'VIRAR DE LADO — CLIP PRÓPRIO (0.87.0)', 480, 52, 32,
      AMARELO)
texto(d, '8 subquadros · espelha no perfil estreito (f3 → f4)',
      480, 92, 20, ROXO)
for k, (q, pose, escx, dy, rot, flip) in enumerate(FILME):
    cx = 70 + k * 117
    d.ellipse([cx - 42, CHAO - 4, cx + 42, CHAO + 10],
              fill=(0, 0, 0, 140))
    sprite(im, 'guigo', pose, cx, CHAO - 34 - int(dy * 1.6),
           138, rot, flip=flip, escx=escx)
    texto(d, f'f{q}', cx, CHAO + 16, 19, AZUL)
d.line([480, 130, 480, CHAO - 190], fill=(250, 204, 21, 170),
       width=3)
texto(d, 'virada antiga', 240, 140, 19, BRANCO)
texto(d, 'virada nova', 720, 140, 19, BRANCO)
texto(d, 'antes: espelho seco + squash · caixa do idle/andar igual',
      480, 524, 19, BRANCO)
im.save(OUT / '374-virar-clip-tira-filme.png')

# 375 cruzado em luta: Alex pousou atras (esquerda),
# Darkness no perfil do virar (f4) com a guarda antiga
# apagando atras
im = praca(dx=6, t=2.8)
lutador(im, 'alex', 'idle2', 250, altura=270)
sprite(im, 'guigo', 'idle2', 560, CHAO + 8, 270, alfa=70)
sprite(im, 'guigo', 'andar3', 560, CHAO + 13, 270, rot=1,
       flip=True, escx=0.55)
hud(im, '▲ DARKNESS 82%', '■ ALEX 57%')
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([130, 492, 830, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Alex cruzou por cima: Darkness vira de verdade',
      480, 511, 20, AMARELO)
im.save(OUT / '375-virar-cruzado-luta.png')

# 376 antes x agora + regras do clip
im = praca(dx=-8, t=3.2)
d = painel(im, 'VIRAR DE LADO: ANTES × AGORA (0.87.0)')
linha(d, 150, 'Antes', 'espelho seco + squash de 0,09s', AMARELO)
linha(d, 196, 'Agora', 'clip de 8 ticks, perfil no meio')
linha(d, 242, 'Vale', 'parado ou andando em pé')
linha(d, 288, 'Agachado/defesa/corrida', 'squash antigo, sem clip',
      AZUL)
linha(d, 334, 'Caixa por frame', 'a do idle/andar real, dx = 0',
      AZUL)
linha(d, 380, 'PvP/replay', 'virado já viajava, sem campo novo',
      AZUL)
texto(d, 'Defesa e golpe leem o lado novo desde o 1º tick: só o desenho gira',
      480, 448, 20, BRANCO)
im.save(OUT / '376-virar-antes-agora.png')
print('renders 374-376 ok')
