#!/usr/bin/env python3
"""Renders-espelho 299-301 da animacao fina 0.61.0 (Mobile).

Desenhados a partir dos clips REAIS do MainActivity.kt
(190 subquadros) e dos sprites aprovados, simulando o
movimento secundario em 18 faixas com rosto travado e as
fases 5+5+5 dos golpes. ESPELHO: nao e captura do aparelho.
"""
import math, pathlib, re
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
FATOR = {'andar': .99, 'soco': .92, 'chute': .96, 'especial': .97,
         'taunt': .98, 'agachar': .72, 'pular': .82, 'hit': .94,
         'correr': .94, 'bloquear': .97, 'cair': .34,
         'levantar': .64, 'andar2': .99, 'andar3': .99,
         'correr2': .94, 'correr3': .94, 'pular2': .82,
         'soco2': .92, 'chute2': .96, 'especial2': .97,
         'hit2': .94, 'bloquear2': .97, 'agachar2': .80,
         'cair2': .55, 'taunt2': .98}
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (74, 222, 128)
VERMELHO = (248, 113, 113); FUNDO = (24, 18, 38, 255)

def fonte(s, negrito=True):
    return ImageFont.truetype(FONTE if negrito else FONTE2, s)

def quadros(nome_var):
    ini = KT.index(f'val {nome_var} = ClipAnim')
    ab = KT.index('ClipAnim(', ini) + len('ClipAnim')
    prof, j = 0, ab
    while True:
        if KT[j] == '(':
            prof += 1
        elif KT[j] == ')':
            prof -= 1
            if prof == 0:
                break
        j += 1
    trecho = KT[ini:j + 1]
    out = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, k = 0, i
        while True:
            if trecho[k] == '(':
                prof += 1
            elif trecho[k] == ')':
                prof -= 1
                if prof == 0:
                    break
            k += 1
        corpo = trecho[i:k + 1]
        def campo(nome, padrao):
            mm = re.search(rf'\b{nome} = (-?[\d.]+)f', corpo)
            return float(mm.group(1)) if mm else padrao
        out.append({'pose': m.group(1), 'ticks': int(m.group(2)),
                    'dx': campo('dx', 0.0), 'dy': campo('dy', 0.0),
                    'rot': campo('rot', 0.0),
                    'hit': 'hit = HIT_' in corpo})
    return out

def sprite(pers, pose, altura, silhueta=False):
    im = Image.open(SPR / pers / 'skin1' / f'{pose}.png')
    im = im.convert('RGBA')
    h = int(altura * FATOR.get(pose, 1.0))
    w = max(1, int(h * im.width / im.height))
    im = im.resize((w, h), Image.LANCZOS)
    if silhueta:
        preto = Image.new('RGBA', im.size, (5, 3, 14, 255))
        preto.putalpha(im.getchannel('A'))
        im = preto
    return im

def cola(base, pers, pose, cx, chao, altura, alfa=1.0,
         espelhar=False, dx=0.0, dy=0.0, silhueta=False):
    im = sprite(pers, pose, altura, silhueta)
    if espelhar:
        im = ImageOps.mirror(im)
    if alfa < 1.0:
        im.putalpha(im.getchannel('A').point(
            lambda v: int(v * alfa)))
    base.alpha_composite(im, (int(cx - im.width / 2 + dx),
                              int(chao - im.height + dy)))
    return im

def cola_faixas(base, pers, pose, cx, chao, altura, fase,
                amp):
    """Movimento secundario 0.61.0: 18 faixas, 5 de cima
    (rosto) travadas, meio atrasado, pes ancorados."""
    im = sprite(pers, pose, altura)
    faixas = 18
    alt = im.height / faixas
    for f in range(faixas):
        peso = 0 if f < 5 else math.sin(
            math.pi * (f - 4) / (faixas - 5))
        dx = math.sin(fase - f * 0.26) * amp * peso * peso
        y0 = int(f * alt); y1 = int((f + 1) * alt) + 1
        faixa = im.crop((0, y0, im.width, min(im.height, y1)))
        base.alpha_composite(
            faixa, (int(cx - im.width / 2 + dx),
                    int(chao - im.height + y0)))

def titulo(d, texto, sub):
    d.text((36, 26), texto, font=fonte(40), fill=BRANCO)
    d.text((36, 78), sub, font=fonte(24, False), fill=ROXO)
    d.text((36, 112), 'RENDER-ESPELHO — não é captura do '
           'aparelho', font=fonte(20, False), fill=AMARELO)

def chao_linha(d, y, largura):
    d.line([(0, y), (largura, y)], fill=(90, 70, 140), width=3)

# ---------- 299: Darkness idle 18 + andar 20 + faixas ------
img = Image.new('RGBA', (1600, 1000), FUNDO)
d = ImageDraw.Draw(img)
titulo(d, 'Darkness — idle 18 e andar 20 subquadros (0.61.0)',
       '190 subquadros no total · mesmas 30 poses aprovadas · '
       'rosto limpo, sem borrão')
idle = quadros('CLIP_IDLE'); andar = quadros('CLIP_ANDAR')
d.text((36, 150), 'IDLE (respiração, dx=0)', font=fonte(26),
       fill=VERDE)
