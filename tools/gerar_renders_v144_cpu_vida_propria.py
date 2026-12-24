#!/usr/bin/env python3
"""Renders-espelho 545-547 (0.144.0): CPU le a
propria vida por nivel (cuidado gradual e
gastar antes de cair). Espelho conferido, nao
e captura do aparelho. Sprites aprovados, sem
redesenho. Guardados, nao mostrar (regra 3
imagens/3h, proxima janela 22:04)."""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
fonte131 = (RAIZ / 'tools/gerar_renders_v131_'
            'castigo_oki.py').read_text()
exec(fonte131.split('# 506:')[0])


def barra_vida(d, x, y, frac, rotulo):
    d.rounded_rectangle([x, y, x + 300, y + 26], 6,
                        fill=(20, 14, 34, 230),
                        outline=(139, 92, 246), width=2)
    cor = (74, 222, 128) if frac > 0.35 else \
        (250, 204, 21) if frac > 0.25 else \
        (248, 113, 113)
    d.rounded_rectangle(
        [x + 3, y + 3, x + 3 + 294 * frac, y + 23],
        5, fill=cor + (255,))
    texto(d, rotulo, x + 150, y + 13, 16,
          (255, 255, 255))


# 545: Darkness CPU machucado (20%, nivel 2)
# se cuida: guarda em vez de especial punivel
im, d = fundo()
hud(d, '▲ ALEX 58%', 0.58, '■ DARKNESS 20%', 0.20)
texto(d, 'CPU LÊ A PRÓPRIA VIDA (0.144.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'soco', 300, 470, 300)
sprite(im, 'guigo', 'bloquear', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_vida(d, 330, 232, 0.20,
           'VIDA DELA 20% · NÍVEL 2 (SDM)')
texto(d, 'se cuida · defende mais certo', 480,
      152, 19, (74, 222, 128))
rodape(d, 'especial/pulo 400→323/250/178 (35/20/5%)')
im.save(RAIZ / 'renders/545-cpu-vida-cuidado.png')

# 546: Nuscas CPU em chip (5%, nivel 3) gasta
# antes de cair: MAX/cancel/super chamam mais
im, d = fundo()
hud(d, '▲ MUSHI 66%', 0.66, '■ NUSCAS 5%', 0.05)
texto(d, 'GASTAR ANTES DE CAIR (0.144.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'mushi', 'bloquear', 300, 470, 300)
sprite(im, 'nuscas', 'n_giro_alto', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_vida(d, 330, 232, 0.05,
           'VIDA DELA 5% · NÍVEL 3 (CHIP)')
texto(d, 'MAX · cancel · SUPER chamam mais', 480,
      152, 19, (74, 222, 128))
rodape(d, 'MAX 211→229/243/256 · super 93→112→147')
im.save(RAIZ / 'renders/546-cpu-vida-gastar.png')

# 547: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA VIDA (0.144.0)', 480, 56, 28,
      (250, 204, 21))
linhas = [
    ('nível 1 · 2 · 3', '≤35% · ≤25% · chip'),
    ('ler a vida (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('cuidar por nível (nunca veto)',
     '40 / 55 / 70%'),
    ('especial/pulo 35/20/5%',
     '400→323/250/178'),
    ('soco de perto 35/20/5%',
     '400/400/250/178'),
    ('super 100/35/20/5%', '93→112→147/147'),
    ('fechamento · desespero · attract',
     'manda · metade · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/547-cpu-vida-matriz.png')
print('renders 545-547 ok')
