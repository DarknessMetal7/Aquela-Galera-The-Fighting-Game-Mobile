#!/usr/bin/env python3
"""Renders-espelho 323-325 (Mobile 0.69.0, super).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes,
sem arte nova): congelada cinematografica com painel
do nome, onda gigante do Batuta em SDM e o elenco
com os seis nomes/comando. Nao e captura do aparelho;
aura/painel sao aproximacao de espelho do desenho
real (aura atras do sprite, rosto limpo).
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERMELHO = (255, 90, 70)
FUNDO = (22, 16, 36, 255)

def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)

def base(titulo, sub):
    im = Image.new('RGBA', (1280, 720), FUNDO)
    d = ImageDraw.Draw(im)
    for y in range(720):
        d.line([(0, y), (1280, y)],
               fill=(22 + y // 40, 16, 36 + y // 30, 255))
    d.text((40, 26), titulo, font=fonte(36), fill=BRANCO)
    d.text((40, 74), sub, font=fonte(21, False),
           fill=(200, 190, 230))
    d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
           'GUARDADO — não mostrar ainda', font=fonte(19),
           fill=AMARELO)
    return im, d

def chao(d, y=600):
    d.rectangle([0, y, 1280, 720], fill=(38, 30, 54, 255))
    d.line([(0, y), (1280, y)], fill=ROXO, width=3)

def sprite(pers, pose, altura, espelhar=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    return ImageOps.mirror(im) if espelhar else im

def por(im, spr, cx, chao_y):
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(chao_y - spr.height)))

def aura(im, cx, chao_y, cor, larg=210, alt=380):
    camada = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    d.ellipse([cx - larg / 2, chao_y - alt,
               cx + larg / 2, chao_y + 14],
              fill=cor + (70,), outline=cor + (190,), width=5)
    im.alpha_composite(camada)

def painel(d, nome, sdm=False):
    cor = VERMELHO if sdm else ROXO
    d.rounded_rectangle([330, 470, 950, 565], 16,
                        fill=(12, 4, 28, 240), outline=cor,
                        width=4)
    txt = ('SDM: ' if sdm else '') + nome + '!'
    d.text((640, 512), txt,
           font=fonte(42 if len(txt) <= 22 else 33),
           fill=AMARELO, anchor='mm')
    d.text((640, 546), 'GOLPE DE DESESPERO',
           font=fonte(19), fill=(216, 180, 254), anchor='mm')

def barra_energia(d, x, y, frac, sdm=False):
    d.rectangle([x, y, x + 320, y + 22],
                fill=(30, 20, 50, 255), outline=BRANCO, width=2)
    d.rectangle([x + 2, y + 2, x + 2 + 316 * frac, y + 20],
                fill=AMARELO)
    mx = x + 320 * 0.7
    d.line([(mx, y - 4), (mx, y + 26)], fill=AMARELO, width=4)
    if frac >= 0.7:
        d.text((x + 4, y + 30), 'SUPER PRONTO',
               font=fonte(18),
               fill=VERMELHO if sdm else AMARELO)

# 323 congelada do Darkness
im, d = base('SUPER — GARRAS DO ECLIPSE',
             'Baixo, baixo-frente, frente ×2 + ESPECIAL · '
             '70 de energia · congelada de 30f')
chao(d)
for i in range(7):
    d.line([(-60 + i * 220, 720), (240 + i * 220, 110)],
           fill=(92, 52, 150, 255), width=3)
aura(im, 420, 600, ROXO)
por(im, sprite('guigo', 'especial', 360), 420, 600)
por(im, sprite('alex', 'idle2', 340, espelhar=True), 900, 600)
painel(d, 'GARRAS DO ECLIPSE')
barra_energia(d, 40, 128, 0.82)
d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
       'GUARDADO — não mostrar ainda', font=fonte(19),
       fill=AMARELO)
im.save(REND / '323-super-congelada-darkness.png')

# 324 onda gigante SDM do Batuta
im, d = base('SDM — ONDA SÍSMICA GIGANTE',
             'Vida baixa (25% ou menos): +35% de dano · '
             'onda lenta que engole a normal e derruba')
chao(d)
aura(im, 320, 600, VERMELHO)
por(im, sprite('rodolpho', 'especial', 360), 320, 600)
for r, cor in [(150, (249, 115, 22)), (118, (239, 68, 68)),
               (86, AMARELO)]:
    d.arc([640 - r, 400 - r, 640 + r, 400 + r],
          start=300, end=60, fill=cor + (255,), width=16)
por(im, sprite('mushi', 'bloquear', 340, espelhar=True),
    980, 600)
painel(d, 'ONDA SÍSMICA GIGANTE', sdm=True)
barra_energia(d, 40, 128, 0.75, sdm=True)
d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
       'GUARDADO — não mostrar ainda', font=fonte(19),
       fill=AMARELO)
im.save(REND / '324-super-onda-gigante-sdm-batuta.png')

# 325 elenco e os seis supers
im, d = base('OS SEIS SUPERS DA TURMA',
             'Comando: baixo, baixo-frente, frente ×2 + '
             'ESPECIAL · 70 de energia · SDM com vida baixa')
chao(d)
elenco = [('guigo', 'DARKNESS', 'GARRAS DO ECLIPSE'),
          ('rodolpho', 'BATUTA', 'ONDA SÍSMICA GIGANTE'),
          ('nuscas', 'NUSCAS', 'GIRO SAMAMBAIA TOTAL'),
          ('piu', 'PIU', 'BEAT FINAL DA TURMA'),
          ('mushi', 'MUSHI', 'JUDÔ QUE JOGA LONGE'),
          ('alex', 'ALEX', 'CORTE PELAS COSTAS')]
for i, (pers, nome, golpe) in enumerate(elenco):
    cx = 130 + i * 205
    aura(im, cx, 560, ROXO, larg=150, alt=300)
    por(im, sprite(pers, 'especial', 280), cx, 560)
    d.text((cx, 578), nome, font=fonte(20), fill=BRANCO,
           anchor='mm')
    partes = golpe.split(' ')
    meio = (len(partes) + 1) // 2
    d.text((cx, 606), ' '.join(partes[:meio]),
           font=fonte(16), fill=AMARELO, anchor='mm')
    d.text((cx, 630), ' '.join(partes[meio:]),
           font=fonte(16), fill=AMARELO, anchor='mm')
d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
       'GUARDADO — não mostrar ainda', font=fonte(19),
       fill=AMARELO)
im.save(REND / '325-super-elenco-seis-nomes.png')
print('renders 323-325 gerados')
