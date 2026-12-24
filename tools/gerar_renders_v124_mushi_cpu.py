#!/usr/bin/env python3
"""Renders-espelho 485-487 (Mobile 0.124.0, Mushi
6/6: CPU dele usa o kit de judo -- agarrao sem
whiff de longe, contra-ataque so na janela
real, avanco lendo a defesa, postura recuando
lendo a corrida, cancel do kit, CPU adversaria
respeitando a postura). Sprites reais aprovados
(poses limpas, sem raio azul) + praca,
espelhando as regras do MainActivity.kt. NAO
sao capturas do aparelho. Guardados, nao
mostrar ainda (3/3h).
"""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468
fonte_v123 = (RAIZ / 'tools/gerar_renders_v123_mushi_som.py') \
    .read_text().split('# 482 ondas')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v123_mushi_som.py')}
exec(fonte_v123, ns)
praca, hud, texto, sprite = (ns['praca'], ns['hud'],
                             ns['texto'], ns['sprite'])
anel = ns['anel_tatame']
AMARELO, ROXO = ns['AMARELO'], ns['ROXO']
VERMELHO, AREIA, BRANCO = ns['VERMELHO'], ns['AREIA'], ns['BRANCO']


def painel(d, titulo, linhas):
    d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
    d.rounded_rectangle([70, 494, 890, 530], 10,
                        fill=(10, 6, 24, 220),
                        outline=AMARELO, width=2)
    texto(d, titulo + ' — ' + ' · '.join(linhas),
          480, 512, 17, AMARELO)


# 485 CPU dele de longe: aproxima (nao agarrao no vazio)
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ MUSHI 92%', '▲ ALEX 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CPU DO MUSHI USA O KIT (0.124.0)',
      480, 122, 25, AMARELO)
sprite(im, 'mushi', 'correr2', 250, CHAO, 300)
sprite(im, 'alex', 'idle2', 790, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# faixa do alcance real do agarrao (~238-251px)
d.line([(250, CHAO - 8), (495, CHAO - 8)],
       fill=AMARELO + (200,), width=3)
texto(d, 'agarrão só alcança ~238–251', 372, CHAO - 30, 15,
      AMARELO)
for i in range(4):
    anel(d, 320 + i * 52, 330 - i * 14, 20,
         VERMELHO if i % 2 else AREIA)
painel(d, 'de longe aproxima',
       ['sem agarrão no vazio gastando 20/30/50'])
im.save(OUT / '485-mushi-cpu-kit-longe-luta.png')

# 486 leituras dele: contra-ataque x golpe vindo,
# avanco x defesa, postura x corrida
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'LEITURAS DA CPU DO MUSHI (0.124.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('CONTRA-ATAQUE × GOLPE', 'bloquear2',
     'soco/chute preparando: projeta',
     'sem golpe vindo não gasta 25'),
    ('AVANÇO × DEFESA', 'correr2',
     'defendendo: agarrão fura a guarda',
     'escape de agarrão vale'),
    ('POSTURA × CORRIDA', 'andar2',
     'correndo pra cima: recua de guarda',
     'bater nela projeta quem bateu')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 0 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 16,
          AMARELO if i == 0 else ROXO)
    sprite(im, 'mushi', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    for k in range(3):
        anel(d, x0 + 80 + k * 60, 310 - k * 18, 18,
             VERMELHO if k == 1 else AREIA)
    texto(d, linha1, x0 + 145, 416, 13, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'cancel palma→avanço · chute→projeção · chance por dificuldade, nunca sempre',
      480, 492, 16, AREIA)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '486-mushi-cpu-leituras-kit.png')

# 487 antes x agora: CPU generica x kit dele
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'MUSHI 6/6: ANTES × AGORA (0.124.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CPU GENÉRICA)', 249, 96, 23, ROXO)
sprite(im, 'mushi', 'correr2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'agarrão de longe: whiff gastando 20/30/50', 249,
      408, 15, BRANCO)
texto(d, 'contra-ataque 55% fixo, postura vazia', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'mushi', 'bloquear2', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(4):
    anel(d, 640 + k * 48, 320 - k * 18, 19,
         VERMELHO if k == 2 else AREIA)
texto(d, 'distância certa pra cada agarrão dele', 711,
      408, 17, BRANCO)
texto(d, 'postura/avanço/cancel lendo a luta', 711,
      434, 16, AREIA)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '487-mushi-cpu-antes-agora.png')
print('renders 485-487 gerados')
