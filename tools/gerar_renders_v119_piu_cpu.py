#!/usr/bin/env python3
"""Renders-espelho 470-472 (Mobile 0.119.0, Piu
5/6: CPU dele usa o kit dele -- rodado sem whiff
de longe, esforco so em janela segura, critico
armado lendo a abertura e guardado contra a
guarda, rodado curto lendo a defesa, recuo
tropecando lendo a corrida, cancel do kit).
Sprites reais aprovados (poses limpas, sem
teclado/nota solta) + praca, espelhando as
regras do MainActivity.kt. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3/3h).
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


# 470 CPU dele de longe: aproxima (nao rodado no vazio)
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ PIU 92%', '▲ NUSCAS 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CPU DO PIU USA O KIT (0.119.0)',
      480, 122, 25, AMARELO)
sprite(im, 'piu', 'correr2', 250, CHAO, 300)
sprite(im, 'nuscas', 'idle2', 790, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# faixa do alcance real do rodado (~261-271px)
d.line([(250, CHAO - 8), (515, CHAO - 8)],
       fill=AMARELO + (200,), width=3)
texto(d, 'rodado só alcança ~261–271', 382, CHAO - 30, 15,
      AMARELO)
for i in range(4):
    anel(d, 320 + i * 52, 330 - i * 14, 20, AZUL)
painel(d, 'de longe aproxima',
       ['sem rodado no vazio gastando 20/30/50'])
im.save(OUT / '470-piu-cpu-kit-longe-luta.png')

# 471 leituras dele: esforco x janela, critico x
# abertura, recuo x corrida
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'LEITURAS DA CPU DO PIU (0.119.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('ESFORÇO × JANELA SEGURA', 'taunt',
     'longe ou rival caído: rima e cura',
     'colado/vida cheia não sai'),
    ('CRÍTICO × ABERTURA', 'chute',
     '4º RODADO sem defesa: x1,6',
     'na guarda vira rodado curto'),
    ('RECUO × CORRIDA', 'correr2',
     'correndo pra cima: tropeça pra trás',
     'caixa empurra quem encosta')]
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
    for k in range(3):
        anel(d, x0 + 80 + k * 60, 310 - k * 18, 18,
             AMARELO if k == 1 else AZUL)
    texto(d, linha1, x0 + 145, 416, 13, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'rodado curto lê a defesa · chance por dificuldade, nunca sempre',
      480, 492, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '471-piu-cpu-leituras-kit.png')

# 472 antes x agora: CPU generica x kit dele
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'PIU 5/6: ANTES × AGORA (0.119.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CPU GENÉRICA)', 249, 96, 23, ROXO)
sprite(im, 'piu', 'correr2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'rodado de longe: whiff gastando 20/30/50', 249,
      408, 15, BRANCO)
texto(d, 'esforço colado, crítico na guarda', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'piu', 'chute', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(4):
    anel(d, 640 + k * 48, 320 - k * 18, 19,
         AMARELO if k == 2 else AZUL)
texto(d, 'distância certa pra cada rodado dele', 711,
      408, 17, BRANCO)
texto(d, 'esforço/crítico/recuo/cancel lendo a luta', 711,
      434, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '472-piu-cpu-antes-agora.png')
print('renders 470-472 gerados')