for i, q in enumerate(idle):
    cx = 70 + i * 84
    cola(img, 'guigo', q['pose'], cx, 470, 300, dy=q['dy'] * 2)
    d.text((cx - 12, 482), str(i + 1), font=fonte(18, False),
           fill=BRANCO)
chao_linha(d, 470, 1600)
d.text((36, 530), 'ANDAR (2 passos × 10, pé plantado dx=0)',
       font=fonte(26), fill=VERDE)
for i, q in enumerate(andar):
    cx = 55 + i * 76
    cola(img, 'guigo', q['pose'], cx, 880, 300, dy=q['dy'] * 2)
    d.text((cx - 12, 892), str(i + 1), font=fonte(18, False),
           fill=BRANCO)
chao_linha(d, 880, 1600)
d.text((36, 935), 'Movimento secundário em 18 faixas: topo/'
       'rosto travado, casaco e cabelão atrasam, pés ancorados',
       font=fonte(24, False), fill=BRANCO)
img.save(REND / '299-darkness-idle-andar-190-subquadros.png')

# ---------- 300: elenco + secundario por personagem --------
img = Image.new('RGBA', (1600, 1000), FUNDO)
d = ImageDraw.Draw(img)
titulo(d, 'Elenco todo — secundário por personagem (0.61.0)',
       'Amplitude/ritmo próprios · rosto travado nas 5 faixas '
       'de cima · Assombrado herda o estilo copiado')
elenco = [
    ('guigo', 'DARKNESS', 'casaco/cabelão ×1,25', False),
    ('rodolpho', 'BATUTA', 'pesado ×0,70', False),
    ('nuscas', 'NUSCAS', 'giro ×1,10', False),
    ('piu', 'PIU', 'saltitante ×1,30', False),
    ('mushi', 'MUSHI', 'contido ×0,90', False),
    ('alex', 'ALEX', 'bandana ×1,15', False),
    ('guigo', 'ASSOMBRADO', 'sombra ×1,15', True),
]
for i, (pers, nome, nota, sil) in enumerate(elenco):
    cx = 118 + i * 222
    if sil:
        cola(img, pers, 'idle', cx, 640, 430, silhueta=True)
        d.ellipse([cx - 14, 262, cx - 3, 274], fill=(255, 60, 60))
        d.ellipse([cx + 5, 262, cx + 16, 274], fill=(255, 60, 60))
    else:
        cola_faixas(img, pers, 'idle', cx, 640, 430, 2.1, 7)
    for texto, y, fnt, cor in ((nome, 665, fonte(25), BRANCO),
                               (nota, 705, fonte(18, False), ROXO)):
        larg = d.textlength(texto, font=fnt)
        d.text((cx - larg / 2, y), texto, font=fnt, fill=cor)
chao_linha(d, 640, 1600)
d.text((36, 790), 'Todos na proporção magrinha do Darkness, '
       'uma skin por personagem, sem raposa e sem bola roxa. '
       'Darkness só garra.', font=fonte(26, False), fill=BRANCO)
d.text((36, 845), 'Honesto: recombinação fina das poses '
       'aprovadas — não é desenho novo quadro a quadro.',
       font=fonte(26, False), fill=AMARELO)
img.save(REND / '300-elenco-secundario-por-personagem.png')

# ---------- 301: golpe 5+5+5 + transicao mesma pose --------
img = Image.new('RGBA', (1600, 1000), FUNDO)
d = ImageDraw.Draw(img)
titulo(d, 'Garra 5+5+5 e transição fina (0.61.0)',
       'Antecipação ease-in · SNAP no impacto · recuperação '
       'ease-out · hitbox só nos 5 ativos')
soco = quadros('CLIP_SOCO')
cores = [AMARELO] * 5 + [VERMELHO] * 5 + [VERDE] * 5
rotulos = ['ANTECIPAÇÃO'] * 5 + ['ATIVO (hitbox)'] * 5 + \
          ['RECUPERAÇÃO'] * 5
for i, q in enumerate(soco):
    cx = 70 + i * 100
    cola(img, 'guigo', q['pose'], cx, 560, 330, dx=q['dx'] * 1.6,
         dy=q['dy'] * 2)
    d.rectangle([cx - 42, 585, cx + 42, 615], fill=cores[i])
    d.text((cx - 10, 622), str(i + 1), font=fonte(20), fill=BRANCO)
    if i in (0, 5, 10):
        d.text((cx - 60, 170), rotulos[i], font=fonte(24),
               fill=cores[i])
chao_linha(d, 560, 1600)
d.text((36, 700), 'Cancel golpe→golpe na mesma pose: '
       'assenta sem teleportar', font=fonte(28), fill=BRANCO)
for k, (dx, alfa) in enumerate(((-46, 0.30), (-22, 0.55),
                                (0, 1.0))):
    cola(img, 'guigo', 'soco2', 300 + k * 260, 950, 240,
         alfa=alfa, dx=dx)
    d.text((240 + k * 260, 958), f'assentando {k + 1}/3',
           font=fonte(20, False), fill=ROXO)
cola(img, 'alex', 'idle', 1350, 950, 260, espelhar=True)
d.text((1210, 958), 'impacto continua SNAP', font=fonte(20,
       False), fill=VERMELHO)
chao_linha(d, 950, 1600)
img.save(REND / '301-garra-5-5-5-transicao-mesma-pose.png')
print('renders 299-301 gerados')
