#!/usr/bin/env python3
"""Renders-espelho 287-289 da TONTURA 0.57.0 (dizzy KOF).

Espelho (nao e captura do aparelho): sprites reais dos
assets + geometria/numeros da implementacao no
MainActivity.kt (barras GUARDA 60-67 e TONTURA 69-76 em
x114-404/556-846, estrelas amarelas girando por codigo).
287: luta com Piu tonto (estrelas + aviso TONTURA! + HUD).
288: limiares do elenco e golpes limpos pra tontar.
289: mash pra acordar antes, ritmo da CPU, decaimento
e anti-loop +25.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont, ImageEnhance

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PASTAS = {'DARKNESS': 'guigo', 'BATUTA': 'rodolpho',
          'NUSCAS': 'nuscas', 'PIU': 'piu', 'MUSHI': 'mushi',
          'ALEX': 'alex'}
W, H = 960, 540
FUNDO = (16, 10, 28)
AMARELO = (250, 204, 21)
LARANJA = (251, 146, 60)
AZUL = (56, 189, 248)
VERDE = (52, 220, 110)
ROXO_CLARO = (216, 180, 254)
BRANCO = (255, 255, 255)


def fonte(tam, negrito=True):
    nome = 'DejaVuSans-Bold.ttf' if negrito else 'DejaVuSans.ttf'
    for base in ('/usr/share/fonts/truetype/dejavu/', ''):
        try:
            return ImageFont.truetype(base + nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def base(titulo, sub):
    img = Image.new('RGB', (W, H), FUNDO)
    d = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(16 + y // 18, 10, 28 + y // 12))
    d.text((W // 2, 32), titulo, font=fonte(29), fill=BRANCO,
           anchor='mm', stroke_width=2, stroke_fill=(60, 20, 90))
    d.text((W // 2, 62), sub, font=fonte(15, False),
           fill=ROXO_CLARO, anchor='mm')
    d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
           font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
    return img, d


def sprite(nome, altura, pose='idle', espelhar=False,
           silhueta=False):
    caminho = (RAIZ / 'app/src/main/assets/sprites' /
               PASTAS[nome] / 'skin1' / f'{pose}.png')
    im = Image.open(caminho).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    largura = max(1, int(im.width * altura / im.height))
    im = im.resize((largura, altura), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if silhueta:
        preto = Image.new('RGBA', im.size, (12, 6, 24, 255))
        preto.putalpha(im.getchannel('A'))
        im = preto
    return im


def colar(img, nome, cx, base_y, altura, pose='idle',
          espelhar=False, silhueta=False):
    sp = sprite(nome, altura, pose, espelhar, silhueta)
    img.paste(sp, (int(cx - sp.width / 2),
                   int(base_y - altura)), sp)
    return sp


def estrelas(d, cx, cy, escala=1.0, fase=0.7):
    for i in range(3):
        ang = fase + i * 2.094
        ex = cx + math.cos(ang) * 52 * escala
        ey = cy + math.sin(ang) * 15 * escala
        raio = (15 + 4 * math.sin(ang)) * escala
        pontos = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5 + 0.4
            r = raio if k % 2 == 0 else raio * 0.45
            pontos.append((ex + math.cos(a) * r,
                           ey + math.sin(a) * r))
        d.polygon(pontos, fill=AMARELO, outline=(120, 70, 0),
                  width=2)


def barra_hud(d, x0, esquerda, frac_vida, frac_guarda,
              frac_tontura, nome):
    # geometria espelho do jogo: vida 16-56, GUARDA 60-67,
    # TONTURA 69-76, barras finas x114-404 / 556-846
    vx = 28 if esquerda else 532
    d.rectangle([vx, 16, vx + 400, 56], fill=(74, 12, 18),
                outline=(210, 216, 232), width=3)
    larg = 400 * frac_vida
    if esquerda:
        d.rectangle([vx, 16, vx + larg, 56], fill=VERDE)
    else:
        d.rectangle([vx + 400 - larg, 16, vx + 400, 56],
                    fill=AMARELO)
    for (y0, y1, frac, cor, rotulo) in (
            (60, 67, frac_guarda, AZUL, 'GUARDA'),
            (69, 76, frac_tontura, AMARELO, 'TONTURA')):
        d.rectangle([x0, y0, x0 + 290, y1], fill=(10, 12, 26),
                    outline=(200, 210, 230), width=1)
        if esquerda:
            d.rectangle([x0, y0, x0 + 290 * frac, y1], fill=cor)
            d.text((x0 + 5, y1 - 1), rotulo, font=fonte(8),
                   fill=BRANCO, anchor='lb',
                   stroke_width=1, stroke_fill=(0, 0, 0))
        else:
            d.rectangle([x0 + 290 * (1 - frac), y0,
                         x0 + 290, y1], fill=cor)
            d.text((x0 + 285, y1 - 1), rotulo, font=fonte(8),
                   fill=BRANCO, anchor='rb',
                   stroke_width=1, stroke_fill=(0, 0, 0))
    if esquerda:
        d.text((114, 100), nome, font=fonte(28), fill=BRANCO,
               anchor='lb', stroke_width=2, stroke_fill=(0, 0, 0))
    else:
        d.text((846, 100), nome, font=fonte(28), fill=BRANCO,
               anchor='rb', stroke_width=2, stroke_fill=(0, 0, 0))


# 287: luta, Piu tonto com estrelas + aviso + HUD
img = Image.new('RGB', (W, H), FUNDO)
d = ImageDraw.Draw(img, 'RGBA')
for y in range(H):
    d.line([(0, y), (W, y)], fill=(20 + y // 16, 12, 34 + y // 11))
d.rectangle([0, 452, W, H], fill=(28, 18, 44))
d.line([(0, 452), (W, 452)], fill=(139, 92, 246), width=3)
barra_hud(d, 114, True, 0.82, 0.9, 0.35, 'DARKNESS')
barra_hud(d, 556, False, 0.46, 0.7, 1.0, 'PIU')
d.rectangle([436, 8, 524, 82], fill=(8, 6, 20),
            outline=AMARELO, width=3)
d.text((480, 48), '47', font=fonte(42), fill=BRANCO, anchor='mm')
d.text((415, 128), 'TONTURA!', font=fonte(44), fill=AMARELO,
       anchor='mm', stroke_width=3, stroke_fill=(120, 70, 0))
d.ellipse([190, 440, 390, 464], fill=(0, 0, 0, 110))
d.ellipse([570, 440, 770, 464], fill=(0, 0, 0, 110))
colar(img, 'DARKNESS', 290, 452, 300, pose='soco')
colar(img, 'PIU', 670, 452, 300, pose='hit', espelhar=True)
estrelas(d, 670, 128, escala=1.15)
d.text((480, 492),
       'acerto limpo encheu a barrinha amarela: Piu tonto 2,2s, '
       'vulnerável — aperte botões/direções pra acordar antes',
       font=fonte(16, False), fill=ROXO_CLARO, anchor='mm')
d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
       font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
img.save(RAIZ / 'renders/287-tontura-luta-estrelas.png')

# 288: limiares do elenco
img, d = base('TONTURA 0.57.0 — LIMIARES DO ELENCO',
              'acerto limpo enche · defendido/agarrão não · '
              'ganho = round(dano×1,35), de 3 a 20')
elenco = [('PIU', 85, 13), ('ALEX', 95, 14),
          ('DARKNESS', 100, 15), ('NUSCAS', 100, 15),
          ('MUSHI', 105, 15), ('BATUTA', 118, 17)]
for i, (nome, limiar, golpes) in enumerate(elenco):
    cx = 82 + i * 136
    d.ellipse([cx - 50, 386, cx + 50, 404], fill=(0, 0, 0, 110))
    colar(img, nome, cx, 396, 235)
    d.text((cx, 420), nome, font=fonte(16), fill=BRANCO,
           anchor='mm')
    d.rectangle([cx - 52, 434, cx + 52, 446],
                fill=(30, 24, 8), outline=(235, 220, 160))
    d.rectangle([cx - 52, 434, cx - 52 + 104 * limiar / 135, 446],
                fill=AMARELO)
    d.text((cx, 462), f'limiar {limiar}', font=fonte(14),
           fill=AMARELO, anchor='mm')
    d.text((cx, 484), f'{golpes} acertos de dano 5',
           font=fonte(12, False), fill=ROXO_CLARO, anchor='mm')
d.text((395, 516),
       'Assombrado jogável 105 · chefão 135 (20 acertos de dano 5) · '
       'cada tontura soma +25',
       font=fonte(15, False), fill=ROXO_CLARO, anchor='mm')
img.save(RAIZ / 'renders/288-tontura-limiares-elenco.png')

# 289: mash / fluxo
img, d = base('TONTURA 0.57.0 — ACORDAR ANTES (MASH)',
              'cada aperto novo de botão/direção corta 4 frames · '
              'piso de 54 frames (0,9s)')
colar(img, 'PIU', 150, 430, 265, pose='hit', espelhar=True)
estrelas(d, 150, 138, escala=1.0, fase=1.9)
for i, rotulo in enumerate(('SOCO', 'CHUTE', 'ESPECIAL',
                            '◀ ▶ ▲ ▼')):
    x = 38 + i * 68
    d.rounded_rectangle([x, 448, x + 64, 482], 10,
                        fill=(32, 20, 56), outline=(139, 92, 246),
                        width=2)
    d.text((x + 32, 465), rotulo, font=fonte(10), fill=BRANCO,
           anchor='mm')
linhas = [
    ('sem apertar', '132 frames = 2,2s tonto', AMARELO),
    ('mash perfeito', '20 apertos → piso de 54f (0,9s)', VERDE),
    ('CPU fácil / normal / difícil',
     'acorda em 116 / 112 / 104f (ritmo fixo, sem sorteio)', AZUL),
    ('apanhou tonto', 'encerra na hora, medidor zera e não '
     'enche de novo no mesmo combo', LARANJA),
    ('ninguém bateu', 'após 2,5s sem acerto limpo, medidor '
     'cai 1 a cada 3 frames', ROXO_CLARO),
    ('anti-loop', '2ª tontura no round: limiar +25 · '
     '3ª: +50', AMARELO),
    ('contra-ataque', 'ganho ×1,5 (teto 24): rota pesada '
     'tonta o Piu bem antes', VERDE),
]
y = 102
for titulo, texto, cor in linhas:
    d.rounded_rectangle([330, y, 928, y + 52], 10,
                        fill=(24, 16, 42, 235), outline=cor, width=2)
    d.text((348, y + 15), titulo, font=fonte(16), fill=cor,
           anchor='lm')
    d.text((348, y + 37), texto, font=fonte(14, False),
           fill=BRANCO, anchor='lm')
    y += 58
img.save(RAIZ / 'renders/289-tontura-mash-fluxo.png')
print('renders 287-289 gerados')
