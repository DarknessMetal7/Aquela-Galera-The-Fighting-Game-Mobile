#!/usr/bin/env python3
"""Renders-espelho 350-352 (Mobile 0.78.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): modo Sobrevivencia -- menu novo, vida que
carrega com cura decrescente, ciclo de 7 com o
Assombrado forte e fim da sequencia. Nao e captura.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (134, 239, 172)
VERMELHO = (248, 113, 113); ROXO = (196, 141, 253)
CINZA = (200, 190, 230)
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
    d.text((40, 74), sub, font=fonte(21, False), fill=CINZA)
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


def barra(d, x, y, w, frac, cor, rotulo):
    d.rounded_rectangle([x, y, x + w, y + 30], 8,
                        fill=(40, 32, 64, 255),
                        outline=BORDA, width=2)
    if frac > 0:
        d.rounded_rectangle([x + 3, y + 3,
                             x + 3 + (w - 6) * frac, y + 27],
                            6, fill=cor)
    d.text((x + w / 2, y + 15), rotulo, font=fonte(19),
           fill=BRANCO, anchor='mm')


# 350: menu com SOBREVIVENCIA
im, d = base('MENU — MODO SOBREVIVÊNCIA (0.78.0)',
             'entre DESAFIOS e PONTUAÇÕES · 1 contra 1 '
             'sem parar · a vida carrega')
itens = ['ARCADE', 'VS', 'TREINO', 'DESAFIOS',
         'SOBREVIVÊNCIA', 'PONTUAÇÕES', 'OPÇÕES',
         'CRÉDITOS']
for i, nome in enumerate(itens):
    y = 140 + i * 62
    destaque = nome == 'SOBREVIVÊNCIA'
    painel(d, 70, y, 700, y + 50,
           AMARELO if destaque else BORDA)
    d.text((110, y + 25), nome, font=fonte(27),
           fill=AMARELO if destaque else BRANCO,
           anchor='lm')
    if destaque:
        d.text((680, y + 25), '♥ sem parar, a vida carrega',
               font=fonte(19, False), fill=VERMELHO,
               anchor='rm')
por(im, sprite('guigo', 'idle', 430), 930, 660)
d.text((930, 128), 'DARKNESS', font=fonte(24),
       fill=ROXO, anchor='ma')
im.convert('RGB').save(REND / '350-menu-sobrevivencia.png')

# 351: vida que carrega + cura decrescente
im, d = base('SOBREVIVÊNCIA — A VIDA CARREGA',
             'venceu: recupera 30% da vida máxima, '
             'caindo 2% por vitória (piso 10%)')
por(im, sprite('guigo', 'vitoria', 360), 300, 640)
por(im, sprite('alex', 'cair', 175, espelhar=True), 980, 620)
d.text((300, 150), 'VITÓRIA 1!', font=fonte(34),
       fill=AMARELO, anchor='ma')
barra(d, 110, 200, 380, 53 / 110, VERDE,
      'vida 20 + cura 33 = 53 / 110')
d.text((980, 150), 'PRÓXIMO OPONENTE ▶', font=fonte(26),
       fill=BRANCO, anchor='ma')
barra(d, 790, 200, 380, 35 / 100, ROXO,
      'energia dele: 35 (sobe +5/vitória)')
painel(d, 430, 452, 850, 652)
d.text((640, 474), 'CURA POR VITÓRIA', font=fonte(22),
       fill=AMARELO, anchor='ma')
for i, (v, c) in enumerate([(0, '30%'), (1, '28%'),
                            (5, '20%'), (10, '10% (piso)')]):
    d.text((480, 512 + i * 32), f'vitória {v + 1}:',
           font=fonte(20, False), fill=CINZA)
    d.text((800, 512 + i * 32), c, font=fonte(20),
           fill=VERDE, anchor='ra')
im.convert('RGB').save(
    REND / '351-sobrevivencia-vida-carrega.png')

# 352: ciclo de 7 + fim da sequencia
im, d = base('SOBREVIVÊNCIA — CICLO DE 7',
             '6 amigos embaralhados (espelho vale) + '
             'ASSOMBRADO forte fechando o ciclo')
pers = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi',
        'alex']
nomes = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'MUSHI',
         'ALEX']
for i, (pp, nn) in enumerate(zip(pers, nomes)):
    x = 130 + i * 155
    por(im, sprite(pp, 'idle', 300), x, 560)
    d.text((x, 578), nn, font=fonte(18), fill=BRANCO,
           anchor='ma')
    d.text((x, 232), str(i + 1), font=fonte(26),
           fill=ROXO, anchor='ma')
# Assombrado: silhueta escura do Darkness
sil = sprite('guigo', 'idle', 330)
alfa = sil.split()[3]
preto = Image.new('RGBA', sil.size, (8, 6, 16, 255))
preto.putalpha(alfa)
por(im, preto, 1140, 560)
d.text((1140, 578), 'ASSOMBRADO', font=fonte(18),
       fill=VERMELHO, anchor='ma')
d.text((1140, 202), '7 ⚠ FORTE', font=fonte(24),
       fill=VERMELHO, anchor='ma')
painel(d, 170, 612, 1110, 664, VERMELHO)
d.text((640, 638), 'perdeu ou empatou: FIM DA '
       'SOBREVIVÊNCIA → NOVA TENTATIVA (recorde na tabela)',
       font=fonte(19), fill=BRANCO, anchor='mm')
im.convert('RGB').save(
    REND / '352-sobrevivencia-ciclo-sete.png')
print('renders 350-352 gerados')
