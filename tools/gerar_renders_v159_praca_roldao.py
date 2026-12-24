#!/usr/bin/env python3
"""Renders-espelho 581-583 (Mobile 0.159.0 Praca da Roldao).

Reaproveita o espelho PIL da praca da 0.80.0
(tools/gerar_renders_v80_praca.py) so trocando o nome
visivel pra Praca da Roldao: placa do coreto, canto da
luta, OPCOES > Cenario e tela VS. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (regra 3/3h).
"""
import pathlib

from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'

# Executa so as funcoes do espelho v80 (sem os saves
# antigos 356-358), com o nome novo no lugar do velho.
fonte_v80 = (RAIZ / 'tools' /
             'gerar_renders_v80_praca.py').read_text()
prefixo = fonte_v80.split('# 356 luta na praca')[0]
prefixo = prefixo.replace('PRAÇA DA TURMA',
                          'PRAÇA DA ROLDÃO')
ns = {'__file__': str(RAIZ / 'tools' /
                      'gerar_renders_v80_praca.py')}
exec(compile(prefixo, 'gerar_renders_v80_praca.py',
             'exec'), ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']
VW, VH = ns['VW'], ns['VH']

# 581 luta: placa do coreto + nome no canto
im = praca(dx=12)
lutador(im, 'guigo', 'soco', 330)
lutador(im, 'alex', 'bloquear', 650, flip=True)
hud(im, '▲ DARKNESS 86%', '■ ALEX 64%')
# canto igual ao jogo: alinhado a direita em x=948
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([760, 510, VW, VH], fill=(34, 33, 50))
d.text((948, 532), 'PRAÇA DA ROLDÃO', font=fonte(11),
       fill=(255, 255, 255, 120), anchor='rm')
im.save(OUT / '581-luta-praca-da-roldao.png')

# 582 opcoes > cenario com o nome novo
im = praca(dx=-20, t=3.1)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 150))
d.rounded_rectangle([170, 90, 790, 450], 18,
                    fill=(18, 14, 36, 235),
                    outline=(250, 204, 21), width=3)
texto(d, 'OPÇÕES', 480, 130, 36, (250, 204, 21))
linhas = [('Tempo do round', '60'),
          ('Dificuldade', 'Normal'),
          ('Som', 'Ligado'), ('Música', 'Ligada'),
          ('Cenário', 'Praça da Roldão ◀ ▶'),
          ('Hitbox no treino', 'Desligada')]
for i, (a, b) in enumerate(linhas):
    y = 190 + i * 42
    if i == 4:
        d.rounded_rectangle([200, y - 18, 760, y + 18],
                            10, fill=(74, 30, 66))
    d.text((230, y), a, font=fonte(22),
           fill=(255, 255, 255), anchor='lm')
    d.text((730, y), b, font=fonte(22),
           fill=(250, 204, 21) if i == 4
           else (216, 180, 254), anchor='rm')
texto(d, 'Aleatório · Prática · Usina · Terror · '
      'Praça da Roldão', 480, 468, 18, (216, 180, 254))
im.save(OUT / '582-opcoes-cenario-praca-da-roldao.png')

# 583 tela VS anunciando o cenario (nomeCenario)
im = praca(dx=0, t=1.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 120))
lutador(im, 'guigo', 'taunt2', 250, altura=340)
lutador(im, 'rodolpho', 'taunt2', 710, altura=340,
        flip=True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'VS', 480, 240, 90, (250, 204, 21))
texto(d, 'DARKNESS', 250, 120, 34, (255, 255, 255))
texto(d, 'BATUTA', 710, 120, 34, (255, 255, 255))
texto(d, 'VS CPU · 1 contra 1', 480, 70, 32,
      (250, 204, 21))
texto(d, 'PRAÇA DA ROLDÃO', 480, 104, 20,
      (216, 180, 254))
im.save(OUT / '583-vs-praca-da-roldao.png')
print('renders 581-583 gerados em', OUT)
