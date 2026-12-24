#!/usr/bin/env python3
"""Renders-espelho 521-523 (0.136.0): CPU le a
ameaca (super/MAX do oponente). Espelho
conferido, nao e captura do aparelho. Sprites
aprovados, sem redesenho. Guardados, nao
mostrar (regra 3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# reaproveita fundo/sprite/texto/hud/rodape do v131
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])

# 521: super pronto -- Piu com 70 de energia,
# Darkness CPU respeita: guarda, nao corre pra
# dentro do Beat Final
im, d = fundo()
hud(d, '▲ PIU 64%', 0.64, '■ DARKNESS 71%', 0.71)
texto(d, 'CPU LÊ A AMEAÇA (0.136.0)', 480, 112, 27,
      (250, 204, 21))
sprite(im, 'piu', 'idle', 300, 470, 300)
sprite(im, 'guigo', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([330, 232, 630, 268], 8,
                    fill=(60, 10, 10, 220),
                    outline=(248, 113, 113), width=2)
texto(d, 'SUPER PRONTO · 70', 480, 250, 19,
      (248, 113, 113))
texto(d, 'respeita: defende, não corre pra dentro',
      480, 152, 19, (74, 222, 128))
rodape(d, 'ataque/pulo/corrida viram guarda · cruzado 40%')
im.save(RAIZ / 'renders/521-cpu-ameaca-super-pronto.png')

# 522: MAX ativo -- Batuta em MAX (+15%), Mushi
# CPU fecha devagar andando, sem pular por cima
im, d = fundo()
hud(d, '▲ BATUTA 58%', 0.58, '■ MUSHI 66%', 0.66)
texto(d, 'MAX ATIVO: FECHA DEVAGAR (0.136.0)', 480,
      112, 26, (250, 204, 21))
sprite(im, 'rodolpho', 'idle', 300, 470, 300)
sprite(im, 'mushi', 'andar', 660, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([330, 232, 630, 268], 8,
                    fill=(60, 40, 5, 220),
                    outline=(250, 204, 21), width=2)
texto(d, 'MODO MAX · +15%', 480, 250, 19,
      (250, 204, 21))
texto(d, 'ameaça 2: andar fecha, pulo/corrida não',
      480, 152, 19, (74, 222, 128))
rodape(d, 'defesa/anti-aéreo um fio mais certos · CD desconta')
im.save(RAIZ / 'renders/522-cpu-ameaca-max-ativo.png')

# 523: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA AMEAÇA (0.136.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler a ameaça (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('ameaça 1 super pronto · 2 MAX/SDM',
     '×0,65 · inteira'),
    ('se expõe de perto (ameaça 2)',
     '243 → 44/400 (difícil)'),
    ('corre/pula de longe (ameaça 2)',
     '240 → 46/400 (difícil)'),
    ('tonto/caído · vida de chip',
     'castigo manda · fecha'),
    ('super próprio / MAX próprio',
     'desconta / sobe um fio'),
    ('relógio em desespero · attract',
     'manda no fim · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/523-cpu-ameaca-matriz.png')
print('renders 521-523 ok')
