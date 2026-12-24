#!/usr/bin/env python3
"""Renders-espelho 530-532 (0.139.0): CPU le o
placar (match point proprio/contra/decisivo).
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

# 530: match point proprio (3v3, jogador no
# ultimo, CPU com reserva) -- Darkness CPU
# pressiona com a garra pra fechar a partida
im, d = fundo()
hud(d, '▲ ALEX 58%', 0.58, '■ DARKNESS 72%', 0.72)
texto(d, 'CPU LÊ O PLACAR (0.139.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([280, 232, 680, 268], 8,
                    fill=(60, 40, 5, 220),
                    outline=(250, 204, 21), width=2)
texto(d, 'MATCH POINT DELA · VOCÊ NO ÚLTIMO', 480,
      250, 19, (250, 204, 21))
texto(d, 'pressiona pra fechar a partida', 480, 152,
      19, (74, 222, 128))
rodape(d, 'defender/parado/trás viram ataque ou corrida')
im.save(RAIZ / 'renders/530-cpu-match-point.png')

# 531: match point contra (CPU no ultimo,
# jogador com reserva) -- Nuscas CPU solta o
# jogo e pula pra cima pra nao cair
im, d = fundo()
hud(d, '▲ MUSHI 74%', 0.74, '■ NUSCAS 66%', 0.66)
texto(d, 'CONTRA: ELA SOLTA O JOGO (0.139.0)', 480,
      112, 26, (250, 204, 21))
sprite(im, 'mushi', 'idle', 300, 470, 300)
sprite(im, 'nuscas', 'pular', 640, 400, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([280, 232, 680, 268], 8,
                    fill=(70, 20, 20, 220),
                    outline=(248, 113, 113), width=2)
texto(d, 'MATCH POINT CONTRA · ELA NO ÚLTIMO', 480,
      250, 19, (248, 113, 113))
texto(d, 'pula mais · SUPER e MAX mais cedo', 480, 152,
      19, (74, 222, 128))
rodape(d, 'super 95→116/400 · MAX 216→237/400')
im.save(RAIZ / 'renders/531-cpu-placar-contra.png')

# 532: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DO PLACAR (0.139.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler o placar (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('match point próprio · contra · decisivo',
     '+1 · -1 · 2'),
    ('1v1 · treino · sobrevivência', 'neutro'),
    ('solta de perto (match/contra)',
     '166 → 29/400 (difícil)'),
    ('solta de perto (decisivo)',
     '166 → 65/400 (difícil)'),
    ('anda de longe match · decisivo',
     '58→12 · 58→29/400'),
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
im.save(RAIZ / 'renders/532-cpu-placar-matriz.png')
print('renders 530-532 ok')
