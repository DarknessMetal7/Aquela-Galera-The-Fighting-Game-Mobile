#!/usr/bin/env python3
"""Renders-espelho 524-526 (0.137.0): CPU le a
tontura (medidor de stun). Espelho conferido,
nao e captura do aparelho. Sprites aprovados,
sem redesenho. Guardados, nao mostrar (regra
3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# reaproveita fundo/sprite/texto/hud/rodape do v131
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])

# 524: jogador quase tonto (nivel 2, >=85% do
# limiar) -- Darkness CPU pressiona com a garra,
# nao recua nem deixa o medidor decair
im, d = fundo()
hud(d, '▲ PIU 46%', 0.46, '■ DARKNESS 62%', 0.62)
texto(d, 'CPU LÊ A TONTURA (0.137.0)', 480, 112, 27,
      (250, 204, 21))
sprite(im, 'piu', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([300, 232, 660, 268], 8,
                    fill=(60, 40, 5, 220),
                    outline=(250, 204, 21), width=2)
texto(d, 'TONTURA 90% DO LIMIAR · NÍVEL 2', 480, 250,
      19, (250, 204, 21))
texto(d, 'pressiona: um acerto limpo derruba tonto',
      480, 152, 19, (74, 222, 128))
rodape(d, 'defender/parado/trás viram ataque ou corrida')
im.save(RAIZ / 'renders/524-cpu-tontura-pressiona.png')

# 525: ela quase tonta (nivel -2) -- Mushi CPU se
# cuida na guarda, nao cruza por cima do Batuta
im, d = fundo()
hud(d, '▲ BATUTA 57%', 0.57, '■ MUSHI 51%', 0.51)
texto(d, 'QUASE TONTA: SE CUIDA (0.137.0)', 480,
      112, 26, (250, 204, 21))
sprite(im, 'rodolpho', 'idle', 300, 470, 300)
sprite(im, 'mushi', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([300, 232, 660, 268], 8,
                    fill=(60, 10, 10, 220),
                    outline=(248, 113, 113), width=2)
texto(d, 'TONTURA DELA 88% · NÍVEL -2', 480, 250, 19,
      (248, 113, 113))
texto(d, 'ataque/pulo viram guarda · cruzado 40%',
      480, 152, 19, (74, 222, 128))
rodape(d, 'defesa/anti-aéreo um fio mais certos · CD desconta')
im.save(RAIZ / 'renders/525-cpu-tontura-se-cuida.png')

# 526: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA TONTURA (0.137.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler a tontura (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('nível 1 ≥65% · nível 2 ≥85% do limiar',
     '×0,65 · inteira'),
    ('solta a pressão de perto (nível 2)',
     '166 → 31/400 (difícil)'),
    ('anda de longe (nível 2)',
     '56 → 13/400 (difícil)'),
    ('ela se expõe de perto (nível -2)',
     '234 → 40/400 (difícil)'),
    ('ela corre/pula de longe (nível -2)',
     '344 → 67/400 (difícil)'),
    ('tonto/caído · chip · relógio · attract',
     'castigo manda · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/526-cpu-tontura-matriz.png')
print('renders 524-526 ok')
