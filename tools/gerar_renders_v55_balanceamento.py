#!/usr/bin/env python3
"""Renders-espelho 281-283 do balanceamento 0.55.0.

Espelho (nao e captura do aparelho): sprites idle reais
dos assets + numeros do simulador
(tools/simular_balanceamento.py, lidos do MainActivity.kt).
281: elenco com vida/velocidade/dano novos.
282: vitorias simuladas antes x depois (400/confronto).
283: vantagem no block por golpe (nenhum positivo).
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / 'tools'))
import simular_balanceamento as S

PASTAS = {'DARKNESS': 'guigo', 'BATUTA': 'rodolpho',
          'NUSCAS': 'nuscas', 'PIU': 'piu', 'MUSHI': 'mushi',
          'ALEX': 'alex'}
ANTES = {'DARKNESS': 28.8, 'BATUTA': 31.6, 'NUSCAS': 64.5,
         'PIU': 45.0, 'MUSHI': 54.4, 'ALEX': 75.6}
W, H = 960, 540
FUNDO = (16, 10, 28)
ROXO = (168, 85, 247)
VERDE = (74, 222, 128)
VERMELHO = (239, 68, 68)
AMARELO = (250, 204, 21)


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
    d.text((W // 2, 34), titulo, font=fonte(30), fill=(255, 255, 255),
           anchor='mm', stroke_width=2, stroke_fill=(60, 20, 90))
    d.text((W // 2, 66), sub, font=fonte(15, False),
           fill=(216, 180, 254), anchor='mm')
    d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
           font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
    return img, d


def sprite(nome, altura):
    caminho = (RAIZ / 'app/src/main/assets/sprites' /
               PASTAS[nome] / 'skin1/idle.png')
    im = Image.open(caminho).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    largura = max(1, int(im.width * altura / im.height))
    return im.resize((largura, altura), Image.LANCZOS)


def colar(img, nome, cx, base_y, altura):
    sp = sprite(nome, altura)
    img.paste(sp, (int(cx - sp.width / 2), int(base_y - altura)), sp)


# 281: elenco com numeros novos
img, d = base('BALANCEAMENTO 0.55.0 — ELENCO',
              'vida · velocidade · soco/chute (simulação leu o código)')
for i, nome in enumerate(S.NOMES):
    cx = 90 + i * 156
    colar(img, nome, cx, 400, 250)
    e = S.ELENCO[nome]
    d.ellipse([cx - 52, 392, cx + 52, 410], fill=(0, 0, 0, 110))
    d.text((cx, 428), nome, font=fonte(17), fill=(255, 255, 255),
           anchor='mm')
    d.text((cx, 454), f"vida {e['vidaMax']:.0f} · vel {e['velocidade']:.0f}",
           font=fonte(14, False), fill=AMARELO, anchor='mm')
    d.text((cx, 476),
           f"soco {e['danoSoco']:.0f} · chute {e['danoChute']:.0f}",
           font=fonte(14, False), fill=(216, 180, 254), anchor='mm')
img.save(RAIZ / 'renders/281-balanceamento-elenco.png')

# 282: antes x depois
taxa, _, tempo = S.round_robin(partidas=400)
img, d = base('VITÓRIAS SIMULADAS — ANTES × DEPOIS',
              '400 partidas por confronto · mesma política pros dois '
              f'lados · round médio {tempo:.1f}s')
for i, nome in enumerate(S.NOMES):
    y = 118 + i * 66
    colar(img, nome, 62, y + 52, 58)
    d.text((108, y + 16), nome, font=fonte(16),
           fill=(255, 255, 255), anchor='lm')
    for j, (valor, cor, rotulo) in enumerate(
            [(ANTES[nome], VERMELHO, 'antes'),
             (taxa[nome] * 100, VERDE, 'depois')]):
        yy = y + 34 + j * 18
        d.rectangle([210, yy - 7, 210 + 560, yy + 7],
                    fill=(255, 255, 255, 28))
        d.rectangle([210, yy - 7, 210 + 560 * valor / 100, yy + 7],
                    fill=cor)
        d.text((786, yy), f'{valor:.1f}% {rotulo}', font=fonte(14),
               fill=cor, anchor='lm')
    x50 = 210 + 280
    d.line([(x50, y + 22), (x50, y + 58)], fill=(255, 255, 255), width=2)
img.save(RAIZ / 'renders/282-balanceamento-antes-depois.png')

# 283: vantagem no block
img, d = base('VANTAGEM NO BLOCK (frames)',
              'negativo = quem defendeu age antes · nenhum golpe '
              'positivo = sem pressão infinita')
golpes = [(1, 'SOCO'), (2, 'CHUTE'), (3, 'ESPECIAL'),
          (5, 'FORTE'), (7, 'FRENTE+ESP')]
x0, largura = 210, 640
zero = x0 + largura * 0.78
for j, (tipo, rotulo) in enumerate(golpes):
    x = x0 + 64 + j * 128
    d.text((x, 104), rotulo, font=fonte(14), fill=AMARELO, anchor='mm')
for i, nome in enumerate(S.NOMES):
    y = 150 + i * 62
    colar(img, nome, 62, y + 44, 52)
    d.text((104, y + 16), nome, font=fonte(15),
           fill=(255, 255, 255), anchor='lm')
    for j, (tipo, _) in enumerate(golpes):
        v = S.vantagem(S.ELENCO[nome], tipo, True)
        x = x0 + 64 + j * 128
        cor = VERDE if v < 0 else VERMELHO
        d.rounded_rectangle([x - 52, y - 2, x + 52, y + 34], 8,
                            fill=(255, 255, 255, 22), outline=cor)
        d.text((x, y + 16), f'{v:+.1f}f', font=fonte(17),
               fill=cor, anchor='mm')
img.save(RAIZ / 'renders/283-balanceamento-vantagem-block.png')
print('renders 281-283 gerados')
print('depois:', {n: round(taxa[n] * 100, 1) for n in S.NOMES})
