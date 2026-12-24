#!/usr/bin/env python3
"""Renders-espelho 422-424 (Mobile 0.103.0, Batuta
2/6: leitura sismica dele -- trilha sismica, placa
da armadura na janela real, rachadura no chao +
poeira terrosa, escape do Agarrão Forte).
Sprites reais aprovados + praca, espelhando as
formulas do MainActivity.kt. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3/3h).
"""
import math
import pathlib
import random
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, hud = ns['praca'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
LARANJA = (249, 115, 22)
BRANCO = (255, 255, 255)
TERRA = (176, 128, 92)


def sprite(im, quem, pose, cx, chao, altura, flip=False,
           larg_fator=0.82):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height
                      * larg_fator))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def rachadura(d, x, dir_, forca, prog=0.85):
    """Espelho do Efeito tipo 6 do MainActivity."""
    alcance = 46 * forca * (0.35 + prog * 1.15)
    semente = x * 0.61
    fracs = [1.0, 0.78, 0.55, 0.34, -0.30, -0.52, -0.72]
    for i, fd in enumerate(fracs):
        comp = alcance * abs(fd) * (
            0.75 + 0.45 * abs(math.sin(semente + i * 2.17)))
        sinal = dir_ if fd >= 0 else -dir_
        desvio = (i - 3) * 3.2
        pts = [(x, CHAO - 1),
               (x + sinal * comp * 0.38,
                CHAO - 1 + desvio * 0.4
                + math.sin(semente + i) * 2.5),
               (x + sinal * comp * 0.72,
                CHAO - 1 + desvio * 0.75
                - math.sin(semente * 1.3 + i) * 2),
               (x + sinal * comp, CHAO - 1 + desvio)]
        d.line(pts, fill=(42, 26, 18, 230), width=4,
               joint='curve')
        d.line(pts, fill=LARANJA + (215,), width=2,
               joint='curve')
    rng = random.Random(int(x))
    for i in range(11):
        lado = -dir_ if i % 3 == 0 else dir_
        px = x + lado * rng.uniform(8, 62) * forca
        py = CHAO - rng.uniform(2, 26) * forca
        r = rng.uniform(7, 17) * forca
        cor = (249, 160, 80) if i % 4 == 0 else TERRA
        d.ellipse([px - r, py - r * 0.7, px + r,
                   py + r * 0.7], fill=cor + (95,))


def trilha(d, cx, cy, s=1.0, intensidade=0.95):
    """Espelho de desenharTrilhaSismica (frente=+x)."""
    alfa = int(210 * intensidade)
    d.polygon([(cx - 34 * s, cy - 14 * s),
               (cx + 150 * s, cy - 4 * s),
               (cx + 158 * s, cy + 12 * s),
               (cx - 30 * s, cy + 22 * s)],
              fill=TERRA + (int(alfa * 0.42),))
    for k in range(3):
        raio = (34 + k * 30) * s * (0.72 + intensidade * 0.38)
        d.arc([cx + 58 * s - raio, cy - raio,
               cx + 58 * s + raio, cy + raio],
              start=-62, end=62,
              fill=(249, 115 - k * 24, 22,
                    int(alfa * (1 - k * 0.26))),
              width=int((8 - k * 2) * s))
    d.ellipse([cx + 44 * s, cy - 7 * s, cx + 92 * s,
               cy + 7 * s], fill=(255, 220, 130,
                                   int(alfa * 0.85)))


def placa(d, cx, cy, s=1.0):
    """Espelho de desenharArmaduraBatuta."""
    for k in range(2):
        raio = (46 + k * 17) * s
        for seg in range(3):
            d.arc([cx - raio, cy - raio, cx + raio,
                   cy + raio],
                  start=-58 + seg * 42, end=-28 + seg * 42,
                  fill=(249, 140 - k * 30, 30,
                        225 - k * 45),
                  width=int((6.5 - k * 2) * s))
    for i in range(4):
        ang = -0.9 + i * 0.55
        r0 = 72 * s
        d.line([cx + math.cos(ang) * r0,
                cy + math.sin(ang) * r0,
                cx + math.cos(ang) * (r0 + 15 * s),
                cy + math.sin(ang) * (r0 + 15 * s)],
               fill=(255, 200, 110, 230), width=3)


