#!/usr/bin/env python3
"""Renders-espelho 356-358 (Mobile 0.80.0 Praca da Turma).
Espelho em PIL do desenharPracaLuta/Viva + sprites reais
do jogo. NAO sao capturas do aparelho. Guardados, nao
mostrar ainda (regra 3 imagens/3h)."""
import math
import pathlib
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
OUT = RAIZ / 'renders'
VW, VH, CHAO = 960, 540, 468


def fonte(tam):
    for caminho in ('/usr/share/fonts/truetype/dejavu/'
                    'DejaVuSans-Bold.ttf',):
        try:
            return ImageFont.truetype(caminho, tam)
        except Exception:
            pass
    return ImageFont.load_default()


def texto(d, s, x, y, tam, cor):
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))


def praca(dx=0, t=2.0):
    im = Image.new('RGB', (VW, VH))
    d = ImageDraw.Draw(im, 'RGBA')
    for i in range(18):
        f = i / 18
        d.rectangle([0, i * 30, VW, i * 30 + 31],
                    fill=(18 + int(96 * f * f),
                          14 + int(44 * f * f),
                          52 - int(18 * f)))
    for i in range(70):
        sx = (i * 173.3 + dx * 0.3) % 980 - 10
        sy = (i * 97.7) % 250
        tw = max(20, min(200, int(90 + 80 *
                                  math.sin(t * 2.4 + i))))
        d.ellipse([sx - 1.5, sy - 1.5, sx + 1.5, sy + 1.5],
                  fill=(235, 238, 255, tw))
    lua = 806 + dx * 0.3
    d.ellipse([lua - 92, 12, lua + 92, 196],
              fill=(168, 85, 247, 34))
    d.ellipse([lua - 42, 62, lua + 42, 146],
              fill=(238, 230, 252))
    d.ellipse([lua - 16, 58, lua + 56, 130],
              fill=(52, 36, 84))
    for i in range(9):  # predios
        bx = -40 + i * 122 + dx * 0.6
        bh = 150 + (i % 4) * 42
        d.rectangle([bx, CHAO - bh, bx + 96, CHAO],
                    fill=(24, 22, 44))
        for j in range(12):
            cor = (255, 214, 130, 150) if (i * 7 + j * 3) % 5 \
                else (120, 130, 170, 60)
            x = bx + 10 + (j % 3) * 28
            y = CHAO - bh + 16 + (j // 3) * 34
            d.rectangle([x, y, x + 14, y + 14], fill=cor)
    tx = 138 + dx  # torre do relogio
    d.rectangle([tx - 34, 196, tx + 34, CHAO], fill=(38, 32, 58))
    d.polygon([(tx - 44, 188), (tx, 128), (tx + 44, 188)],
              fill=(88, 34, 52))
    d.ellipse([tx - 26, 206, tx + 26, 258],
              fill=(245, 238, 214), outline=(60, 48, 30),
              width=3)
    d.line([tx, 232, tx + math.sin(t * 0.5) * 20,
            232 - math.cos(t * 0.5) * 20],
           fill=(60, 48, 30), width=3)
    d.line([tx, 232, tx + math.sin(2.2) * 13,
            232 - math.cos(2.2) * 13],
           fill=(60, 48, 30), width=5)
    cx = 480 + dx  # coreto
    d.rectangle([cx - 150, 238, cx + 150, CHAO],
                fill=(8, 6, 20, 90))
    for i in range(4):  # banda
        bx = cx - 96 + i * 64
        bob = abs(math.sin(t * 3.4 + i * 1.3)) * 5
        d.ellipse([bx - 15, 315 - bob, bx + 15, 345 - bob],
                  fill=(16, 13, 30))
        d.rounded_rectangle([bx - 17, 342 - bob, bx + 17, CHAO],
                            8, fill=(16, 13, 30))
    for i in range(5):
        px = cx - 144 + i * 72
        d.rectangle([px - 6, 224, px + 6, CHAO],
                    fill=(66, 58, 92))
    d.polygon([(cx - 178, 226), (cx, 138), (cx + 178, 226)],
              fill=(74, 30, 66))
    d.line([cx - 178, 226, cx, 138], fill=(250, 204, 21),
           width=3)
    d.line([cx, 138, cx + 178, 226], fill=(250, 204, 21),
           width=3)
    d.rectangle([cx - 150, 188, cx + 150, 222],
                fill=(30, 20, 54), outline=(250, 204, 21),
                width=2)
    texto(d, 'PRAÇA DA TURMA', cx, 206, 25, (250, 204, 21))
    bx2 = 836 + dx * 1.6  # churrasco
    d.rectangle([bx2 - 52, 356, bx2 + 52, CHAO],
                fill=(44, 30, 34))
    d.polygon([(bx2 - 64, 356), (bx2, 312), (bx2 + 64, 356)],
              fill=(122, 36, 44))
    d.rectangle([bx2 - 40, 404, bx2 + 40, 420],
                fill=(255, 120, 40))
    texto(d, 'CHURRASCO', bx2, 342, 15, (255, 226, 160))
    fx = 128 + dx * 1.6  # fonte
    d.ellipse([fx - 56, CHAO - 26, fx + 56, CHAO + 4],
              fill=(40, 44, 66))
    d.ellipse([fx - 46, CHAO - 30, fx + 46, CHAO - 12],
              fill=(140, 200, 240, 170))
    d.rectangle([fx - 6, CHAO - 74, fx + 6, CHAO - 24],
                fill=(52, 56, 82))
    for i in range(-2, 3):
        pts = [(fx + i * 34 * (k / 12) ** 1.5,
                CHAO - 82 - math.sin(k / 12 * math.pi) * 34 +
                (k / 12) * 56) for k in range(13)]
        d.line(pts, fill=(170, 220, 250, 150), width=3)
    for lado in (0, 1):  # arvores/postes
        ax = (238 if lado == 0 else 706) + dx * 1.6
        d.rectangle([ax - 7, 330, ax + 7, CHAO],
                    fill=(20, 30, 24))
        for (ox, oy, r) in ((0, 296, 52), (-38, 322, 36),
                            (38, 322, 36)):
            d.ellipse([ax + ox - r, oy - r, ax + ox + r,
                       oy + r], fill=(20, 30, 24))
        for i in range(10):
            cor = [(250, 204, 21), (248, 113, 113),
                   (168, 85, 247)][(int(t * 2) + i) % 3]
            lx, ly = ax - 44 + (i * 37 % 88), 262 + (i * 29 % 74)
            d.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=cor)
        px = (316 if lado == 0 else 644) + dx * 1.6
        d.rectangle([px - 3, 286, px + 3, CHAO],
                    fill=(36, 38, 52))
        d.ellipse([px - 32, 244, px + 32, 308],
                  fill=(255, 220, 150, 56))
        d.ellipse([px - 10, 266, px + 10, 286],
                  fill=(255, 226, 160))
    d.rectangle([0, CHAO, VW, VH], fill=(34, 33, 50))
    for gx in range(-7, 8):
        d.line([480 + gx * 64 + dx * 2.2, CHAO,
                480 + gx * 160 + dx * 2.2, VH],
               fill=(180, 190, 225, 70), width=2)
    d.ellipse([330 + dx * 2.2, CHAO + 10, 630 + dx * 2.2,
               CHAO + 52], fill=(250, 204, 21, 30))
    for lado in (0, 1):  # grade + plateia
        gx0 = -10 if lado == 0 else VW - 190
        for i in range(7):
            px = gx0 + i * 30 + dx * 2.6
            pulo = abs(math.sin(t * 3.4 + i * 1.4)) * 8
            d.ellipse([px - 14, CHAO - 48 - pulo, px + 14,
                       CHAO - 20 - pulo], fill=(13, 11, 26))
            d.rounded_rectangle([px - 16, CHAO - 22 - pulo,
                                 px + 16, CHAO + 6], 7,
                                fill=(13, 11, 26))
        d.rectangle([gx0 + dx * 2.6, CHAO - 18,
                     gx0 + 200 + dx * 2.6, CHAO - 13],
                    fill=(58, 60, 84))
    # cordoes de luz perseguindo
    for trecho in (0, 1):
        x0 = (316 if trecho == 0 else 480) + dx * 1.6
        x1 = (480 if trecho == 0 else 644) + dx * 1.6
        y0 = 272
        y1 = 196 if trecho == 0 else 272
        ym = 272 if trecho == 0 else 196
        for i in range(15):
            u = i / 14
            x = x0 + (x1 - x0) * u
            y = (1 - u) ** 2 * y0 + 2 * (1 - u) * u * \
                (ym + 56) + u * u * y1
            cor = [(250, 204, 21), (248, 113, 113),
                   (168, 85, 247), (255, 226, 160)][
                (int(t * 3) + i + trecho * 7) % 4]
            d.ellipse([x - 4, y + 1, x + 4, y + 9], fill=cor)
    for i in range(16):  # vagalumes
        vx = (i * 211.3 + math.sin(t * 0.7 + i * 2.1) * 46) % VW
        vy = 300 + (i * 53 % 140) + math.sin(t * 1.3 + i) * 16
        d.ellipse([vx - 3, vy - 3, vx + 3, vy + 3],
                  fill=(255, 232, 150, 200))
    # veu central (lutadores saltam do fundo)
    veu = Image.new('RGBA', (VW, VH), (0, 0, 0, 0))
    vd = ImageDraw.Draw(veu)
    for r in range(470, 0, -20):
        a = int(52 * (1 - r / 470))
        vd.ellipse([480 - r, 300 - r * 0.7, 480 + r,
                    300 + r * 0.7], fill=(5, 3, 14, a))
    im.paste(Image.alpha_composite(
        im.convert('RGBA'), veu).convert('RGB'), (0, 0))
    return im


