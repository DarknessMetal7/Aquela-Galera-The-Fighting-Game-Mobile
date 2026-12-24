#!/usr/bin/env python3
"""Renders-espelho 533-535 (0.140.0): CPU le a
guarda por nivel (pressao crescente/cuidado).
Espelho conferido, nao e captura do aparelho.
Sprites aprovados, sem redesenho. Guardados,
nao mostrar (regra 3 imagens/3h)."""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# reaproveita fundo/sprite/texto/hud/rodape do v131
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])


def barra_guarda(d, x, y, frac, rotulo):
    d.rounded_rectangle([x, y, x + 300, y + 26], 6,
                        fill=(20, 14, 34, 230),
                        outline=(139, 92, 246), width=2)
    cor = (248, 113, 113) if frac < 0.35 else \
        (250, 204, 21) if frac < 0.55 else \
        (74, 222, 128)
    d.rounded_rectangle(
        [x + 3, y + 3, x + 3 + 294 * frac, y + 23],
        5, fill=cor + (255,))
    texto(d, rotulo, x + 150, y + 13, 16,
          (255, 255, 255))


# 533: guarda do jogador descendo (31, nivel 3)
# -- Darkness CPU pressiona com a garra pra
# quebrar, sem recuar
im, d = fundo()
hud(d, '▲ ALEX 58%', 0.58, '■ DARKNESS 72%', 0.72)
texto(d, 'CPU LÊ A GUARDA (0.140.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_guarda(d, 330, 232, 0.31, 'GUARDA 31 · NÍVEL 3')
texto(d, 'pressiona sem recuar pra quebrar', 480,
      152, 19, (74, 222, 128))
rodape(d, 'solta de perto 160→73/50/24/400 (60/45/31)')
im.save(RAIZ / 'renders/533-cpu-guarda-pressiona.png')

# 534: guarda da CPU descendo (31, nivel 3) --
# Nuscas CPU se cuida na guarda em vez de
# atacar/pular pra dentro da pressao
im, d = fundo()
hud(d, '▲ MUSHI 74%', 0.74, '■ NUSCAS 66%', 0.66)
texto(d, 'GUARDA DELA: ELA SE CUIDA (0.140.0)', 480,
      112, 26, (250, 204, 21))
sprite(im, 'mushi', 'soco', 300, 470, 300)
sprite(im, 'nuscas', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_guarda(d, 330, 232, 0.31, 'GUARDA DELA 31')
texto(d, 'defende mais certo · cruza menos', 480,
      152, 19, (74, 222, 128))
rodape(d, 'risco dela 240→124/81/51/400 (60/45/31)')
im.save(RAIZ / 'renders/534-cpu-guarda-se-cuida.png')

# 535: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA GUARDA (0.140.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('nível 1 · 2 · 3 (guarda)', '<65 · <50 · <35'),
    ('ler a guarda (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('nível 1 · nível 2 (chance)', '×0,65 · ×0,85'),
    ('solta de perto (guarda 60/45/31)',
     '160→73/50/24/400'),
    ('anda de longe (guarda 60/45/31)',
     '55→23/11/5/400'),
    ('risco com a própria descendo',
     '240→124/81/51/400'),
    ('castigo/chip · relógio · attract',
     'mandam · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/535-cpu-guarda-matriz.png')
print('renders 533-535 ok')
