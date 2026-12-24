#!/usr/bin/env python3
"""Renders-espelho 455-457 (Mobile 0.114.0, Alex
4/6: CPU dele usa o kit dele -- avanco baixo sem
whiff de longe, unico lendo a defesa, avanco
baixo rapido lendo a guarda em pe, sumico curto
lendo a corrida, cancel do kit). Sprites reais
aprovados (poses limpas, sem fogo/camiseta
branca) + praca, espelhando as regras do
MainActivity.kt. NAO sao capturas do aparelho.
Guardados, nao mostrar ainda (3 img/3h).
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


def painel(d, titulo, linhas):
    d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
    d.rounded_rectangle([70, 494, 890, 530], 10,
                        fill=(10, 6, 24, 220),
                        outline=AMARELO, width=2)
    texto(d, titulo + ' — ' + ' · '.join(linhas),
          480, 512, 17, AMARELO)


# 455 CPU dele de longe: aproxima (nao avanco no vazio)
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ ALEX 92%', '▲ NUSCAS 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CPU DO ALEX USA O KIT (0.114.0)',
      480, 122, 25, AMARELO)
sprite(im, 'alex', 'correr2', 250, CHAO, 300)
sprite(im, 'nuscas', 'idle2', 790, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# faixa do alcance real do avanco baixo (~292px)
d.line([(250, CHAO - 8), (542, CHAO - 8)],
       fill=AMARELO + (200,), width=3)
texto(d, 'avanço baixo só alcança ~292', 396, CHAO - 30, 15,
      AMARELO)
for i in range(5):
    risco(d, 310 + i * 34, 330 - i * 12, 24, -28,
          AZUL if i % 2 == 0 else AZUL_CLARO)
painel(d, 'de longe aproxima',
       ['sem avanço no vazio gastando 20/30/50'])
im.save(OUT / '455-alex-cpu-kit-longe-luta.png')

# 456 leituras dele: unico x defesa, avanco baixo x
# guarda em pe, sumico curto x corrida
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'LEITURAS DA CPU DO ALEX (0.114.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('ÚNICO × DEFESA', 'agachar2',
     'defendendo 120–330: some atrás',
     'guarda troca de direção, +3'),
    ('BAIXO × GUARDA EM PÉ', 'soco',
     'defendendo em pé: avanço baixo',
     'baixo só defende agachado'),
    ('SUMIÇO CURTO × CORRIDA', 'correr2',
     'correndo pra cima: some pra trás',
     'protegido, arma pelas costas')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 0 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 17,
          AMARELO if i == 0 else ROXO)
    sprite(im, 'alex', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    for k in range(4):
        risco(d, x0 + 90 + k * 38, 300 - k * 16, 22, -28,
              AZUL if k % 2 == 0 else AZUL_CLARO)
    texto(d, linha1, x0 + 145, 416, 13, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'chance por dificuldade, nunca sempre — igual Batuta/Nuscas/Mushi/Darkness',
      480, 492, 16, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '456-alex-cpu-leituras-kit.png')

# 457 antes x agora: CPU generica x kit dele
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'ALEX 4/6: ANTES × AGORA (0.114.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CPU GENÉRICA)', 249, 96, 23, ROXO)
sprite(im, 'alex', 'correr2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'avanço de longe: whiff gastando 20/30/50', 249,
      408, 16, BRANCO)
texto(d, 'único/recuo sem ler a luta', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'alex', 'soco', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
for k in range(5):
    risco(d, 640 + k * 36, 320 - k * 18, 24, -28,
          AZUL if k % 2 == 0 else AZUL_CLARO)
texto(d, 'distância certa pra cada avanço dele', 711,
      408, 17, BRANCO)
texto(d, 'único/recuo/cancel lendo a luta', 711, 434,
      17, AZUL_CLARO)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '457-alex-cpu-antes-agora.png')
print('renders 455-457 gerados')
