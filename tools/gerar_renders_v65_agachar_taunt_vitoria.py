#!/usr/bin/env python3
"""Renders-espelho 311-313 (Mobile 0.65.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados + clips reais de
agachar/taunt/vitoria lidos do MainActivity.kt; nao e
captura do aparelho. Rosto limpo: nenhum fantasma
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
FATOR = {'agachar': 0.72, 'agachar2': 0.80, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0, 'vitoria2': 1.0,
         'idle2': 1.0, 'idle3': 1.0, 'soco': 0.92}

def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)

def clip(nome, fim_marcador):
    ini = KT.index(f'val {nome} = ClipAnim')
    trecho = KT[ini:KT.index(fim_marcador, ini)]
    quadros = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)([^)]*?)\)',
                         trecho):
        resto = m.group(3)
        dy = re.search(r'dy = (-?[\d.]+)f', resto)
        rot = re.search(r'rot = (-?[\d.]+)f', resto)
        quadros.append((m.group(1), int(m.group(2)),
                        float(dy.group(1)) if dy else 0.0,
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
    for i, (pose, ticks, dy, rot) in enumerate(quadros):
        cx = 60 + passo * i + passo / 2
        sp = sprite(pers, pose, altura, espelhar,
                    rot if not espelhar else -rot)
        im.alpha_composite(
            sp, (int(cx - sp.width / 2),
                 int(y_chao - sp.height - dy * 2)))
        d.text((cx, y_chao + 34), str(i + 1), font=fonte(14),
               fill=BRANCO, anchor='ma')

AGACHAR = clip('CLIP_AGACHAR', '// Fundo do agachar')
TAUNT = clip('CLIP_TAUNT', '// Vitoria (0.65.0)')
VITORIA = clip('CLIP_VITORIA', '/** Todos os clips')
assert (len(AGACHAR), len(TAUNT), len(VITORIA)) == (15, 22, 26)
assert (sum(q[1] for q in AGACHAR), sum(q[1] for q in TAUNT),
        sum(q[1] for q in VITORIA)) == (15, 22, 26)

# 311: agachar 15 (Darkness) + taunt 22 (Piu, o quack)
im, d = base('AGACHAR E TAUNT QUADRO A QUADRO — 0.65.0',
             'Agachar 9→15 e taunt 11→22 subquadros, mesmos '
             'ticks (15/22), fundo no subquadro 9 e pico no 11')
faixa(im, d, 'guigo', AGACHAR, 348, 215,
      'AGACHAR · 15 subquadros / 15 ticks · defesa baixa igual')
faixa(im, d, 'piu', TAUNT, 612, 215,
      'TAUNT DO PIU · 22 subquadros / 22 ticks · duração igual')
im.convert('RGB').save(REND / '311-agachar-taunt-15-22.png')

# 312: vitoria 26 (Mushi) + agachar espelhado (Alex)
im, d = base('VITÓRIA QUADRO A QUADRO — 0.65.0',
             'Vitória 11→26 subquadros em loop nos mesmos 26 '
             'ticks, comemoração respirando sem travar')
faixa(im, d, 'mushi', VITORIA, 348, 215,
      'VITÓRIA · 26 subquadros / 26 ticks · ciclo igual')
faixa(im, d, 'alex', AGACHAR, 612, 215,
      'AGACHAR DO ALEX (espelhado) · pré-pulo e pouso iguais',
      espelhar=True)
im.convert('RGB').save(REND / '312-vitoria-agachar-26-15.png')

# 313: luta espelho — Darkness agachado, Piu no taunt com
# inbetween atras (alpha 0,22) e Alex em vitoria
im, d = base('AGACHAR, TAUNT E VITÓRIA NA LUTA (espelho) — 0.65.0',
             'Inbetween atrás com alpha 0,22 e rosto limpo · '
             'snap de impacto continua com alpha zero')
d.rectangle([0, 600, 1280, 720], fill=(38, 30, 54, 255))
d.line([(0, 600), (1280, 600)], fill=ROXO, width=3)
for x0, nome, frac in ((40, 'DARKNESS', 0.85),
                       (720, 'PIU', 0.62)):
    d.rectangle([x0, 128, x0 + 520, 150], fill=(40, 40, 60))
    d.rectangle([x0, 128, x0 + 520 * frac, 150], fill=VERDE)
    d.text((x0, 102), nome, font=fonte(24), fill=BRANCO)
sp = sprite('guigo', 'agachar', 400)
im.alpha_composite(sp, (280 - sp.width // 2, 600 - sp.height))
# pose vizinha atras, alpha baixo e deslocada (nunca no rosto)
sp_ghost = sprite('piu', 'taunt2', 400, espelhar=True,
                  rot=-3, alfa=0.22)
im.alpha_composite(sp_ghost,
                   (760 - sp_ghost.width // 2 + 64,
                    600 - sp_ghost.height))
sp = sprite('piu', 'taunt', 400, espelhar=True, rot=-4)
im.alpha_composite(sp, (760 - sp.width // 2 + 8,
                        600 - sp.height))
sp = sprite('alex', 'vitoria', 400)
im.alpha_composite(sp, (1100 - sp.width // 2,
                        600 - sp.height))
d.text((615, 205), 'QUA!', font=fonte(46), fill=AMARELO,
       anchor='ma')
d.text((280, 618), 'agachado · fundo', font=fonte(18),
       fill=BRANCO, anchor='ma')
d.text((760, 618), 'taunt · inbetween atrás alpha 0,22',
       font=fonte(18), fill=BRANCO, anchor='ma')
d.text((1100, 618), 'vitória', font=fonte(18), fill=BRANCO,
       anchor='ma')
im.convert('RGB').save(
    REND / '313-agachar-taunt-vitoria-luta.png')
print('renders 311-313 guardados')
