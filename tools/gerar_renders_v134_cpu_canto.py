#!/usr/bin/env python3
"""Renders-espelho 515-517 (0.134.0): CPU le o
canto. Espelho conferido, nao e captura do
aparelho. Sprites aprovados, sem redesenho.
Guardados, nao mostrar (regra 3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
# reaproveita fundo/sprite/texto/hud/rodape do v131
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])

# 515: pressionando -- Piu encurralado na parede
# esquerda, Darkness pressiona sem recuar
im, d = fundo()
hud(d, '▲ PIU 44%', 0.44, '■ DARKNESS 71%', 0.71)
texto(d, 'CPU LÊ O CANTO (0.134.0)', 480, 112, 27,
      (250, 204, 21))
# faixa do canto (x<150)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 150, 150, 470], fill=(248, 113, 113, 42))
d.line([(150, 150), (150, 470)],
       fill=(248, 113, 113), width=3)
texto(d, 'CANTO', 75, 168, 18, (248, 113, 113))
sprite(im, 'piu', 'bloquear', 110, 470, 300)
sprite(im, 'guigo', 'especial', 330, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'pressionando: não recua, não cruza por cima',
      480, 150, 19, (74, 222, 128))
rodape(d, 'defender/pulo/trás viram pressão · oki planta 140–165px')
im.save(RAIZ / 'renders/515-cpu-canto-pressionando.png')

# 516: encurralada -- Batuta no canto direito
# pula pra frente pra sair, Nuscas pressionando
im, d = fundo()
hud(d, '▲ NUSCAS 63%', 0.63, '■ BATUTA 52%', 0.52)
texto(d, 'ENCURRALADA SAI DO CANTO (0.134.0)', 430,
      112, 26, (250, 204, 21))
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([810, 150, 960, 470],
            fill=(248, 113, 113, 42))
d.line([(810, 150), (810, 470)],
       fill=(248, 113, 113), width=3)
texto(d, 'CANTO', 885, 168, 18, (248, 113, 113))
sprite(im, 'nuscas', 'idle', 620, 470, 300)
sprite(im, 'rodolpho', 'pular', 795, 395, 255, True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'recuo vira pulo pra frente · guarda planta na parede',
      480, 150, 19, (74, 222, 128))
rodape(d, 'dash pra trás cai: parede não é fuga')
im.save(RAIZ / 'renders/516-cpu-canto-encurralada.png')

# 517: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DO CANTO (0.134.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler o canto (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('pressionando: devolve o canto',
     '166 → 31/400 (difícil)'),
    ('encurralada: recuo pra parede',
     '81 → 17/400 (difícil)'),
    ('cruzado pressionando / encurralada',
     '40% / sobe (teto 50%)'),
    ('CD pressionando · oki no canto',
     '+10pp (teto 75%) · 140–165px'),
    ('super Mushi/Alex pressionando',
     'desconta (castigo não)'),
    ('treino / desafios / PvP · attract',
     'não sorteia · lê dos 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 19, (74, 222, 128), 'rm')
rodape(d, 'nunca sempre — quem não leu segue o plano de sempre')
im.save(RAIZ / 'renders/517-cpu-canto-matriz.png')
print('renders 515-517 ok')
