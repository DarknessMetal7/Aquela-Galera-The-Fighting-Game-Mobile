#!/usr/bin/env python3
"""Renders-espelho 473-475 (Mobile 0.120.0, Piu
5/6: critico armado legivel + esforco sem nota
solta -- aviso CRITICO ARMADO! sobre ele quando
o proximo RODADO e o critico, inferido tambem
no convidado/replay; esforco le ESFORCO! sem
glifo de nota). Sprites reais aprovados (poses
limpas, sem teclado/nota solta) + praca,
espelhando as regras do MainActivity.kt. NAO
sao capturas do aparelho. Guardados, nao
mostrar ainda (3/3h).
"""
import pathlib
from PIL import ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468
fonte_v118 = (RAIZ / 'tools/gerar_renders_v118_piu_som.py') \
    .read_text().split('# 467 ondas')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v118_piu_som.py')}
exec(fonte_v118, ns)
praca, hud, texto, sprite = (ns['praca'], ns['hud'],
                             ns['texto'], ns['sprite'])
anel = ns['anel']
AMARELO, ROXO = ns['AMARELO'], ns['ROXO']
AZUL, AZUL_CLARO, BRANCO = ns['AZUL'], ns['AZUL_CLARO'], ns['BRANCO']


def painel(d, titulo, linhas):
    d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
    d.rounded_rectangle([70, 494, 890, 530], 10,
                        fill=(10, 6, 24, 220),
                        outline=AMARELO, width=2)
    texto(d, titulo + ' — ' + ' · '.join(linhas),
          480, 512, 17, AMARELO)


# 473 critico armado na luta: aviso sobre ele
im = praca(dx=10, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ PIU 92%', '▲ ALEX 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CRÍTICO ARMADO LEGÍVEL (0.120.0)',
      480, 122, 25, AMARELO)
sprite(im, 'piu', 'idle2', 300, CHAO, 300)
sprite(im, 'alex', 'idle2', 700, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CRÍTICO ARMADO!', 300, 152, 24, AMARELO)
for i in range(4):
    anel(d, 240 + i * 42, 250 - i * 10, 17,
         AMARELO if i == 3 else AZUL)
texto(d, 'próximo RODADO é o 4º: dano x1,6', 300,
      178, 15, BRANCO)
painel(d, 'sem contar de cabeça',
       ['aviso some ao gastar o crítico'])
im.save(OUT / '473-piu-critico-armado-luta.png')

# 474 esforco sem nota solta + inferencia do convidado
im = praca(dx=0, t=1.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'ESFORÇO SEM NOTA SOLTA (0.120.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('ESFORÇO!', 'taunt',
     'cura 4, devolve 10 (saldo -10)',
     'sem nota/instrumento sobre ele'),
    ('CONVIDADO INFERIDO', 'chute',
     'conta os RODADOs do snapshot',
     'duração do crítico ancora a conta'),
    ('SEEK SEM AVISO FALSO', 'correr2',
     'salto volta a desconhecido',
     'ancora de novo na fase 0/crítico')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 0 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 16,
          AMARELO if i == 0 else ROXO)
    sprite(im, 'piu', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    if i == 0:
        texto(d, 'ESFORÇO!', x0 + 145, 150, 20, AZUL_CLARO)
    for k in range(3):
        anel(d, x0 + 80 + k * 60, 310 - k * 18, 18,
             AMARELO if k == 1 else AZUL)
    texto(d, linha1, x0 + 145, 416, 13, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'apanhou no esforço: o texto apaga junto do hit',
      480, 492, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '474-piu-esforco-sem-nota.png')

# 475 antes x agora
im = praca(dx=20, t=3.0)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'PIU 5/6: ANTES × AGORA (0.120.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES', 249, 96, 23, ROXO)
sprite(im, 'piu', 'taunt', 249, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'crítico invisível: contar de cabeça', 249,
      408, 15, BRANCO)
texto(d, 'notas soltas sobre o esforço', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'piu', 'chute', 711, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CRÍTICO ARMADO!', 711, 140, 22, AMARELO)
texto(d, 'aviso na luta, convidado e replay', 711,
      408, 15, BRANCO)
texto(d, 'esforço lê ESFORÇO!, sem nota solta', 711,
      434, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 512, 15, ROXO)
im.save(OUT / '475-piu-critico-antes-agora.png')
print('renders 473-475 ok')
