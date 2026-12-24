#!/usr/bin/env python3
"""Renders-espelho 443-445 (Mobile 0.110.0, Nuscas
3/6: convidado PvP/replay ve as folhas dele
inteiras -- disparo especial/frente/recuo, saida
do unico e chegada da troca de lado inferidos do
snapshot, sem campo novo). Sprites reais aprovados
(poses limpas, sem janela) + praca, espelhando as
regras do MainActivity.kt. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3 imagens
a cada 3 horas)."""
import math
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468
fonte_v108 = (RAIZ / 'tools/gerar_renders_v108_nuscas_som.py') \
    .read_text().split('# 437 ondas')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v108_nuscas_som.py')}
exec(fonte_v108, ns)
praca, hud, texto, sprite = (ns['praca'], ns['hud'],
                             ns['texto'], ns['sprite'])
folha = ns['folha']
AMARELO, ROXO = ns['AMARELO'], ns['ROXO']
VERDE, VERDE2, BRANCO = ns['VERDE'], ns['VERDE2'], ns['BRANCO']


def folhas_arco(d, cx, cy, raio, n=9, flip=False):
    sinal = -1 if flip else 1
    for k in range(3):
        r = raio - 36 + k * 36
        d.arc([cx - r, cy - r, cx + r, cy + r],
              start=-72 if not flip else 108,
              end=72 if not flip else 252,
              fill=VERDE2, width=7 - k)
    for i in range(n):
        ang = -70 + i * 18
        r = raio + 40 + (i % 3) * 28
        folha(d, cx + sinal * math.cos(math.radians(ang)) * r,
              cy + math.sin(math.radians(ang)) * r,
              20, ang + 70 + i * 40,
              VERDE if i % 2 == 0 else VERDE2)


def painel(d, titulo, linhas):
    d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
    d.rounded_rectangle([70, 494, 890, 530], 10,
                        fill=(10, 6, 24, 220),
                        outline=AMARELO, width=2)
    texto(d, titulo + ' — ' + ' · '.join(linhas),
          480, 512, 17, AMARELO)


# 443 convidado: disparo do giro especial com folhas
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ NUSCAS 92%', '▲ ALEX 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CONVIDADO VÊ AS FOLHAS DELE (0.110.0)',
      480, 122, 25, AMARELO)
sprite(im, 'nuscas', 'chute', 330, CHAO, 300)
sprite(im, 'alex', 'idle2', 720, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
folhas_arco(d, 390, 290, 76, n=9)
texto(d, 'disparo do especial/frente/recuo: folhas iguais ao host',
      480, 452, 16, VERDE)
painel(d, 'PvP convidado + replay',
       ['inferido do snapshot, sem campo novo'])
im.save(OUT / '443-nuscas-convidado-disparo-folhas.png')

# 444 saida do unico, chegada e troca de lado
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'SAÍDA, CHEGADA E TROCA DE LADO (0.110.0)',
      480, 26, 28, AMARELO)
colunas = [
    ('SAÍDA DO ÚNICO', 'bloquear2',
     'folhas onde ele estava',
     'posição do snapshot anterior'),
    ('CHEGADA DO ÚNICO', 'chute2',
     'folhas onde ele surge',
     'do outro lado, girando'),
    ('TROCA DE LADO', 'chute',
     'acerto limpo cruzou o centro',
     'e o virado virou: folhas novas')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 1 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 20,
          AMARELO if i == 1 else ROXO)
    sprite(im, 'nuscas', pose, x0 + 145, 400, 240,
           flip=(i == 2))
    d = ImageDraw.Draw(im, 'RGBA')
    folhas_arco(d, x0 + 145, 270, 60, n=7, flip=(i == 2))
    texto(d, linha1, x0 + 145, 416, 14, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'whiff, defendido e salto de replay não soltam folha falsa',
      480, 492, 16, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '444-nuscas-convidado-saida-troca.png')

# 445 antes x agora no convidado/replay
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'NUSCAS 3/6: ANTES × AGORA (0.110.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CONVIDADO)', 249, 96, 23, ROXO)
sprite(im, 'nuscas', 'chute', 249, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'som do giro, sem folhas do disparo', 249,
      408, 16, BRANCO)
texto(d, 'único só com folha na chegada', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'nuscas', 'chute', 711, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
folhas_arco(d, 750, 260, 70, n=9)
texto(d, 'folhas inteiras, iguais ao host', 711,
      408, 17, BRANCO)
texto(d, 'saída + chegada + troca de lado', 711, 434,
      17, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '445-nuscas-convidado-antes-agora.png')
print('renders 443-445 gerados')
