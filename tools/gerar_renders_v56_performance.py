#!/usr/bin/env python3
"""Renders-espelho 284-286 performance/memoria 0.56.0.
Espelho (nao e captura): sprites reais + numeros medidos
dos assets/codigo. 284 memoria antes x depois; 285 preload
em segundo plano; 286 tetos e ciclo de vida."""
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
W, H = 960, 540
FUNDO = (16, 10, 28)
ROXO = (168, 85, 247)
VERDE = (74, 222, 128)
VERMELHO = (239, 68, 68)
AMARELO = (250, 204, 21)
CINZA = (180, 170, 200)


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
        d.line([(0, y), (W, y)], fill=(16 + y // 18, 10, 28 + y // 12))
    d.text((W // 2, 34), titulo, font=fonte(29), fill=(255, 255, 255),
           anchor='mm', stroke_width=2, stroke_fill=(60, 20, 90))
    d.text((W // 2, 66), sub, font=fonte(15, False),
           fill=(216, 180, 254), anchor='mm')
    d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
           font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
    return img, d


def sprite(pasta, pose, altura):
    caminho = (RAIZ / 'app/src/main/assets/sprites' / pasta
               / f'skin1/{pose}.png')
    im = Image.open(caminho).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    largura = max(1, int(im.width * altura / im.height))
    return im.resize((largura, altura), Image.LANCZOS)


def colar(img, pasta, pose, cx, base_y, altura, espelhar=False):
    sp = sprite(pasta, pose, altura)
    if espelhar:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    img.paste(sp, (int(cx - sp.width / 2), int(base_y - altura)), sp)


def barra(d, x, y, largura, frac, cor, rotulo, valor):
    d.text((x, y - 4), rotulo, font=fonte(15), fill=(255, 255, 255),
           anchor='lm')
    d.rounded_rectangle([x, y + 12, x + largura, y + 34], 6,
                        fill=(40, 32, 58), outline=ROXO, width=2)
    d.rounded_rectangle([x + 2, y + 14,
                         x + 2 + (largura - 4) * min(1.0, frac), y + 32],
                        5, fill=cor)
    d.text((x + largura + 14, y + 23), valor, font=fonte(16),
           fill=cor, anchor='lm')


# 284 memoria antes x depois
img, d = base('PERFORMANCE 0.56.0 — MEMÓRIA',
              'tetos medidos nos bitmaps reais dos assets')
barra(d, 70, 110, 560, 51.1 / 55, VERMELHO,
      'Sprites antes (96 por contagem, pior caso)', '51,1 MiB')
barra(d, 70, 175, 560, 28 / 55, VERDE,
      'Sprites agora (teto em bytes)', '28 MiB')
barra(d, 70, 240, 560, 9.4 / 55, VERMELHO,
      'Logo antes (escalada pela densidade x2,625)', '~9,4 MiB')
barra(d, 70, 305, 560, 1.4 / 55, VERDE,
      'Logo agora (960x373, sem escalar)', '1,4 MiB')
barra(d, 70, 370, 560, 5.4 / 55, AMARELO,
      'Música em cache antes (4 temas) → agora (2)', '5,4 → 2,7')
d.text((70, 462), 'Pior par em campo (Alex + Mushi, 60 poses) = 25,4 MiB: cabe no teto.',
       font=fonte(16), fill=CINZA, anchor='lm')
colar(img, 'guigo', 'idle', 855, 500, 210)
img.save(RAIZ / 'renders/284-performance-memoria-antes-depois.png')

# 285 preload
img, d = base('PRELOAD EM SEGUNDO PLANO',
              'as 30 poses dos dois lutadores + cenário, fora da thread de desenho')
poses = ['idle', 'andar2', 'soco', 'chute', 'especial', 'pular']
for i, pose in enumerate(poses):
    cx = 95 + i * 110
    colar(img, 'guigo', pose, cx, 300, 165)
    d.text((cx, 322), pose, font=fonte(13, False), fill=CINZA,
           anchor='mm')
for i, pose in enumerate(poses):
    cx = 95 + i * 110
    colar(img, 'alex', pose, cx, 480, 140, espelhar=True)
d.text((800, 250), 'antes:', font=fonte(17), fill=VERMELHO, anchor='lm')
d.text((800, 282), '1ª pose nova\ndecodava no\nmeio da luta', font=fonte(15, False),
       fill=(255, 255, 255), anchor='lm')
d.text((800, 390), 'agora:', font=fonte(17), fill=VERDE, anchor='lm')
d.text((800, 422), 'tudo pronto\nantes do\nLUTEM!', font=fonte(15, False),
       fill=(255, 255, 255), anchor='lm')
img.save(RAIZ / 'renders/285-performance-preload-poses.png')

# 286 tetos e ciclo de vida
img, d = base('TETOS + CICLO DE VIDA',
              'nada cresce sem limite numa luta longa; fechar libera tudo')
linhas = [
    ('Efeitos sonoros em cache', 'máx 96 · 6 MiB', VERDE),
    ('Partículas / efeitos / rastros', '220 / 180 / 24', VERDE),
    ('Anti-spam de sons', 'máx 256 chaves', VERDE),
    ('Pressão de memória (Android)', 'apara caches, não mata o app', AMARELO),
    ('Fechar o jogo', 'loop, música, trilhas, rede e caches liberados', AMARELO),
    ('Frame data / dano / caixas / PvP', 'intactos', ROXO),
]
y = 130
for rotulo, valor, cor in linhas:
    d.rounded_rectangle([60, y, 700, y + 52], 10,
                        fill=(34, 24, 52, 220), outline=cor, width=2)
    d.text((82, y + 26), rotulo, font=fonte(17),
           fill=(255, 255, 255), anchor='lm')
    d.text((678, y + 26), valor, font=fonte(15), fill=cor, anchor='rm')
    y += 64
colar(img, 'mushi', 'idle', 835, 505, 300)
img.save(RAIZ / 'renders/286-performance-tetos-ciclo-vida.png')
print('renders 284-286 ok')
