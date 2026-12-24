#!/usr/bin/env python3
"""Renders-espelho 383-385 (Mobile 0.90.0 clips do
dash pra frente e da freada/skid). Sprites reais
aprovados nas poses/alturas (fatorPose x escY) e
rotacoes lidas dos clips no MainActivity.kt +
paineis. NAO sao capturas do aparelho. Guardados,
nao mostrar ainda (3 img/3h)."""
import pathlib
import re
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)
FATOR = {'idle2': 1.0, 'idle3': 1.0, 'andar': 0.99,
         'andar2': 0.99, 'andar3': 0.99, 'correr': 0.94,
         'correr2': 0.94, 'correr3': 0.94}


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini)) if x > 0)
    filme = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            KT[ini:fim], re.S):
        args = q.group(3)

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        filme.append((q.group(1), num('escY', 1.0),
                      num('rot', 0.0)))
    return filme


DASH = parse_clip('DASH_FRENTE')
FREDA = parse_clip('FREDA')
assert len(DASH) == 11 and len(FREDA) == 10


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           alfa=255, flip=False, escx=1.0):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    sp = sp.resize((max(8, int(altura * escx)), altura),
                   Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:
        sp = sp.rotate(-rot if not flip else rot,
                       resample=Image.BICUBIC, expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def painel(im, titulo):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
    d.rounded_rectangle([60, 46, 900, 494], 18,
                        fill=(18, 14, 36, 240),
                        outline=AMARELO, width=3)
    texto(d, titulo, 480, 86, 29, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


def tira(im, d, filme, quem, chao, altura, rotulo):
    texto(d, rotulo, 480, chao - altura - 26, 20, ROXO)
    n = len(filme)
    passo = 880 // n
    x0 = 480 - passo * (n - 1) // 2
    for k, (pose, escy, rot) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 34, chao - 3, cx + 34, chao + 8],
                  fill=(0, 0, 0, 140))
        sprite(im, quem, pose, cx, chao,
               int(altura * FATOR[pose] * escy), rot)
        texto(d, f'f{k}', cx, chao + 18, 16, AZUL)


# 383 tiras do dash pra frente e da freada
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'DASH PRA FRENTE E FREADA — CLIPS (0.90.0)',
      480, 40, 29, AMARELO)
tira(im, d, DASH, 'guigo', 252, 128,
     'dash frente: 11 subquadros, impulso e disparo inclinado')
tira(im, d, FREDA, 'rodolpho', 478, 128,
     'freada: 10 ticks, tronco pra trás até a guarda')
texto(d, 'caixa do estado real · parar continua parando na hora',
      480, 522, 18, BRANCO)
im.save(OUT / '383-dash-frente-freada-tiras.png')

# 384 luta: dash do Darkness e freada defendendo do Piu
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ PIU 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'DASH DISPARA, FREADA SEGURA (0.90.0)',
      480, 122, 27, AMARELO)
# rastro do dash (fantasmas atras, sem segundo rosto)
for k, (pose, escy, rot) in enumerate(DASH[2:8:2]):
    sprite(im, 'guigo', pose, 250 + k * 55, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot, alfa=55 + k * 25)
sprite(im, 'guigo', 'correr2', 430, CHAO + 4,
       int(162 * 0.94), rot=9)
# Piu freando defendendo (tronco pra tras, guarda depois)
sprite(im, 'piu', 'correr3', 640, CHAO + 4,
       int(162 * 0.94), rot=2.5, alfa=70, flip=True)
sprite(im, 'piu', 'andar', 700, CHAO + 4,
       int(162 * 0.99 * 0.97), rot=-5, flip=True)
d.rounded_rectangle([130, 494, 830, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Soltou a corrida: o corpo freia antes da guarda',
      480, 512, 19, AMARELO)
im.save(OUT / '384-dash-freada-luta.png')

# 385 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'DASH E FREADA: ANTES × AGORA (0.90.0)')
linha(d, 148, 'Dash antes', 'clip do correr reusado, sem impulso',
      AMARELO)
linha(d, 192, 'Dash agora', '11 subquadros, disparo inclinado')
linha(d, 236, 'Freada antes', 'não existia: troca seca pra guarda',
      AMARELO)
linha(d, 280, 'Freada agora', '10 ticks, tronco pra trás e assenta')
linha(d, 324, 'Golpe/hit/pulo', 'cancela o desenho, snap de sempre',
      AZUL)
linha(d, 368, 'Caixa por frame', 'a do estado real, dx = 0', AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo',
      AZUL)
texto(d, '554 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '385-dash-freada-antes-agora.png')
print('renders 383-385 ok')
