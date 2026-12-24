#!/usr/bin/env python3
"""Renders-espelho 425-427 (Mobile 0.104.0, Batuta
2/6: paridade do convidado PvP/replay dele --
disparo do Punho/onda soando e rachando no
convidado, unico soando no efeito (agarrão x
ombrada x escape), ombrada do unico atravessando
invulneravel). Sprites reais aprovados + praca,
espelhando as formulas do MainActivity.kt. NAO
sao capturas do aparelho. Guardados, nao mostrar
ainda (3/3h).
"""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'

# reaproveita sprite/rachadura/trilha/placa/painel
# e as cores do espelho v103, sem gerar os dele
fonte_v103 = (RAIZ / 'tools/gerar_renders_v103_batuta_sismico.py') \
    .read_text().split('# 422 ombrada')[0]
ns = {'__file__': str(
    RAIZ / 'tools/gerar_renders_v103_batuta_sismico.py')}
exec(fonte_v103, ns)
praca, hud = ns['praca'], ns['hud']
texto, sprite = ns['texto'], ns['sprite']
rachadura, trilha, placa = ns['rachadura'], ns['trilha'], ns['placa']
painel = ns['painel']
AMARELO, ROXO, VERDE = ns['AMARELO'], ns['ROXO'], ns['VERDE']
LARANJA, BRANCO, TERRA = ns['LARANJA'], ns['BRANCO'], ns['TERRA']
VW, VH, CHAO = ns['VW'], ns['VH'], ns['CHAO']


def onda(d, cx, cy, escala=1.0):
    for k in range(3):
        raio = (16 + k * 13) * escala
        d.arc([cx - raio, cy - raio, cx + raio, cy + raio],
              start=-58, end=58,
              fill=(249, 115 - k * 22, 22, 235 - k * 55),
              width=max(2, int((7 - k) * escala)))
    d.ellipse([cx - 13 * escala, cy - 7 * escala,
               cx + 13 * escala, cy + 7 * escala],
              fill=(255, 220, 130))


# 425 convidado: disparo do Punho soa e racha igual ao host
im = praca(dx=20, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
sprite(im, 'rodolpho', 'soco', 300, CHAO, 340)
sprite(im, 'alex', 'bloquear', 740, CHAO, 330, flip=True)
d = ImageDraw.Draw(im, 'RGBA')
rachadura(d, 330, 1, 1.35)
trilha(d, 300, CHAO - 340 * 0.66, 1.0)
onda(d, 622, CHAO - 250)
hud(im, 'BATUTA', 'ALEX')
painel(d, 118, 'CONVIDADO PvP/REPLAY: DISPARO DELE (0.104.0)',
       ['projétil novo no snapshot = punhoSismico + rachadura',
        'antes só o host ouvia e via o chão rachar'])
im.save(OUT / '425-batuta-convidado-disparo-luta.png')

# 426 unico no efeito: agarrão x ombrada x escape
im = praca(dx=0, t=1.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'ÚNICO DO BATUTA NO CONVIDADO (0.104.0)',
      480, 26, 29, AMARELO)
colunas = [
    ('PEGOU', 'especial2', 'agarraoBatuta no efeito',
     'golpeAgarrao ligado no snapshot'),
    ('DE LONGE', 'correr2', 'ombradaBatuta no efeito',
     'golpeAgarrao desligou: virou ombrada'),
    ('ESCAPOU', 'bloquear2', 'som do escape manda',
     'aviso de escape sem queda de vida')]
for i, (titulo, pose, linha1, linha2) in enumerate(colunas):
    x0 = 30 + i * 310
    d.rounded_rectangle([x0, 84, x0 + 290, 470], 14,
                        fill=(24, 16, 40, 235),
                        outline=AMARELO if i == 0 else ROXO,
                        width=2)
    texto(d, titulo, x0 + 145, 98, 23,
          AMARELO if i == 0 else ROXO)
    sprite(im, 'rodolpho', pose, x0 + 145, 400, 240)
    d = ImageDraw.Draw(im, 'RGBA')
    if i == 0:
        trilha(d, x0 + 145, 400 - 240 * 0.66, 0.75)
    if i == 2:
        texto(d, 'ESCAPOU DO AGARRÃO!', x0 + 145, 150, 17,
              VERDE)
    texto(d, linha1, x0 + 145, 416, 16, BRANCO)
    texto(d, linha2, x0 + 145, 442, 14, (200, 180, 230))
texto(d, 'antes: unicoBatuta longo no início, sem saber o desfecho',
      480, 492, 16, (248, 113, 113))
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 516, 15, ROXO)
im.save(OUT / '426-batuta-convidado-unico-efeito.png')

# 427 antes x agora: convidado generico x dele +
# ombrada do unico atravessando invulneravel
im = praca(dx=30, t=3.4)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 185))
texto(d, 'BATUTA 2/6: ANTES × AGORA (0.104.0)',
      480, 26, 30, AMARELO)
d.rounded_rectangle([36, 84, 462, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=(110, 96, 150), width=2)
texto(d, 'ANTES (CONVIDADO)', 249, 96, 23, ROXO)
sprite(im, 'rodolpho', 'soco', 190, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
onda(d, 350, 400 - 185, 0.8)
texto(d, 'disparo mudo, chão sem rachar', 249, 408, 17,
      BRANCO)
texto(d, 'ombrada empurrava invulnerável', 249, 434, 17,
      (248, 113, 113))
d.rounded_rectangle([498, 84, 924, 470], 14,
                    fill=(24, 16, 40, 235),
                    outline=AMARELO, width=2)
texto(d, 'AGORA', 711, 96, 24, AMARELO)
# rachadura sob o disparo (chao do painel ~400)
for i in range(9):
    px = 640 + (i - 4) * 26
    d.ellipse([px - 12, 388, px + 12, 402],
              fill=TERRA + (90,))
d.line([(600, 399), (640, 396), (690, 399)],
       fill=LARANJA + (220,), width=3)
sprite(im, 'rodolpho', 'soco', 640, 400, 250)
d = ImageDraw.Draw(im, 'RGBA')
trilha(d, 640, 400 - 250 * 0.66, 0.8)
onda(d, 810, 400 - 185, 0.8)
texto(d, 'disparo + rachadura nos dois aparelhos', 711,
      408, 17, BRANCO)
texto(d, 'ombrada atravessa invulnerável/caído', 711,
      434, 17, VERDE)
texto(d, 'espelho conferido — não é captura do aparelho',
      480, 500, 16, ROXO)
im.save(OUT / '427-batuta-convidado-antes-agora.png')
print('renders 425-427 gerados')