def lutador(im, quem, pose, cx, altura=300, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = int(altura * sp.width / sp.height * 0.82)
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 70, CHAO - 6, cx + 70, CHAO + 12],
              fill=(0, 0, 0, 140))
    im.paste(sp, (cx - larg // 2, CHAO - altura), sp)


def hud(im, n1, n2):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, 128], fill=(4, 2, 12, 110))
    for (x, nome, frac, cor) in (
            (70, n1, 0.86, (250, 204, 21)),
            (VW - 390, n2, 0.64, (248, 113, 113))):
        d.rounded_rectangle([x, 34, x + 320, 58], 6,
                            fill=(20, 16, 36),
                            outline=(255, 255, 255), width=2)
        d.rounded_rectangle([x + 3, 37, x + 3 + 314 * frac, 55],
                            5, fill=cor)
        texto(d, nome, x + 160, 76, 20, (255, 255, 255))
    texto(d, '60', 480, 52, 40, (250, 204, 21))
    texto(d, 'PRAÇA DA TURMA', VW - 70, 526, 13,
          (255, 255, 255))


# 356 luta na praca
im = praca(dx=12)
lutador(im, 'guigo', 'soco', 330)
lutador(im, 'alex', 'bloquear', 650, flip=True)
hud(im, '▲ DARKNESS 86%', '■ ALEX 64%')
im.save(OUT / '356-luta-praca-da-turma.png')

