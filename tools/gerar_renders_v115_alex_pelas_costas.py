#!/usr/bin/env python3
"""Renders-espelho 458-460 (Mobile 0.115.0, Alex
4/6: pelas costas dele fura a guarda da CPU --
soco/chute com +3 e CORTE PELAS COSTAS nao sao
mais defendidos sempre; a CPU troca a direcao
da guarda com chance por dificuldade, igual ao
cruzado). Sprites reais aprovados (poses
limpas, sem fogo/camiseta branca) + praca,
espelhando as regras do MainActivity.kt. NAO
sao capturas do aparelho. Guardados, nao
mostrar ainda (3 img/3h).
"""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468
fonte_v113 = (RAIZ / 'tools/gerar_renders_v113_alex_som.py') \
    .read_text().split('# 452 ondas')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v113_alex_som.py')}
exec(fonte_v113, ns)
praca, hud, texto, sprite = (ns['praca'], ns['hud'],
                             ns['texto'], ns['sprite'])
risco = ns['risco']
AMARELO, ROXO = ns['AMARELO'], ns['ROXO']
AZUL, AZUL_CLARO, BRANCO = ns['AZUL'], ns['AZUL_CLARO'], ns['BRANCO']
VERMELHO = (248, 113, 113)


def painel(d, titulo, linhas):
    d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
    d.rounded_rectangle([70, 494, 890, 530], 10,
                        fill=(10, 6, 24, 220),
                        outline=AMARELO, width=2)
    texto(d, titulo + ' — ' + ' · '.join(linhas),
          480, 512, 17, AMARELO)


# 458 sumico pelas costas: Alex atras, defensor
# de costas pra ele (guarda na direcao errada)
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ ALEX 92%', '▲ NUSCAS 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PELAS COSTAS DO ALEX (0.115.0)',
      480, 122, 25, AMARELO)
sprite(im, 'nuscas', 'bloquear', 560, CHAO, 300, flip=True)
sprite(im, 'alex', 'agachar2', 720, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PELAS COSTAS!', 720, 152, 19,
      (254, 215, 170))
for i in range(5):
    risco(d, 640 + i * 30, 330 - i * 12, 24, 28,
          AZUL if i % 2 == 0 else AZUL_CLARO)
texto(d, 'guarda pra lá não defende aqui', 480,
      CHAO - 30, 15, AMARELO)
painel(d, 'surgiu atrás, +3 armado',
       ['a CPU precisa trocar a direção da guarda'])
im.save(OUT / '458-alex-pelas-costas-guarda-cpu.png')

# 459 chances de troca por dificuldade
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'CPU TROCA A GUARDA A TEMPO? (0.115.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('FÁCIL 25%', 'agachar2',
     'quase sempre entra limpo',
     'soco/chute +3 pelas costas'),
    ('NORMAL 55%', 'soco',
     'metade das vezes troca',
     'igual ao cruzado aéreo'),
    ('DIFÍCIL 85%', 'correr2',
     'quase sempre troca',
     'nunca sempre, chefão teto 85%')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 1 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 19,
          AMARELO if i == 1 else ROXO)
    sprite(im, 'alex', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    for k in range(4):
        risco(d, x0 + 90 + k * 38, 300 - k * 16, 22, -28,
              AZUL if k % 2 == 0 else AZUL_CLARO)
    texto(d, linha1, x0 + 145, 416, 14, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'treino não sorteia · PvP o amigo troca de verdade · sem campo novo',
      480, 492, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '459-alex-pelas-costas-chances.png')

# 460 antes x agora
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'ALEX 4/6: ANTES × AGORA (0.115.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CPU DEFENDIA SEMPRE)', 249, 96, 21, ROXO)
sprite(im, 'alex', 'agachar2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'pelas costas defendido de graça', 249,
      408, 16, BRANCO)
texto(d, 'o kit dele perdia a função', 249, 434, 16,
      VERMELHO)
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'alex', 'soco', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(5):
    risco(d, 640 + k * 36, 320 - k * 18, 24, -28,
          AZUL if k % 2 == 0 else AZUL_CLARO)
texto(d, 'CPU troca a guarda com chance', 711,
      408, 17, BRANCO)
texto(d, 'falhou a troca, entra limpo', 711, 434,
      17, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '460-alex-pelas-costas-antes-agora.png')
print('renders 458-460 gerados')
