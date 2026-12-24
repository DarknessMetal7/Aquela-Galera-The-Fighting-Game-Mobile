#!/usr/bin/env python3
"""Renders-espelho 317-319 (Mobile 0.67.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados + tempos reais do
codigo (entrada 0,9s, morph 0,30s alpha 0,45,
fantasma 0,26s alpha 0,28); nao e captura do aparelho.
Rosto limpo: fantasma/morph atras, corpo atual opaco.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (74, 222, 128)
VERMELHO = (239, 68, 68)
FUNDO = (22, 16, 36, 255)
FATOR = {'taunt': 0.98, 'taunt2': 0.98, 'levantar': 0.64,
         'especial': 0.97, 'especial2': 0.97, 'idle2': 1.0,
         'idle': 1.0, 'agachar2': 0.80}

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

def sprite(pers, pose, altura_base, espelhar=False, alfa=1.0,
           silhueta=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    altura = max(8, int(altura_base * FATOR.get(pose, 1.0)))
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    if silhueta:
        preto = Image.new('RGBA', im.size, (5, 3, 14, 255))
        preto.putalpha(im.getchannel('A'))
        im = preto
    if alfa < 1.0:
        a = im.getchannel('A').point(lambda v: int(v * alfa))
        im.putalpha(a)
    return im

def por(im, sp, cx, chao):
    im.alpha_composite(sp, (int(cx - sp.width / 2),
                            int(chao - sp.height)))

def chao(d, y):
    d.rectangle([0, y, 1280, 720], fill=(38, 30, 54, 255))
    d.line([(0, y), (1280, y)], fill=ROXO, width=3)

# 317: entrada de round — linha do tempo dos 0,9s
im, d = base('ENTRADA DE ROUND ASSINATURA — 0.67.0',
             'Mesmos 0,9s de anúncio: levanta 0,42s e cada um '
             'faz a pose do próprio taunt (22 subquadros)')
chao(d, 600)
# esquerda: Darkness levantando -> taunt -> guarda
for cx, pose, rot in ((170, 'levantar', 'levanta'),
                      (400, 'taunt', 'assinatura'),
                      (610, 'idle2', 'guarda')):
    por(im, sprite('guigo', pose, 380), cx, 600)
    d.text((cx, 618), rot, font=fonte(18), fill=BRANCO,
           anchor='ma')
d.text((390, 150), 'DARKNESS (esquerda primeiro)',
       font=fonte(22), fill=VERDE, anchor='ma')
# direita: Alex espelhado, taunt depois (resposta)
por(im, sprite('alex', 'taunt', 380, espelhar=True), 980, 600)
d.text((980, 150), 'ALEX (direita responde)',
       font=fonte(22), fill=VERDE, anchor='ma')
d.text((980, 618), 'assinatura até o LUTEM!', font=fonte(18),
       fill=BRANCO, anchor='ma')
d.text((640, 205), 'ROUND 1', font=fonte(44), fill=AMARELO,
       anchor='ma')
im.convert('RGB').save(REND / '317-entrada-round-assinatura.png')

# 318: morph do Assombrado — silhueta antiga atras
im, d = base('ASSOMBRADO TROCA DE ESTILO (morph) — 0.67.0',
             'Silhueta antiga atrás apagando em 0,30s '
             '(alpha 0,45 → 0), nova opaca na frente')
chao(d, 600)
for cx, alfa, rot in ((230, 0.45, 'troca: antigo atrás'),
                      (640, 0.11, 'meio: alpha 0,11'),
                      (1050, 0.0, 'novo estilo assentado')):
    if alfa > 0:
        por(im, sprite('alex', 'idle2', 400, silhueta=True,
                       alfa=alfa), cx, 600)
    por(im, sprite('mushi', 'idle2', 400, silhueta=True),
        cx, 600)
    # olhos vermelhos do Assombrado (aprox. no espelho)
    d.ellipse([cx + 18, 600 - 372, cx + 30, 600 - 360],
              fill=VERMELHO)
    d.text((cx, 618), rot, font=fonte(18), fill=BRANCO,
           anchor='ma')
d.text((640, 150), 'COPIANDO: MUSHI', font=fonte(26),
       fill=VERMELHO, anchor='ma')
im.convert('RGB').save(REND / '318-assombrado-morph-estilo.png')

# 319: fantasma do teleporte/sumico
im, d = base('TELEPORTE COM FANTASMA — 0.67.0',
             'Pose anterior fica no lugar antigo apagando em '
             '0,26s (alpha 0,28), corpo atual opaco')
chao(d, 600)
# Darkness: fantasma especial2 atras, garra na frente
por(im, sprite('guigo', 'especial2', 400, alfa=0.28), 230, 600)
d.text((230, 618), 'fantasma: lugar antigo', font=fonte(18),
       fill=BRANCO, anchor='ma')
por(im, sprite('guigo', 'especial', 400), 560, 600)
d.text((560, 618), 'Darkness surge com a garra',
       font=fonte(18), fill=BRANCO, anchor='ma')
# Alex: sumico pelas costas, fantasma espelhado
por(im, sprite('alex', 'especial2', 400, espelhar=True,
               alfa=0.28), 880, 600)
por(im, sprite('alex', 'agachar2', 400, espelhar=True),
    1130, 600)
d.text((1005, 618), 'Alex some e surge baixo',
       font=fonte(18), fill=BRANCO, anchor='ma')
d.text((640, 150), 'sem corte seco, sem bola roxa',
       font=fonte(24), fill=VERDE, anchor='ma')
im.convert('RGB').save(REND / '319-teleporte-fantasma.png')
print('renders 317-319 guardados')
