#!/usr/bin/env python3
"""Renders-espelho 314-316 (Mobile 0.66.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados + clips reais de
idle/andar/tonto lidos do MainActivity.kt; nao e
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
FATOR = {'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'andar': 0.98, 'andar2': 0.98, 'andar3': 0.98,
         'hit': 0.96, 'hit2': 0.96}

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
        dy = re.search(r'dy = (-?[\d.]+)f', resto)
        rot = re.search(r'rot = (-?[\d.]+)f', resto)
        quadros.append((m.group(1), int(m.group(2)),
                        float(dx.group(1)) if dx else 0.0,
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
    for i, (pose, ticks, dx, dy, rot) in enumerate(quadros):
        cx = 60 + passo * i + passo / 2
        sp = sprite(pers, pose, altura, espelhar,
                    rot if not espelhar else -rot)
        sinal = -1 if espelhar else 1
        im.alpha_composite(
            sp, (int(cx - sp.width / 2 + sinal * dx * 2),
                 int(y_chao - sp.height - dy * 2)))
        d.text((cx, y_chao + 34), str(i + 1), font=fonte(13),
               fill=BRANCO, anchor='ma')

IDLE = clip('CLIP_IDLE', '// Andar (0.66.0)')
ANDAR = clip('CLIP_ANDAR', '// Correr:')
TONTO = clip('CLIP_TONTO', '// Bloquear (0.64.0)')
assert (len(IDLE), len(ANDAR), len(TONTO)) == (40, 30, 36)
assert (sum(q[1] for q in IDLE), sum(q[1] for q in ANDAR),
        sum(q[1] for q in TONTO)) == (40, 30, 36)

# 314: idle 40 (Darkness) + andar 30 (Alex espelhado)
im, d = base('IDLE E ANDAR QUADRO A QUADRO — 0.66.0',
             'Idle 18→40 e andar 20→30 subquadros, mesmos '
             'ticks (40/30), pé plantado sem deslizar')
faixa(im, d, 'guigo', IDLE, 348, 215,
      'IDLE DO DARKNESS · 40 subquadros / 40 ticks · respiração igual')
faixa(im, d, 'alex', ANDAR, 612, 215,
      'ANDAR DO ALEX (espelhado) · 30 subquadros / 30 ticks · 2 passos',
      espelhar=True)
im.convert('RGB').save(REND / '314-idle-andar-40-30.png')

# 315: tonto 36 (Piu) + idle 40 (Mushi)
im, d = base('TONTO QUADRO A QUADRO — 0.66.0',
             'Tonto 8→36 subquadros nos mesmos 36 ticks · '
             'tontura e quebra de guarda no mesmo balanço')
faixa(im, d, 'piu', TONTO, 348, 215,
      'TONTO DO PIU · 36 subquadros / 36 ticks · balanço sem overshoot')
faixa(im, d, 'mushi', IDLE, 612, 215,
      'IDLE DO MUSHI · 40 subquadros / 40 ticks · inbetween alpha 0,22')
im.convert('RGB').save(REND / '315-tonto-idle-36-40.png')

# 316: luta espelho — Darkness idle, Alex tonto com
# inbetween atras (alpha 0,22) e Nuscas andando
im, d = base('IDLE, ANDAR E TONTO NA LUTA (espelho) — 0.66.0',
             'Inbetween atrás com alpha 0,22 e rosto limpo · '
             'snap de impacto continua com alpha zero')
d.rectangle([0, 600, 1280, 720], fill=(38, 30, 54, 255))
d.line([(0, 600), (1280, 600)], fill=ROXO, width=3)
for x0, nome, frac in ((40, 'DARKNESS', 0.9),
                       (720, 'ALEX', 0.35)):
    d.rectangle([x0, 128, x0 + 520, 150], fill=(40, 40, 60))
    d.rectangle([x0, 128, x0 + 520 * frac, 150], fill=VERDE)
    d.text((x0, 102), nome, font=fonte(24), fill=BRANCO)
sp = sprite('guigo', 'idle3', 400)
im.alpha_composite(sp, (280 - sp.width // 2, 600 - sp.height))
# pose vizinha atras, alpha baixo e deslocada (nunca no rosto)
sp_ghost = sprite('alex', 'hit', 400, espelhar=True,
                  rot=2, alfa=0.22)
im.alpha_composite(sp_ghost,
                   (760 - sp_ghost.width // 2 + 64,
                    600 - sp_ghost.height))
sp = sprite('alex', 'hit2', 400, espelhar=True, rot=3.5)
im.alpha_composite(sp, (760 - sp.width // 2 + 8,
                        600 - sp.height))
sp = sprite('nuscas', 'andar2', 400)
im.alpha_composite(sp, (1100 - sp.width // 2,
                        600 - sp.height))
for cx in (730, 765, 800):
    d.ellipse([cx - 11, 168, cx + 11, 190],
              outline=AMARELO, width=3)
d.text((615, 205), 'TONTO!', font=fonte(42), fill=AMARELO,
       anchor='ma')
d.text((280, 618), 'idle · respiração', font=fonte(18),
       fill=BRANCO, anchor='ma')
d.text((760, 618), 'tonto · inbetween atrás alpha 0,22',
       font=fonte(18), fill=BRANCO, anchor='ma')
d.text((1100, 618), 'andar · pé plantado', font=fonte(18),
       fill=BRANCO, anchor='ma')
im.convert('RGB').save(REND / '316-idle-andar-tonto-luta.png')
print('renders 314-316 guardados')
