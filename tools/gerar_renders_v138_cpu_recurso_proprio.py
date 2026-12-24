#!/usr/bin/env python3
"""Renders-espelho 527-529 (0.138.0): CPU le o
recurso proprio (MAX proprio + quase-super).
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

# 527: MAX expirando (nivel 2, ultimos 3s) --
# Darkness CPU pressiona com a garra, nao
# recua nem deixa a janela do +15% expirar
im, d = fundo()
hud(d, '▲ ALEX 58%', 0.58, '■ DARKNESS 72%', 0.72)
texto(d, 'CPU LÊ O RECURSO PRÓPRIO (0.138.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([300, 232, 660, 268], 8,
                    fill=(60, 40, 5, 220),
                    outline=(250, 204, 21), width=2)
texto(d, 'MAX EXPIRANDO · +15% · NÍVEL 2', 480, 250,
      19, (250, 204, 21))
texto(d, 'pressiona pra usar a janela', 480, 152, 19,
      (74, 222, 128))
rodape(d, 'defender/parado/trás viram ataque ou corrida')
im.save(RAIZ / 'renders/527-cpu-max-expirando.png')

# 528: quase-super (energia 65, nivel 2) --
# Nuscas CPU segura o gasto do giro e guarda
# a barra pro super, Mushi do outro lado
im, d = fundo()
hud(d, '▲ MUSHI 74%', 0.74, '■ NUSCAS 66%', 0.66)
texto(d, 'QUASE-SUPER SEGURA O GASTO (0.138.0)', 480,
      112, 26, (250, 204, 21))
sprite(im, 'mushi', 'idle', 300, 470, 300)
sprite(im, 'nuscas', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
d.rounded_rectangle([300, 232, 660, 268], 8,
                    fill=(40, 20, 70, 220),
                    outline=(196, 181, 253), width=2)
texto(d, 'ENERGIA 65/70 · QUASE-SUPER NÍVEL 2', 480,
      250, 19, (196, 181, 253))
texto(d, 'especial e MAX esperam o SUPER', 480, 152,
      19, (74, 222, 128))
rodape(d, 'gasto de perto 172→89/400 · ativar MAX 197→147')
im.save(RAIZ / 'renders/528-cpu-quase-super.png')

# 529: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DO RECURSO (0.138.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('ler o recurso (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('MAX ativo · expirando (últimos 3s)',
     'nível 1 · nível 2'),
    ('quase-super 60–64 · 65–69 de energia',
     'nível 1 · nível 2'),
    ('solta a janela do MAX de perto',
     '165 → 31/400 (difícil)'),
    ('anda de longe com MAX ativo',
     '57 → 12/400 (difícil)'),
    ('gasto quase-super perto · longe',
     '172→89 · 110→65/400'),
    ('castigo/chip · relógio · attract',
     'gasta mesmo · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/529-cpu-recurso-matriz.png')
print('renders 527-529 ok')