# 357 opcoes cenario (5 valores)
im = praca(dx=-20, t=3.1)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 150))
d.rounded_rectangle([170, 90, 790, 450], 18,
                    fill=(18, 14, 36, 235),
                    outline=(250, 204, 21), width=3)
texto(d, 'OPÇÕES', 480, 130, 36, (250, 204, 21))
linhas = [('Tempo do round', '60'), ('Dificuldade', 'Normal'),
          ('Som', 'Ligado'), ('Música', 'Ligada'),
          ('Cenário', 'Praça da Turma ◀ ▶'),
          ('Hitbox no treino', 'Desligada')]
for i, (a, b) in enumerate(linhas):
    y = 190 + i * 42
    if i == 4:
        d.rounded_rectangle([200, y - 18, 760, y + 18], 10,
                            fill=(74, 30, 66))
    d.text((230, y), a, font=fonte(22), fill=(255, 255, 255),
           anchor='lm')
    d.text((730, y), b, font=fonte(22),
           fill=(250, 204, 21) if i == 4 else (216, 180, 254),
           anchor='rm')
texto(d, 'Aleatório · Prática · Usina · Terror · Praça',
      480, 468, 18, (216, 180, 254))
im.save(OUT / '357-opcoes-cenario-praca.png')

# 358 sequencia arcade/sobrevivencia
im = Image.new('RGB', (VW, VH), (14, 10, 30))
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'CENÁRIO COM IDENTIDADE (ALEATÓRIO)', 480, 48, 30,
      (250, 204, 21))
mini = praca(dx=0, t=1.2).resize((400, 225))
im.paste(mini, (50, 110))
d.rectangle([50, 110, 450, 335], outline=(250, 204, 21),
            width=3)
texto(d, 'PENÚLTIMA: DARKNESS NA PRAÇA', 250, 362, 20,
      (255, 255, 255))
d.rounded_rectangle([510, 110, 910, 335], 12,
                    fill=(16, 34, 24), outline=(74, 222, 128),
                    width=3)
texto(d, 'USINA DO METAL', 710, 200, 34, (74, 222, 128))
texto(d, '☢ plateia · neon · radiação ☢', 710, 250, 20,
      (250, 204, 21))
texto(d, 'CHEFÃO: ASSOMBRADO NA USINA', 710, 362, 20,
      (255, 255, 255))
texto(d, 'Sobrevivência alterna: Praça → Usina → Praça → Usina…',
      480, 430, 22, (216, 180, 254))
texto(d, 'Opção fixa do jogador sempre manda · palco é só visual',
      480, 472, 20, (200, 190, 230))
im.save(OUT / '358-arcade-praca-usina.png')
print('renders 356-358 gerados (espelho, nao captura)')
