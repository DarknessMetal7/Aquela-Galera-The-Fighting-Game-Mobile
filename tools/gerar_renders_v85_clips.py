#!/usr/bin/env python3
"""Renders-espelho 371-373 (Mobile 0.85.0 clips do
dash tras, defesa agachada e hit aereo). Sprites
reais aprovados nas poses/rotacoes dos clips novos
+ paineis. NAO sao capturas do aparelho. Guardados,
nao mostrar ainda (3 img/3h)."""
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
           alfa=255, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    sp = sp.resize((altura, altura), Image.LANCZOS)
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


# 371 tira de filme do dash tras (quadro, pose, dy, rot)
FILME_DASH = [(0, 'idle2', 0, 0), (2, 'agachar2', 2, -2),
              (4, 'cair2', -10, -7), (6, 'cair2', -16, -8),
              (8, 'pular2', -9, -5), (10, 'agachar2', 1, -1),
              (11, 'idle2', 0, 0)]
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 120))
texto(d, 'DASH TRÁS — CLIP PRÓPRIO (0.85.0)', 480, 52, 32,
      AMARELO)
texto(d, '12 subquadros · salto evasivo · pousa na guarda',
      480, 92, 20, ROXO)
for k, (q, pose, dy, rot) in enumerate(FILME_DASH):
    cx = 82 + k * 132
    d.ellipse([cx - 46, CHAO - 4, cx + 46, CHAO + 10],
              fill=(0, 0, 0, 140))
    sprite(im, 'guigo', pose, cx, CHAO - 34 - int(dy * 1.6),
           150, rot)
    texto(d, f'f{q}', cx, CHAO + 16, 19, AZUL)
texto(d, 'antes: andar ao contrário · caixa do andar igual',
      480, 524, 19, BRANCO)
im.save(OUT / '371-dash-tras-clip-tira-filme.png')

# 372 defesa agachada (esq) + hit aereo (dir) em luta
im = praca(dx=6, t=2.8)
# esquerda: Alex chuta alto, Darkness defende BAIXO
lutador(im, 'alex', 'chute', 330, altura=270, flip=True)
sprite(im, 'guigo', 'agachar', 150, CHAO + 8, 270, rot=-4)
# direita: Darkness acerta, Alex tomba no ar (hit aereo)
lutador(im, 'guigo', 'soco', 600, altura=270)
sprite(im, 'alex', 'cair2', 792, CHAO - 82, 262, rot=-15,
       flip=True)
hud(im, '▲ DARKNESS 82%', '■ ALEX 57%')
d = ImageDraw.Draw(im, 'RGBA')
d.line([480, 120, 480, 470], fill=(250, 204, 21, 160),
       width=3)
texto(d, 'DEFESA AGACHADA', 240, 140, 24, AZUL)
texto(d, 'HIT AÉREO', 720, 140, 24, AMARELO)
d.rounded_rectangle([130, 492, 830, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'guarda baixa de verdade · juggle tombando pra trás',
      480, 511, 20, AMARELO)
im.save(OUT / '372-defesa-agachada-hit-aereo.png')

# 373 antes x agora dos 3 clips + caixas identicas
im = praca(dx=-8, t=3.2)
d = painel(im, '3 CLIPS NOVOS: ANTES × AGORA (0.85.0)')
linha(d, 150, 'Dash trás', 'andar ao contrário → salto evasivo',
      AMARELO)
linha(d, 196, 'Defesa agachada', 'guarda em pé → guarda baixa')
linha(d, 242, 'Hit aéreo', 'apanhar de chão → tomba no ar')
linha(d, 288, 'Subquadros novos', '12 + 13 + 17 = 42 (total 467)',
      AZUL)
linha(d, 334, 'Caixa por frame', '1:1 dos clips vizinhos, dx igual',
      AZUL)
linha(d, 380, 'PvP/replay', 'estados já viajavam, sem campo novo',
      AZUL)
texto(d, 'Frame data, dano, invuln e balanceamento: intocados',
      480, 448, 20, BRANCO)
im.save(OUT / '373-clips-antes-agora.png')
print('renders 371-373 ok')
