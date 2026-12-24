#!/usr/bin/env python3
"""Renders-espelho 344-346 (Mobile 0.76.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): sequencia de 5 golpes do Darkness, tabela
dos seis supers com particao e identidade do Batuta/
Mushi. Nao e captura do aparelho.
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


def rodape(d):
    d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
           'GUARDADO — não mostrar ainda', font=fonte(19),
           fill=AMARELO)


def chao(d, y=620):
    d.rectangle([0, y, 1280, 720], fill=(30, 22, 48, 255))
    d.line([(0, y), (1280, y)], fill=BORDA, width=3)


def impacto(d, cx, cy, r=54, cor=AMARELO):
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1),
                   (1, 1), (-1, 1), (1, -1), (-1, -1)]:
        d.line([(cx + dx * r * 0.35, cy + dy * r * 0.35),
                (cx + dx * r, cy + dy * r)],
               fill=cor, width=5)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12],
              fill=BRANCO)


# 344: Darkness, sequencia de 5 garras
im, d = base('SUPER — GARRAS DO ECLIPSE ×5',
             'acerto limpo no chão: 5 golpes a cada 9f · '
             'mesmo dano total 24,34 · Darkness só garra')
chao(d)
por(im, sprite('guigo', 'especial', 350), 470, 625)
por(im, sprite('alex', 'hit', 350, espelhar=True), 820, 625)
impacto(d, 690, 360, 58, ROXO)
d.text((640, 140), '5 ACERTOS!', font=fonte(40),
       fill=AMARELO, anchor='ma')
d.text((470, 185), 'Darkness', font=fonte(22),
       fill=ROXO, anchor='ma')
d.text((820, 185), 'no chão, sem defender', font=fonte(22),
       fill=(200, 180, 230), anchor='ma')
# barra da particao
painel(d, 190, 505, 1090, 575)
pesos = [15, 15, 20, 20, 30]
cores = [(124, 58, 237), (139, 92, 246), (167, 139, 250),
         (196, 141, 253), (250, 204, 21)]
x = 210
for i, (p, cor) in enumerate(zip(pesos, cores), 1):
    w = int(860 * p / 100)
    d.rectangle([x, 528, x + w - 4, 558], fill=cor)
    d.text((x + w / 2, 533), f'{i} · {p}%',
           font=fonte(19), fill=BRANCO, anchor='ma')
    x += w
d.text((640, 585), '15/15/20/20/30% do total · escala do '
       'combo congelada no 1º golpe · final derruba',
       font=fonte(19), fill=(200, 190, 230), anchor='ma')
rodape(d)
im.save(REND / '344-super-sequencia-cinco-golpes.png')

# 345: tabela dos seis supers
im, d = base('SUPER MULTI-HIT — OS SEIS',
             'total canônico igual ao de antes · SDM ×1,35 · '
             'defendido/no ar/whiff = golpe único')
linhas = [
    ('guigo', 'DARKNESS', 'GARRAS DO ECLIPSE',
     '24,34', '32,85'),
    ('rodolpho', 'BATUTA', 'ONDA SÍSMICA GIGANTE',
     '24,00', '32,40'),
    ('nuscas', 'NUSCAS', 'GIRO SAMAMBAIA TOTAL',
     '22,06', '29,79'),
    ('piu', 'PIU', 'BEAT FINAL DA TURMA',
     '22,98', '31,03'),
    ('mushi', 'MUSHI', 'JUDÔ QUE JOGA LONGE',
     '25,00', '33,75'),
    ('alex', 'ALEX', 'CORTE PELAS COSTAS',
     '23,50', '31,73'),
]
painel(d, 90, 130, 1190, 610)
d.text((640, 148), '5 GOLPES NO CHÃO · PARTIÇÃO '
       '15/15/20/20/30% · RECUPERAÇÃO IGUAL',
       font=fonte(21), fill=AMARELO, anchor='ma')
for i, (pers, nome, golpe, dano, sdm) in enumerate(linhas):
    y = 195 + i * 68
    por(im, sprite(pers, 'idle2', 62), 165, y + 52)
    d.text((215, y + 8), nome, font=fonte(22), fill=BRANCO)
    d.text((430, y + 8), golpe, font=fonte(21),
           fill=(200, 190, 230))
    d.text((950, y + 8), dano, font=fonte(22),
           fill=VERDE, anchor='ma')
    d.text((1090, y + 8), f'SDM {sdm}', font=fonte(20),
           fill=VERMELHO, anchor='ma')
    if i < 5:
        d.line([(130, y + 60), (1150, y + 60)],
               fill=(70, 55, 110), width=2)
d.text((640, 625), 'tontura só no final pelo total · '
       'pontos sem farm · apanhar no meio cancela',
       font=fonte(20), fill=(200, 190, 230), anchor='ma')
im.save(REND / '345-super-tabela-seis.png')

# 346: identidade Batuta (onda pulsa) + Mushi (joga no final)
im, d = base('SUPER — ONDA QUE PULSA, JUDÔ QUE SEGURA',
             'Batuta: 5 pulsos da onda · Mushi: segura nos '
             '4 primeiros e só joga longe no final')
chao(d)
d.line([(640, 130), (640, 620)], fill=(70, 55, 110), width=3)
por(im, sprite('rodolpho', 'soco', 380), 265, 625)
por(im, sprite('nuscas', 'hit', 380, espelhar=True),
    500, 625)
for r in (30, 50, 70):
    d.ellipse([445 - r, 395 - r, 445 + r, 395 + r],
              outline=(249, 115, 22), width=5)
d.text((320, 150), 'ONDA SÍSMICA GIGANTE ×5',
       font=fonte(23), fill=(251, 146, 60), anchor='ma')
d.text((320, 185), 'pulso a cada 9f no defensor',
       font=fonte(19, False), fill=(200, 190, 230),
       anchor='ma')
por(im, sprite('mushi', 'soco', 380), 815, 625)
por(im, sprite('piu', 'cair', 190, espelhar=True),
    1040, 625)
impacto(d, 960, 330, 44, AMARELO)
d.text((960, 150), 'JUDÔ QUE JOGA LONGE',
       font=fonte(23), fill=AMARELO, anchor='ma')
d.text((960, 185), 'escape vale no 1º contato · '
       'final joga pra trás', font=fonte(19, False),
       fill=(200, 190, 230), anchor='ma')
rodape(d)
im.save(REND / '346-super-onda-judo.png')
print('renders 344-346 gerados')
