#!/usr/bin/env python3
"""Renders-espelho 488-490 (Mobile 0.125.0, Mushi
6/6: auditoria da postura -- projetil nao e
contra-atacado e CPU adversaria respeita
especial/avanco/forte corpo a corpo). Sprites
reais aprovados (poses limpas, sem raio azul)
+ praca, espelhando as regras do
MainActivity.kt. NAO sao capturas do aparelho.
Guardados, nao mostrar ainda (3/3h).
"""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468
fonte = (RAIZ / 'tools/gerar_renders_v124_mushi_cpu.py') \
    .read_text().split('# 485')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v124_mushi_cpu.py')}
exec(fonte, ns)
praca, hud, texto, sprite = (ns['praca'], ns['hud'],
                             ns['texto'], ns['sprite'])
anel, painel = ns['anel'], ns['painel']
AMARELO, ROXO = ns['AMARELO'], ns['ROXO']
VERMELHO, AREIA, BRANCO = ns['VERMELHO'], ns['AREIA'], ns['BRANCO']
LARANJA = (249, 115, 22)

# 488 Punho Sismico furando a postura (projetil nao
# e contra-atacado; Mushi apanha/defende normal)
im = praca(dx=10, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ MUSHI 88%', '▲ BATUTA 90%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PUNHO FURA A POSTURA (0.125.0)', 480, 122, 25,
      AMARELO)
sprite(im, 'mushi', 'bloquear2', 300, CHAO, 300)
sprite(im, 'rodolpho', 'especial2', 720, CHAO, 300,
       flip=True)
d = ImageDraw.Draw(im, 'RGBA')
for i in range(5):  # arcos do Punho vindo da direita
    x = 640 - i * 62
    d.arc([x - 26, 268 - i * 4, x + 26, 330 - i * 4],
          100, 260, fill=LARANJA + (230 - i * 30,),
          width=5)
painel(d, 'projétil não é contra-atacado',
       ['agarrão e projétil furam a postura'])
im.save(OUT / '488-mushi-postura-projetil-luta.png')

# 489 o que a postura projeta x o que fura
im = praca(dx=0, t=1.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'POSTURA DO MUSHI: PROJETA × FURA (0.125.0)',
      480, 26, 27, AMARELO)
colunas = [
    ('PROJETA QUEM BATEU', 'bloquear2',
     'soco/chute/especial/avanço', 'corpo a corpo de perto'),
    ('FURA: AGARRÃO', 'correr2',
     'projeção do espelho entra', 'escape de agarrão vale'),
    ('FURA: PROJÉTIL', 'andar2',
     'Punho Sísmico encosta', 'defenda ou espere passar')]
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
texto(d, 'CPU adversária respeita com chance por dificuldade — nunca sempre',
      480, 492, 16, AREIA)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '489-mushi-postura-projeta-fura.png')

# 490 antes x agora da auditoria
im = praca(dx=20, t=3.0)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'MUSHI 6/6: AUDITORIA DA POSTURA (0.125.0)',
      480, 26, 28, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES', 249, 96, 23, ROXO)
sprite(im, 'rodolpho', 'especial2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'Punho projetava o Batuta de graça', 249, 408,
      15, BRANCO)
texto(d, 'CPU entrava de especial na postura', 249, 434,
      16, (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'mushi', 'bloquear2', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(4):
    anel(d, 640 + k * 48, 320 - k * 18, 19,
         VERMELHO if k == 2 else AREIA)
texto(d, 'projétil e agarrão furam a postura', 711, 408,
      17, BRANCO)
texto(d, 'CPU espera/defende, nunca sempre', 711, 434,
      16, AREIA)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '490-mushi-postura-antes-agora.png')
print('renders 488-490 gerados')
