#!/usr/bin/env python3
"""Renders-espelho 440-442 (Mobile 0.109.0, Nuscas
3/6: CPU dele usa o kit giratorio -- giro sem
whiff de longe, unico lendo a defesa, recuo
lendo a corrida, cancel do kit). Sprites reais
aprovados (poses limpas, sem janela) + praca,
espelhando as regras do MainActivity.kt. NAO
sao capturas do aparelho. Guardados, nao mostrar
ainda (3 imagens a cada 3 horas).
"""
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


def folhas_arco(d, cx, cy, raio, n=9):
    for k in range(3):
        r = raio - 36 + k * 36
        d.arc([cx - r, cy - r, cx + r, cy + r],
              start=-72, end=72, fill=VERDE2, width=7 - k)
    for i in range(n):
        ang = -70 + i * 18
        r = raio + 40 + (i % 3) * 28
        folha(d, cx + math.cos(math.radians(ang)) * r,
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


# 440 CPU dele de longe: aproxima (nao giro no vazio)
im = praca(dx=14, t=2.6)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 90))
hud(im, '■ NUSCAS 92%', '▲ ALEX 88%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CPU DO NUSCAS USA O KIT (0.109.0)',
      480, 122, 25, AMARELO)
sprite(im, 'nuscas', 'correr2', 250, CHAO, 300)
sprite(im, 'alex', 'idle2', 790, CHAO, 300, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
# faixa do alcance real do giro (~275px)
d.line([(250, CHAO - 8), (525, CHAO - 8)],
       fill=AMARELO + (200,), width=3)
texto(d, 'giro só alcança ~275', 387, CHAO - 30, 15,
      AMARELO)
folhas_arco(d, 300, 300, 70, n=5)
painel(d, 'de longe aproxima',
       ['sem giro no vazio gastando 20/30/50'])
im.save(OUT / '440-nuscas-cpu-kit-longe-luta.png')

# 441 leituras dele: unico x defesa, recuo x corrida,
# cancel soco->unico
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'LEITURAS DA CPU DO NUSCAS (0.109.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('ÚNICO × DEFESA', 'chute2',
     'defendendo a 120–300: muda de lado',
     'sem dano, guarda troca de direção'),
    ('RECUO × CORRIDA', 'bloquear2',
     'correndo pra cima: sai girando',
     'protegido, empurra quem encosta'),
    ('CANCEL DO KIT', 'soco',
     'soco fecha no único',
     'giro que trocou fecha no soco')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 0 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 21,
          AMARELO if i == 0 else ROXO)
    sprite(im, 'nuscas', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    if i == 0:
        folhas_arco(d, x0 + 145, 270, 60, n=6)
    texto(d, linha1, x0 + 145, 416, 13, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'chance por dificuldade, nunca sempre — igual Batuta/Mushi/Alex/Darkness',
      480, 492, 16, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '441-nuscas-cpu-leituras-kit.png')

# 442 antes x agora: CPU generica x kit giratorio
im = praca(dx=24, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'NUSCAS 3/6: ANTES × AGORA (0.109.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CPU GENÉRICA)', 249, 96, 23, ROXO)
sprite(im, 'nuscas', 'correr2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'giro de longe: whiff gastando 20/30/50', 249,
      408, 16, BRANCO)
texto(d, 'único/recuo sem ler a luta', 249, 434, 16,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'nuscas', 'chute', 660, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
folhas_arco(d, 700, 260, 70, n=7)
texto(d, 'distância certa pra cada giro dele', 711,
      408, 17, BRANCO)
texto(d, 'único/recuo/cancel lendo a luta', 711, 434,
      17, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '442-nuscas-cpu-antes-agora.png')
print('renders 440-442 gerados')
