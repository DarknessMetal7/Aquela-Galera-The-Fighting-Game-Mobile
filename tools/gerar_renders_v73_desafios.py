#!/usr/bin/env python3
"""Renders-espelho 335-337 (Mobile 0.73.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): menu com DESAFIOS, painel do desafio na
luta (rekka do Darkness 2/3) e desafio completo do
SUPER com o progresso 35. Nao e captura do aparelho.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (134, 239, 172)
FUNDO = (22, 16, 36, 255); PAINEL = (16, 12, 34, 255)
BORDA = (139, 92, 246)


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


def sprite(pers, pose, altura, espelhar=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    return im


def por(im, spr, cx, chao_y):
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(chao_y - spr.height)))


def painel(d, x0, y0, x1, y1, cor=BORDA):
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=PAINEL,
                        outline=cor, width=3)


# 335: menu com DESAFIOS (7 itens; 8 com REPLAY)
im, d = base('MENU — DESAFIOS ENTROU',
             'entre TREINO e PONTUAÇÕES · 7 itens '
             '(8 com REPLAY, passo encolhe e cabe)')
itens = [('ARCADE', '1v1 · 2v2 · 3v3 + chefão'),
         ('VS', 'CPU ou jogador'),
         ('TREINO', 'aprenda os golpes'),
         ('DESAFIOS', 'combos guiados'),
         ('PONTUAÇÕES', 'recordes'),
         ('OPÇÕES', 'tempo, som e cenário'),
         ('CRÉDITOS', 'quem fez o jogo')]
for i, (nome, desc) in enumerate(itens):
    y = 140 + i * 66
    destaque = nome == 'DESAFIOS'
    painel(d, 60, y, 700, y + 54,
           cor=AMARELO if destaque else BORDA)
    d.text((100, y + 12), nome, font=fonte(28),
           fill=AMARELO if destaque else BRANCO)
    d.text((680, y + 18), desc, font=fonte(18, False),
           fill=(200, 180, 230), anchor='ra')
    if destaque:
        d.ellipse([716, y + 8, 754, y + 46],
                  outline=AMARELO, width=4)
        d.text((735, y + 16), '★', font=fonte(24),
               fill=AMARELO, anchor='ma')
por(im, sprite('rodolpho', 'idle2', 330), 900, 640)
por(im, sprite('alex', 'idle2', 350, espelhar=True),
    1160, 640)
por(im, sprite('guigo', 'idle', 430, espelhar=True),
    1025, 655)
d.text((60, 618), 'versão 0.73.0 · toque numa opção',
       font=fonte(18, False), fill=(200, 180, 230))
im.save(REND / '335-menu-desafios.png')

# 336: painel na luta, rekka do Darkness 2/3
im, d = base('DESAFIO NA LUTA — GARRAS EM SEQUÊNCIA',
             'acerto limpo conta · 1 passo por golpe · '
             'janela do combo 0,85s')
painel(d, 40, 130, 560, 300)
d.text((62, 146), '4/5 Garras em sequência',
       font=fonte(24), fill=AMARELO)
d.text((538, 146), '✓ 3/5 · 11/35', font=fonte(20),
       fill=VERDE, anchor='ra')
chips = [('✓ GARRAS', (20, 60, 32), (74, 222, 128)),
         ('✓ GARRAS', (20, 60, 32), (74, 222, 128)),
         ('GARRAS', (90, 64, 8), AMARELO)]
cx = 62
for rotulo, fundo, borda in chips:
    larg = len(rotulo) * 13 + 30
    d.rounded_rectangle([cx, 192, cx + larg, 230], 9,
                        fill=fundo + (255,),
                        outline=borda, width=3)
    d.text((cx + larg / 2, 199), rotulo, font=fonte(20),
           fill=BRANCO, anchor='ma')
    cx += larg + 34
    if rotulo != chips[-1][0] or cx < 500:
        d.text((cx - 24, 198), '›', font=fonte(24),
               fill=(200, 180, 230))
d.text((62, 244), 'Aperte GARRAS de novo a cada acerto,',
       font=fonte(19, False), fill=(200, 180, 230))
d.text((62, 270), 'até o 3º rasgo lançar.',
       font=fonte(19, False), fill=(200, 180, 230))
for x0, x1, rotulo in [(40, 140, '◀'),
                       (152, 390, 'REPOSICIONAR'),
                       (402, 560, 'PRÓXIMO ▶')]:
    painel(d, x0, 316, x1, 364)
    d.text(((x0 + x1) / 2, 328), rotulo, font=fonte(21),
           fill=BRANCO, anchor='ma')
d.text((40, 392), 'boneco sempre parado · energia cheia',
       font=fonte(19, False), fill=(200, 180, 230))
por(im, sprite('guigo', 'especial', 380), 760, 650)
por(im, sprite('alex', 'hit', 360, espelhar=True),
    1050, 650)
d.text((905, 430), '2 ACERTOS!', font=fonte(34),
       fill=AMARELO, anchor='ma')
im.save(REND / '336-desafio-painel-rekka.png')

# 337: desafio completo (SUPER) + progresso 35
im, d = base('DESAFIO COMPLETO! — GOLPE DE DESESPERO',
             'GARRA → SUPER (GARRAS DO ECLIPSE) · '
             'multi-acerto conta 1 passo')
por(im, sprite('guigo', 'especial', 300), 420, 465)
por(im, sprite('mushi', 'hit', 290, espelhar=True),
    860, 465)
d.text((640, 150), 'DESAFIO COMPLETO!',
       font=fonte(52), fill=(74, 222, 128), anchor='ma')
elenco = [('guigo', 'DARKNESS'), ('rodolpho', 'BATUTA'),
          ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
          ('mushi', 'MUSHI'), ('alex', 'ALEX')]
for i, (pers, nome) in enumerate(elenco):
    cx = 130 + i * 205
    painel(d, cx - 92, 470, cx + 92, 660)
    por(im, sprite(pers, 'vitoria', 120), cx, 600)
    d.text((cx, 606), nome, font=fonte(17),
           fill=BRANCO, anchor='ma')
    d.text((cx, 630), '✓✓✓✓✓ 5/5', font=fonte(16),
           fill=VERDE, anchor='ma')
d.text((640, 440), '5 por lutador · 35 no total · '
       'progresso salvo no aparelho',
       font=fonte(21, False), fill=(200, 190, 230),
       anchor='ma')
im.save(REND / '337-desafio-completo-super.png')
print('renders 335-337 ok')
