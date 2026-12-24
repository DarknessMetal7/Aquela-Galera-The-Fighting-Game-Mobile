#!/usr/bin/env python3
"""Renders-espelho 539-541 (0.142.0): CPU le a
energia por nivel (super pronto nao se gasta
a toa, quase-super/SDM chamam respeito).
Espelho conferido, nao e captura do aparelho.
Sprites aprovados, sem redesenho. Guardados,
nao mostrar (regra 3 imagens/3h)."""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])


def barra_energia(d, x, y, frac, rotulo):
    d.rounded_rectangle([x, y, x + 300, y + 26], 6,
                        fill=(20, 14, 34, 230),
                        outline=(139, 92, 246), width=2)
    cor = (250, 204, 21) if frac >= 0.70 else \
        (96, 165, 250)
    d.rounded_rectangle(
        [x + 3, y + 3, x + 3 + 294 * frac, y + 23],
        5, fill=cor + (255,))
    texto(d, rotulo, x + 150, y + 13, 16,
          (255, 255, 255))


# 539: super da CPU pronto (70) -- Darkness
# segura o gasto e pressiona com a garra sem
# jogar o super fora
im, d = fundo()
hud(d, '▲ ALEX 58%', 0.58, '■ DARKNESS 72%', 0.72)
texto(d, 'CPU LÊ A ENERGIA (0.142.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_energia(d, 330, 232, 0.70,
              'SUPER DELA PRONTO · 70')
texto(d, 'segura o gasto · não joga o SUPER fora',
      480, 152, 19, (74, 222, 128))
rodape(d, 'especial a 70: 400→239/400 (SDM 156)')
im.save(RAIZ / 'renders/539-cpu-energia-super-pronto.png')

# 540: quase-super/SDM do jogador -- Nuscas
# CPU respeita gradual em vez de entrar igual
im, d = fundo()
hud(d, '▲ MUSHI 22%', 0.22, '■ NUSCAS 66%', 0.66)
texto(d, 'QUASE-SUPER / SDM: RESPEITO (0.142.0)',
      480, 112, 26, (250, 204, 21))
sprite(im, 'mushi', 'soco', 300, 470, 300)
sprite(im, 'nuscas', 'bloquear', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_energia(d, 330, 232, 0.70,
              'SDM À VISTA · SUPER + VIDA BAIXA')
texto(d, 'defende mais · entra menos pra cima',
      480, 152, 19, (74, 222, 128))
rodape(d, 'risco perto 400→272/213 (60/65) · SDM 81→60')
im.save(RAIZ / 'renders/540-cpu-energia-respeito.png')

# 541: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA ENERGIA (0.142.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('gasto mantém · perde · perde SDM',
     'nível 1 · 2 · 3'),
    ('quase-super do oponente', '60–64 · 65–69'),
    ('ler a energia (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('especial a 70 (SDM · 100 mantém)',
     '400→239 (156 · 400)'),
    ('risco contra oponente 60/65',
     '400→272/213/400'),
    ('MAX a 70 · cancel especial a 70',
     '50→44% · 90→67,5%'),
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
im.save(RAIZ / 'renders/541-cpu-energia-matriz.png')
print('renders 539-541 ok')
