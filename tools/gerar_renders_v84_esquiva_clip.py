#!/usr/bin/env python3
"""Renders-espelho 368-370 (Mobile 0.84.0 clip da
esquiva). Sprites reais aprovados nas poses/rotacoes
do CLIP_ESQUIVA + paineis. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3 img/3h).
"""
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

# (quadro, pose, rot) do CLIP_ESQUIVA 0.84.0
FILME = [(0, 'idle2', 0), (3, 'cair2', -30),
         (6, 'agachar2', -66), (9, 'agachar2', -110),
         (13, 'levantar', -180), (17, 'agachar2', -250),
         (20, 'levantar', -294), (23, 'levantar', -330),
         (26, 'idle2', -360)]


def sprite_girado(im, quem, pose, cx, chao, altura, rot,
                  alfa=255):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    sp = sp.resize((altura, altura), Image.LANCZOS)
    if rot:
        sp = sp.rotate(-rot, resample=Image.BICUBIC,
                       expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height),
             sp)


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


# 368 tira de filme do clip: entrada de pe -> guarda
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 120))
texto(d, 'ESQUIVA — CLIP PRÓPRIO (0.84.0)', 480, 52, 32,
      AMARELO)
texto(d, '27 subquadros · entra de pé · sai pra guarda',
      480, 92, 20, ROXO)
for k, (q, pose, rot) in enumerate(FILME):
    cx = 78 + k * 101
    d.ellipse([cx - 42, CHAO - 4, cx + 42, CHAO + 10],
              fill=(0, 0, 0, 140))
    sprite_girado(im, 'guigo', pose, cx, CHAO - 18, 148,
                  rot)
    cor = AZUL if q < 19 else AMARELO
    texto(d, f'f{q}', cx, CHAO + 30, 19, cor)
texto(d, 'azul: 19f invulnerável · amarelo: 8f punível',
      480, 516, 19, BRANCO)
im.save(OUT / '368-esquiva-clip-tira-filme.png')

# 369 luta: entrada (fantasma de pe), giro, saida guarda
im = praca(dx=10, t=2.6)
lutador(im, 'alex', 'soco', 640, flip=True)
sprite_girado(im, 'guigo', 'idle2', 225, CHAO + 6, 280,
              0, alfa=90)
sprite_girado(im, 'guigo', 'agachar2', 385, CHAO + 6,
              280, -110, alfa=130)
sprite_girado(im, 'guigo', 'idle2', 565, CHAO + 6,
              280, 0)
hud(im, '▲ DARKNESS 86%', '■ ALEX 64%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'ESQUIVA!', 480, 150, 42, AZUL)
d.rounded_rectangle([130, 492, 830, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'entra de pé, gira atravessando, sai na guarda',
      480, 511, 20, AMARELO)
im.save(OUT / '369-esquiva-entrada-giro-guarda.png')

# 370 antes/depois + bug do sinal + caixas iguais
im = praca(dx=-8, t=3.2)
d = painel(im, 'ESQUIVA: ANTES × AGORA (0.84.0)')
linha(d, 150, 'Antes', '24 quadros esticados em 27f',
      AMARELO)
linha(d, 196, 'Antes', 'começava deitado (teleporte)',
      AMARELO)
linha(d, 242, 'Agora', '27 subquadros, 1 por frame')
linha(d, 288, 'Agora', 'de pé → giro → guarda')
linha(d, 334, 'Sentido do giro',
      'pelo evasaoDir (bug corrigido)', AZUL)
linha(d, 380, 'Caixa por frame',
      'HURT_CAIDO igual, dx=0', AZUL)
texto(d, 'Frame data, dano, invuln e PvP/replay: intocados',
      480, 452, 19, ROXO)
im.save(OUT / '370-esquiva-antes-agora.png')
print('renders 368-370 gerados (espelho, nao captura)')
