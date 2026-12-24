#!/usr/bin/env python3
"""Renders-espelho 326-328 (Mobile 0.70.0, controles
configuraveis fisico + toque).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado com os sprites aprovados (poses existentes,
sem arte nova): pagina CONTROLES das OPCOES, luta com
botoes de toque remapeados e o painel da permutacao/
aliases/analogico/tamanhos. Nao e captura do aparelho.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERMELHO = (239, 68, 68)
AZUL = (56, 189, 248); FUNDO = (22, 16, 36, 255)
PAINEL = (16, 12, 34, 255); BORDA = (139, 92, 246)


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
    return ImageOps.mirror(im) if espelhar else im


def por(im, spr, cx, chao_y):
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(chao_y - spr.height)))


def linha_opcao(d, y, nome, valor, destaque=False):
    d.rounded_rectangle([230, y, 1050, y + 48], 10,
                        fill=(52, 20, 98, 255) if destaque
                        else PAINEL,
                        outline=AMARELO if destaque else BORDA,
                        width=3 if destaque else 2)
    d.rectangle([230, y, 238, y + 48],
                fill=AMARELO if destaque else (198, 44, 52))
    d.text((270, y + 11), nome, font=fonte(26), fill=BRANCO)
    d.text((985, y + 11), valor, font=fonte(26),
           fill=AMARELO, anchor='ra')
    d.text((1015, y + 11), '‹ ›', font=fonte(24),
           fill=(216, 180, 254), anchor='ma')


# 326: OPCOES pagina 2 CONTROLES (exemplo remapeado)
im, d = base('OPÇÕES · CONTROLES (página 2 de 3)',
             'toque numa ação pra girar o botão — '
             'troca com quem tinha, nunca duplica')
linhas = [('Soco / Garra', 'R1', True), ('Chute', 'Y', False),
          ('Especial', 'B', False),
          ('Provocação (taunt)', 'A', False),
          ('Empurrão CD', 'X', False),
          ('Modo MAX', 'L1', False),
          ('Analógico', 'Sensível', False),
          ('Restaurar padrão', 'X·Y·B·A·R1·L1', False)]
for i, (nome, valor, dest) in enumerate(linhas):
    linha_opcao(d, 118 + i * 54, nome, valor, dest)
d.rounded_rectangle([230, 556, 480, 600], 10, fill=PAINEL,
                    outline=BORDA, width=2)
d.text((355, 567), '◀  ANTERIOR', font=fonte(22),
       fill=BRANCO, anchor='ma')
d.text((640, 567), 'CONTROLES · página 2 de 3',
       font=fonte(20, False), fill=(200, 180, 230),
       anchor='ma')
d.rounded_rectangle([800, 556, 1050, 600], 10, fill=PAINEL,
                    outline=BORDA, width=2)
d.text((925, 567), 'PRÓXIMA  ▶', font=fonte(22),
       fill=BRANCO, anchor='ma')
d.text((640, 620),
       'menus seguem A confirma · B volta, '
       'mesmo remapeando tudo',
       font=fonte(20, False), fill=(200, 180, 230),
       anchor='ma')
por(im, sprite('guigo', 'idle', 300), 120, 640)
im.convert('RGB').save(REND / '326-controles-opcoes-pagina.png')

# 327: luta com toque remapeado (Especial 1a, Garra 3a)
im, d = base('TOQUE REMAPEADO NA LUTA',
             'Especial na 1ª posição · Garra na 3ª · '
             'rótulo e cor seguem a ação')
d.rectangle([0, 600, 1280, 720], fill=(38, 30, 54, 255))
d.line([(0, 600), (1280, 600)], fill=ROXO, width=3)
por(im, sprite('guigo', 'idle', 430), 430, 600)
por(im, sprite('alex', 'idle', 430, espelhar=True), 850, 600)
# direcional espelho
d.rounded_rectangle([70, 430, 230, 590], 18,
                    fill=(20, 10, 38, 200), outline=ROXO,
                    width=3)
d.text((150, 445), '▲', font=fonte(30), fill=BRANCO,
       anchor='ma')
d.text((150, 545), '▼', font=fonte(30), fill=BRANCO,
       anchor='ma')
d.text((95, 495), '◀', font=fonte(30), fill=BRANCO,
       anchor='ma')
d.text((205, 495), '▶', font=fonte(30), fill=BRANCO,
       anchor='ma')
# botoes remapeados tamanho Grande (1,12)
botoes = [(880, 540, 50, 'GARRAS', ROXO),
          (1010, 540, 50, 'CHUTE', AZUL),
          (1140, 540, 50, 'GARRA', VERMELHO),
          (640, 605, 42, 'TAUNT', AMARELO)]
for cx, cy, r, rotulo, cor in botoes:
    d.ellipse([cx - r, cy - r, cx + r, cy + r],
              fill=(20, 10, 38, 200), outline=cor, width=4)
    d.text((cx, cy - 11), rotulo, font=fonte(19),
           fill=BRANCO, anchor='ma')
d.text((640, 150), 'tamanho Grande (1,12×) · '
       'Empurrão/MAX: SOCO+CHUTE · BAIXO+TAUNT',
       font=fonte(22, False), fill=(200, 190, 230),
       anchor='ma')
im.convert('RGB').save(REND / '327-controles-toque-luta.png')

# 328: painel permutacao/aliases/analogico/tamanhos
im, d = base('PERMUTAÇÃO SEM DUPLICAR',
             'aliases espelham o slot · analógico e '
             'tamanho configuráveis · salvo validado')
blocos = [
    ('PADRÃO', 'X Soco/Garra · Y Chute · B Especial\n'
     'A Provocação · R1 Empurrão CD · L1 Modo MAX'),
    ('GIRAR = TROCAR', 'Soco X→Y: Chute herda o X\n'
     'nunca duplica, nunca fica sem ação'),
    ('ALIASES', 'J/Espaço=X · K=Y · L=B · U/SELECT=A\n'
     'R2=R1 · L2=L1 (remapear vale pra todos)'),
    ('ANALÓGICO', 'Desligado · Normal 0,35 · '
     'Sensível 0,22\nDuro 0,50 · '
     'hat do D-pad sempre vale'),
    ('TOQUE', '4 ações × 4 posições aprovadas\n'
     'Pequeno 0,88× · Normal · Grande 1,12×'),
    ('PVP / MENUS', 'ACT 10/9 de sempre, protocolo intacto\n'
     'menus: A confirma · B volta (físicos)'),
]
for i, (titulo, texto) in enumerate(blocos):
    x = 60 + (i % 2) * 600
    y = 125 + (i // 2) * 175
    d.rounded_rectangle([x, y, x + 560, y + 155], 14,
                        fill=PAINEL, outline=BORDA, width=2)
    d.text((x + 28, y + 18), titulo, font=fonte(27),
           fill=AMARELO)
    d.multiline_text((x + 28, y + 62), texto,
                     font=fonte(22, False), fill=BRANCO,
                     spacing=8)
im.convert('RGB').save(REND / '328-controles-permutacao-painel.png')
print('renders 326-328 gerados')
