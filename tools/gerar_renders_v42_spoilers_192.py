#!/usr/bin/env python3
"""Spoilers novos 192-195: cenas nunca mostradas, sprites reais,
todos na proporcao do Darkness (mesma altura/largura de luta),
Darkness sempre com maos em garra. Render-espelho, nao captura."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

BASE = os.path.join(os.path.dirname(__file__), '..')
SPR = os.path.join(BASE, 'app/src/main/assets/sprites')
CEN = os.path.join(BASE, 'app/src/main/assets/cenarios')
OUT = os.path.join(BASE, 'renders')
W, H = 960, 540
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FN = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
# mesma tabela de proporcao do Darkness usada na 0.30.7
LARG = {'guigo': 1.0, 'rodolpho': 0.7336, 'nuscas': 0.8204,
        'piu': 0.8204, 'mushi': 0.7102, 'alex': 0.6931}
NOMES = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA',
         'nuscas': 'NUSCAS', 'piu': 'PIU', 'mushi': 'MUSHI',
         'alex': 'ALEX'}
ROSTO = {'guigo': (0.32, 0.76), 'rodolpho': (0.50, 0.88),
         'nuscas': (0.42, 0.82), 'piu': (0.42, 0.90),
         'mushi': (0.44, 0.86), 'alex': (0.54, 0.96)}


def sprite(nome, pose='idle'):
    return Image.open(os.path.join(
        SPR, nome, f'skin1/{pose}.png')).convert('RGBA')


def fundo(cenario='bar.png', escuro=0.66):
    bg = Image.open(os.path.join(CEN, cenario)).convert('RGBA')
    bg = bg.resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(escuro)
    bg.alpha_composite(Image.new('RGBA', (W, H), (8, 4, 18, 70)))
    return bg


def lutador(bg, nome, pose, cx, chao, altura=355, espelhar=False,
            sombra=False):
    im = sprite(nome, pose)
    w = round(im.width * altura / im.height * LARG[nome])
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if sombra:
        alfa = im.getchannel('A')
        sil = Image.new('RGBA', im.size, (5, 3, 14, 255))
        sil.putalpha(alfa)
        d = ImageDraw.Draw(sil)
        ex = round(w * (0.38 if espelhar else 0.62))
        ey = round(altura * 0.10)
        d.ellipse([ex - 7, ey - 3, ex + 7, ey + 3],
                  fill=(255, 60, 60, 255))
        im = sil
    d = ImageDraw.Draw(bg, 'RGBA')
    d.ellipse([cx - w * 0.34, chao - 9, cx + w * 0.34, chao + 7],
              fill=(0, 0, 0, 150))
    bg.alpha_composite(im, (cx - w // 2, chao - altura))
    return w


def retrato(nome, espelhar=False, sombra=False):
    im = sprite(nome)
    x0, x1 = ROSTO[nome]
    cx0 = int(im.width * x0)
    lado = min(int(im.width * x1) - cx0, im.height)
    corte = im.crop((cx0, 0, cx0 + lado, lado))
    if espelhar:
        corte = corte.transpose(Image.FLIP_LEFT_RIGHT)
    corte = corte.resize((74, 74), Image.LANCZOS)
    caixa = Image.new('RGBA', (80, 80), (26, 12, 48, 255))
    if sombra:
        alfa = corte.getchannel('A')
        sil = Image.new('RGBA', corte.size, (5, 3, 14, 255))
        sil.putalpha(alfa)
        caixa.alpha_composite(sil, (3, 3))
        ImageDraw.Draw(caixa).ellipse(
            [44, 24, 54, 30], fill=(255, 60, 60, 255))
    else:
        caixa.alpha_composite(corte, (3, 3))
    return caixa


def hud(bg, esq, dir_, frac_esq=0.84, frac_dir=0.62,
        sombra_dir=False, tempo='60'):
    d = ImageDraw.Draw(bg, 'RGBA')
    for esquerda, frac in [(True, frac_esq), (False, frac_dir)]:
        x0 = 28 if esquerda else 532
        pts = [(x0, 16), (x0 + 400, 16), (x0 + 376, 56), (x0, 56)] \
            if esquerda else \
            [(x0 + 24, 16), (x0 + 400, 16), (x0 + 400, 56), (x0, 56)]
        d.polygon(pts, fill=(74, 12, 18, 255),
                  outline=(210, 216, 232), width=3)
        vw = int(400 * frac)
        vida = [(x0, 16), (x0 + vw, 16), (x0 + vw - 24, 56), (x0, 56)] \
            if esquerda else \
            [(x0 + 400 - vw + 24, 16), (x0 + 400, 16),
             (x0 + 400, 56), (x0 + 400 - vw, 56)]
        d.polygon(vida, fill=(52, 220, 110, 255))
    d.rounded_rectangle([436, 8, 524, 82], 10, fill=(8, 6, 20, 235),
                        outline=(250, 204, 21), width=3)
    d.text((480, 68), tempo, font=ImageFont.truetype(FB, 44),
           fill='white', anchor='ms')
    bg.alpha_composite(retrato(esq), (24, 62))
    bg.alpha_composite(retrato(dir_, espelhar=True,
                               sombra=sombra_dir), (856, 62))
    d.rectangle([26, 64, 102, 140], outline=(250, 204, 21), width=4)
    d.rectangle([858, 64, 934, 140], outline=(248, 113, 113), width=4)
    nome_dir = 'ASSOMBRADO' if sombra_dir else NOMES[dir_]
    d.text((114, 100), NOMES[esq], font=ImageFont.truetype(FB, 30),
           fill='white', anchor='ls', stroke_width=2,
           stroke_fill='black')
    d.text((846, 100), nome_dir, font=ImageFont.truetype(FB, 30),
           fill='white', anchor='rs', stroke_width=2,
           stroke_fill='black')
    for esquerda, rotulo in [(True, 'ENERGIA  x2'),
                             (False, 'ENERGIA  x1')]:
        x0 = 28 if esquerda else 692
        d.polygon([(x0, 500), (x0 + 240, 500), (x0 + 226, 528),
                   (x0, 528)], fill=(8, 18, 34, 255),
                  outline=(190, 220, 245), width=3)
        d.text((x0 + 12 if esquerda else x0 + 228, 520), rotulo,
               font=ImageFont.truetype(FB, 15), fill=(210, 240, 255),
               anchor='lm' if esquerda else 'rm')


def garras(bg, x, y, direcao=1, cor=(168, 85, 247)):
    """Tres trilhas afiladas de garra a partir da mao, sem bola."""
    d = ImageDraw.Draw(bg, 'RGBA')
    for i, dy in enumerate((-26, 0, 26)):
        pts = []
        for t in range(0, 101, 10):
            px = x + direcao * t * 1.15
            py = y + dy + (t / 100) ** 2 * (34 if dy > 0 else -34 if dy < 0 else 6)
            pts.append((px, py))
        for j in range(len(pts) - 1):
            largura = max(1, round(7 * (1 - j / len(pts))))
            alfa = round(235 * (1 - j / len(pts)) + 20)
            d.line([pts[j], pts[j + 1]], fill=cor + (alfa,),
                   width=largura)
            d.line([pts[j], pts[j + 1]],
                   fill=(245, 220, 255, alfa // 2),
                   width=max(1, largura // 3))


def impacto(bg, x, y):
    d = ImageDraw.Draw(bg, 'RGBA')
    for dx, dy, comp in [(-1, -0.4, 34), (1, -0.2, 30), (0.2, -1, 26),
                         (-0.3, 1, 22), (1, 0.6, 24)]:
        d.line([(x, y), (x + dx * comp, y + dy * comp)],
               fill=(255, 240, 180, 235), width=4)
    d.ellipse([x - 9, y - 9, x + 9, y + 9],
              fill=(255, 255, 230, 255))


def salvar(bg, nome):
    os.makedirs(OUT, exist_ok=True)
    bg.convert('RGB').save(os.path.join(OUT, nome))
    print(nome)


# 192: Darkness rasga com as garras, Batuta segura na guarda
bg = fundo()
lutador(bg, 'rodolpho', 'bloquear2', 650, 492, espelhar=True)
lutador(bg, 'guigo', 'especial', 330, 492)
hud(bg, 'guigo', 'rodolpho', 0.88, 0.71, tempo='47')
salvar(bg, '192-darkness-garras-batuta-guarda.png')

# 193: Piu chute rodado, Nuscas agacha por baixo (treino, sem tempo)
bg = fundo('treino.png', 0.72)
lutador(bg, 'nuscas', 'agachar2', 680, 492, espelhar=True)
lutador(bg, 'piu', 'chute', 330, 430)
hud(bg, 'piu', 'nuscas', 0.92, 0.92, tempo='∞')
salvar(bg, '193-piu-chute-nuscas-agacha-treino.png')

# 194: Mushi projecao de judo, Alex caindo
bg = fundo()
lutador(bg, 'alex', 'cair2', 700, 492, altura=300, espelhar=True)
lutador(bg, 'mushi', 'soco', 340, 492)
hud(bg, 'mushi', 'alex', 0.76, 0.48, tempo='33')
salvar(bg, '194-mushi-judo-alex-caindo.png')

# 195: Assombrado copia as garras do Darkness, Darkness defende
bg = fundo('terror.png', 0.7)
lutador(bg, 'guigo', 'bloquear2', 300, 492)
lutador(bg, 'guigo', 'especial', 650, 492, espelhar=True,
        sombra=True)
hud(bg, 'guigo', 'guigo', 0.58, 0.81, sombra_dir=True, tempo='21')
salvar(bg, '195-assombrado-copia-garras-darkness.png')
