#!/usr/bin/env python3
"""Renders-espelho 551-553 (0.146.0): CPU le a
vida do oponente por nivel (pressao gradual e
gasto sem overkill). Espelho conferido, nao e
captura do aparelho. Sprites aprovados, sem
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


# 551: Nuscas CPU pressiona Alex machucado
# (20%, nivel 2) sem devolver espaco
im, d = fundo()
hud(d, '▲ ALEX 20%', 0.20, '■ NUSCAS 64%', 0.64)
texto(d, 'CPU LÊ A SUA VIDA (0.146.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'alex', 'bloquear', 300, 470, 300)
sprite(im, 'nuscas', 'n_giro_alto', 640, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_vida(d, 330, 232, 0.20,
           'VIDA DELE 20% · NÍVEL 2 (SUPER MATA)')
texto(d, 'pressiona sem devolver espaço', 480,
      152, 19, (74, 222, 128))
rodape(d, 'passivo mantido 400→323/250 (35/20%)')
im.save(RAIZ / 'renders/551-cpu-vida-oponente-pressao.png')

# 552: Piu em chip (5%): Darkness CPU guarda o
# super/MAX em vez de gastar overkill
im, d = fundo()
hud(d, '▲ PIU 5%', 0.05, '■ DARKNESS 58%', 0.58)
texto(d, 'SEM OVERKILL NO CHIP (0.146.0)', 480,
      112, 27, (250, 204, 21))
sprite(im, 'piu', 'bloquear', 300, 470, 300)
sprite(im, 'guigo', 'soco', 620, 470, 300, True)
d = ImageDraw.Draw(im, 'RGBA')
barra_vida(d, 330, 232, 0.05,
           'VIDA DELE 5% · NÍVEL 3 (CHIP)')
texto(d, 'guarda SUPER e MAX pro próximo round',
      480, 152, 19, (74, 222, 128))
rodape(d, 'super 147→107 · MAX 267→243 no chip')
im.save(RAIZ / 'renders/552-cpu-vida-oponente-chip.png')

# 553: matriz da leitura
im, d = fundo()
texto(d, 'LEITURA DA VIDA DELE (0.146.0)', 480, 56,
      28, (250, 204, 21))
linhas = [
    ('nível 1 · 2 · 3', '≤35% · ≤25% · chip'),
    ('ler a vida (fácil/normal/difícil)',
     '30 / 55 / 80%'),
    ('pressionar por nível (nunca veto)',
     '40 / 55% · chip fecha'),
    ('passivo mantido 100/35/20/chip',
     '400→323/250/92'),
    ('super 100/35/20/chip', '93→104/119/107'),
    ('MAX 100/35/20/chip', '211/211/200/243'),
    ('SDM pronto · castigo · attract',
     'respeita · manda · 2 lados'),
]
for i, (rot, val) in enumerate(linhas):
    y = 112 + i * 52
    d.rounded_rectangle([90, y - 22, 870, y + 22], 10,
                        fill=(24, 14, 44, 220),
                        outline=(139, 92, 246), width=2)
    texto(d, rot, 120, y, 20, (255, 255, 255), 'lm')
    texto(d, val, 840, y, 20, (250, 204, 21), 'rm')
rodape(d, 'espelho conferido · não é captura do aparelho')
im.save(RAIZ / 'renders/553-cpu-vida-oponente-matriz.png')
print('renders 551-553 ok')