def painel(d, y0, titulo, linhas):
    # legenda embaixo, sem cobrir rosto/placa/trilha
    d.rounded_rectangle([130, 476, 830, 532], 10,
                        fill=(10, 5, 24, 228),
                        outline=(139, 92, 246), width=2)
    texto(d, titulo, 480, 480, 19, AMARELO)
    texto(d, ' · '.join(linhas), 480, 505, 14, BRANCO)


# 422 ombrada com armadura ativa absorvendo o soco
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
rachadura(d, 430, 1, 0.85)
sprite(im, 'rodolpho', 'especial2', 400, CHAO, 340)
sprite(im, 'alex', 'soco', 640, CHAO, 330, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
trilha(d, 400, CHAO - 340 * 0.68, 1.0)
placa(d, 452, CHAO - 340 * 0.70, 1.0)
hud(im, 'BATUTA', 'ALEX')
painel(d, 118, 'OMBRADA: ARMADURA ATIVA (0.103.0)',
       ['arcos laranja no ombro = guard point ligado',
        'soco leve absorvido: metade do dano, sem travar'])
im.save(OUT / '422-batuta-armadura-trilha-luta.png')

# 423 disparo do Punho Sismico rachando o chao
im = praca(dx=40, t=3.1)
d = ImageDraw.Draw(im, 'RGBA')
rachadura(d, 330, 1, 1.25)
sprite(im, 'rodolpho', 'soco', 300, CHAO, 340)
sprite(im, 'nuscas', 'bloquear', 760, CHAO, 330, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
trilha(d, 300, CHAO - 340 * 0.66, 1.0)
# onda do Punho avancando (arcos de sempre)
for k in range(3):
    raio = 16 + k * 13
    d.arc([560 - raio, CHAO - 250 - raio, 560 + raio,
           CHAO - 250 + raio], start=-58, end=58,
          fill=(249, 115 - k * 22, 22, 235 - k * 55),
          width=7 - k)
d.ellipse([547, CHAO - 257, 573, CHAO - 243],
          fill=(255, 220, 130))
hud(im, 'BATUTA', 'NUSCAS')
painel(d, 118, 'PUNHO SÍSMICO: O CHÃO RACHA (0.103.0)',
       ['disparo e contato limpo racham o piso',
        'poeira terrosa dele, não a lavanda de todo mundo'])
im.save(OUT / '423-batuta-punho-rachadura-luta.png')

# 424 antes x agora: escape do agarrao + smear
im = praca(dx=0, t=1.4)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'BATUTA 2/6: ANTES × AGORA (0.103.0)',
      480, 26, 30, AMARELO)
# esquerda: antes (cunha branca/compartilhada, sem escape)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES', 249, 96, 24, ROXO)
sprite(im, 'rodolpho', 'especial2', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
d.polygon([(160, 235), (348, 247), (348, 267),
           (160, 277)], fill=(239, 68, 68, 80))
d.line([180, 256, 340, 260], fill=BRANCO + (160,),
       width=5)
texto(d, 'smear igual ao do Mushi', 249, 408, 17, BRANCO)
texto(d, 'escape NÃO funcionava no Agarrão', 249, 434,
      17, (248, 113, 113))
# direita: agora
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
sprite(im, 'rodolpho', 'especial2', 640, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
trilha(d, 640, 400 - 250 * 0.68, 0.8)
placa(d, 682, 400 - 250 * 0.70, 0.8)
for i in range(9):  # poeira terrosa nos pes
    px = 640 + (i - 4) * 26
    d.ellipse([px - 12, 388, px + 12, 402],
              fill=TERRA + (90,))
texto(d, 'trilha sísmica + placa da armadura', 711, 408,
      17, BRANCO)
texto(d, 'ESCAPOU DO AGARRÃO! vale igual ao Mushi',
      711, 434, 17, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '424-batuta-sismico-antes-agora.png')
print('renders 422-424 gerados')
