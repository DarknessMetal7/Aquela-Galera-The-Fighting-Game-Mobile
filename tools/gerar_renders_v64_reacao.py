#!/usr/bin/env python3
"""Renders-espelho 308-310 (Mobile 0.64.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados + clips reais de
apanhar/bloquear/cair/levantar lidos do MainActivity.kt;
nao e captura do aparelho. Rosto limpo: nenhum fantasma
sobre o rosto (inbetween atras com alpha baixo).
"""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (74, 222, 128)
FUNDO = (22, 16, 36, 255)
FATOR = {'hit': 0.94, 'hit2': 0.94, 'bloquear': 0.97,
         'bloquear2': 0.97, 'cair': 0.34, 'cair2': 0.55,
         'levantar': 0.64, 'agachar2': 0.80, 'soco': 0.92}

def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)

def clip(nome, fim_marcador):
    ini = KT.index(f'val {nome} = ClipAnim')
    trecho = KT[ini:KT.index(fim_marcador, ini)]
    quadros = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)([^)]*?)\)',
                         trecho):
        resto = m.group(3)
        dx = re.search(r'dx = (-?[\d.]+)f', resto)
        rot = re.search(r'rot = (-?[\d.]+)f', resto)
        quadros.append((m.group(1), int(m.group(2)),
                        float(dx.group(1)) if dx else 0.0,
                        float(rot.group(1)) if rot else 0.0))
    return quadros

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

def sprite(pers, pose, altura_base, espelhar=False, rot=0.0,
           alfa=1.0):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    altura = max(8, int(altura_base * FATOR.get(pose, 1.0)))
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alfa < 1.0:
        a = im.getchannel('A').point(lambda v: int(v * alfa))
        im.putalpha(a)
    return im

def faixa(im, d, pers, quadros, y_chao, altura, rotulo,
          espelhar=False):
    d.line([(30, y_chao), (1250, y_chao)], fill=ROXO, width=2)
    d.text((40, y_chao + 8), rotulo, font=fonte(19),
           fill=VERDE)
    n = len(quadros)
    passo = 1120 / max(1, n)
    for i, (pose, ticks, dx, rot) in enumerate(quadros):
        cx = 60 + passo * i + passo / 2
        sp = sprite(pers, pose, altura, espelhar,
                    rot if not espelhar else -rot)
        im.alpha_composite(
            sp, (int(cx - sp.width / 2 + dx * 1.2),
                 int(y_chao - sp.height)))
        d.text((cx, y_chao + 34), str(i + 1), font=fonte(15),
               fill=BRANCO, anchor='ma')

APANHAR = clip('CLIP_APANHAR', '// Tonto')
BLOQUEAR = clip('CLIP_BLOQUEAR', '// Agachar')
CAIR = clip('CLIP_CAIR', '// Levantar')
LEVANTAR = clip('CLIP_LEVANTAR', '// Taunt')
assert (len(APANHAR), len(BLOQUEAR), len(CAIR),
        len(LEVANTAR)) == (17, 13, 26, 20)

# 308: apanhar 17 + bloquear 13 (Darkness)
im, d = base('APANHAR E BLOQUEAR QUADRO A QUADRO — 0.64.0',
             'Apanhar 11→17 e bloquear 10→13 subquadros, '
             'mesmos ticks (17/13), recoil snap e assentamento')
faixa(im, d, 'guigo', APANHAR, 348, 215,
      'APANHAR · 17 subquadros / 17 ticks · hitstun igual')
faixa(im, d, 'guigo', BLOQUEAR, 612, 215,
      'BLOQUEAR · 13 subquadros / 13 ticks · blockstun igual')
im.convert('RGB').save(REND / '308-apanhar-bloquear-17-13.png')

# 309: cair 26 + levantar 20 (Alex espelhado)
im, d = base('CAIR E LEVANTAR QUADRO A QUADRO — 0.64.0',
             'Cair 13→26 nos mesmos 36 ticks (queda fina + '
             'assentado), levantar 12→20 nos mesmos 20 ticks')
faixa(im, d, 'alex', CAIR, 348, 215,
      'CAIR · 26 subquadros / 36 ticks · knockdown igual',
      espelhar=True)
faixa(im, d, 'alex', LEVANTAR, 612, 215,
      'LEVANTAR · 20 subquadros / 20 ticks · 0,42s igual',
      espelhar=True)
im.convert('RGB').save(REND / '309-cair-levantar-26-20.png')

# 310: luta espelho — garra do Darkness, Alex bloqueando
# com inbetween atras (alpha 0,22) e Mushi levantando
im, d = base('REAÇÃO NA LUTA (espelho) — Mobile 0.64.0',
             'Bloqueio com inbetween atrás (alpha 0,22, rosto '
             'limpo) · levantar assentando pra guarda')
d.rectangle([0, 600, 1280, 720], fill=(38, 30, 54, 255))
d.line([(0, 600), (1280, 600)], fill=ROXO, width=3)
for x0, nome, frac in ((40, 'DARKNESS', 0.85),
                       (720, 'ALEX', 0.62)):
    d.rectangle([x0, 128, x0 + 520, 150], fill=(40, 40, 60))
    d.rectangle([x0, 128, x0 + 520 * frac, 150], fill=VERDE)
    d.text((x0, 102), nome, font=fonte(24), fill=BRANCO)
sp = sprite('guigo', 'soco', 400)
im.alpha_composite(sp, (300 - sp.width // 2, 600 - sp.height))
# pose vizinha atras, alpha baixo e deslocada (nunca no rosto)
sp_ghost = sprite('alex', 'bloquear2', 400, espelhar=True,
                  rot=3, alfa=0.22)
im.alpha_composite(sp_ghost,
                   (880 - sp_ghost.width // 2 - 64,
                    600 - sp_ghost.height))
sp = sprite('alex', 'bloquear', 400, espelhar=True, rot=2)
im.alpha_composite(sp, (880 - sp.width // 2 - 8,
                        600 - sp.height))
sp = sprite('mushi', 'levantar', 400)
im.alpha_composite(sp, (1150 - sp.width // 2,
                        600 - sp.height))
d.text((640, 205), 'BLOQUEOU!', font=fonte(46), fill=AMARELO,
       anchor='ma')
d.text((880, 618), 'inbetween atrás · alpha 0,22',
       font=fonte(18), fill=BRANCO, anchor='ma')
d.text((1150, 618), 'levantando', font=fonte(18),
       fill=BRANCO, anchor='ma')
im.convert('RGB').save(REND / '310-reacao-luta-bloqueio-levantar.png')
print('renders 308-310 guardados')
