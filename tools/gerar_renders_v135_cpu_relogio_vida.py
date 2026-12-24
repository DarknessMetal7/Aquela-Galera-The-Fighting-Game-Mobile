#!/usr/bin/env python3
"""Renders-espelho 518-520 (0.135.0): CPU le o
relogio e a vida. Espelho conferido, nao e
captura do aparelho. Sprites aprovados, sem
redesenho. Guardados, nao mostrar (regra
3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# reaproveita fundo/sprite/texto/hud/rodape do v131
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])

# 518: segurando -- Darkness ganhando de lavada
# com 7s protege: guarda plantada, Piu vem
im, d = fundo()
hud(d, '▲ PIU 31%', 0.31, '■ DARKNESS 78%', 0.78)
texto(d, 'CPU LÊ O RELÓGIO (0.135.0)', 480, 112, 27,
      (250, 204, 21))
d.rectangle([440, 24, 520, 68], fill=(16, 8, 32))
texto(d, '7', 480, 46, 38, (248, 113, 113))
sprite(im, 'piu', 'correr', 300, 470, 300)
sprite(im, 'guigo', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'segurando: defende, não pula pra cima',
      480, 152, 19, (74, 222, 128))
rodape(d, 'ataque/pulo/corrida viram guarda · super guardado')
im.save(RAIZ / 'renders/518-cpu-relogio-segurando.png')

# 519: desespero -- Batuta perdendo com 7s corre
# atras do Nuscas sem recuar
im, d = fundo()
hud(d, '▲ NUSCAS 74%', 0.74, '■ BATUTA 29%', 0.29)
texto(d, 'DESESPERO: CORRE ATRÁS (0.135.0)', 480,
      112, 26, (250, 204, 21))
d.rectangle([440, 24, 520, 68], fill=(16, 8, 32))
texto(d, '7', 480, 46, 38, (248, 113, 113))
sprite(im, 'nuscas', 'idle', 640, 470, 300, True)
sprite(im, 'rodolpho', 'correr', 320, 470, 300)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'perdendo: defender/trás viram corrida',
      480, 152, 19, (74, 222, 128))
rodape(d, 'super/MAX adiantam pra caber nos 7s')
im.save(RAIZ / 'renders/519-cpu-relogio-desespero.png')

# 520: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DO RELÓGIO (0.135.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler o regime (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('segurando: se expõe de perto',
     '243 → 38/400 (difícil)'),
    ('desespero: recua de perto',
     '157 → 36/400 (difícil)'),
    ('vida de chip (≤1/12) · sinal',
     'fecha sempre · fração'),
    ('super/MAX no desespero forte',
     'sobe + adianta (61f)'),
    ('cruzado segurando / desespero',
     '40% / sobe (teto 50%)'),
    ('treino / desafios / PvP · attract',
     'não sorteia · lê dos 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/520-cpu-relogio-matriz.png')
print('renders 518-520 ok')
