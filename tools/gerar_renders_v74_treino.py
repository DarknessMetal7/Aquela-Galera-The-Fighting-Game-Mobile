#!/usr/bin/env python3
"""Renders-espelho 338-340 (Mobile 0.74.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): pagina TREINO das OPCOES, HUD do treino
(dano do combo + historico + boneco Defende tudo) e a
matriz altura x postura da defesa. Nao e captura do
aparelho.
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
VERMELHO = (248, 113, 113)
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


# 338: OPCOES pagina 4 TREINO
im, d = base('OPÇÕES — PÁGINA TREINO',
             'boneco profissional · energia · vida dele · '
             'histórico · resetar posição')
linhas = [('Boneco no treino', 'Defende tudo'),
          ('Energia no treino', 'Cheia'),
          ('Vida dele no treino', 'Cheia'),
          ('Histórico de comandos', 'Ligado'),
          ('Hitbox no treino', 'Desligada'),
          ('Resetar posição', 'na pausa do treino')]
for i, (nome, valor) in enumerate(linhas):
    y = 140 + i * 72
    painel(d, 60, y, 820, y + 58,
           cor=AMARELO if i == 0 else BORDA)
    d.text((100, y + 14), nome, font=fonte(27),
           fill=BRANCO)
    d.text((760, y + 16), valor, font=fonte(24),
           fill=AMARELO, anchor='ra')
d.text((60, 592), '◀ ANTERIOR        TREINO · página 4 de 4',
       font=fonte(20), fill=(200, 180, 230))
d.text((60, 626), 'defende tudo troca a postura no mixup · '
       'baixo perde pro alto, em pé perde pro baixo',
       font=fonte(18, False), fill=(200, 180, 230))
por(im, sprite('nuscas', 'idle2', 320), 1010, 640)
por(im, sprite('piu', 'idle2', 340, espelhar=True),
    1170, 640)
im.save(REND / '338-opcoes-treino-profissional.png')

# 339: HUD do treino na luta
im, d = base('TREINO — DANO DO COMBO + HISTÓRICO',
             'boneco: Defende tudo · recorde da sessão · '
             'comandos com direção relativa')
# chao
d.rectangle([0, 620, 1280, 720], fill=(30, 22, 48, 255))
d.line([(0, 620), (1280, 620)], fill=BORDA, width=3)
por(im, sprite('guigo', 'soco', 430), 430, 625)
por(im, sprite('alex', 'agachar', 330, espelhar=True),
    830, 625)
d.text((800, 150), 'TREINO · boneco: Defende tudo',
       font=fonte(24), fill=(200, 180, 230), anchor='ma')
painel(d, 40, 140, 430, 196)
d.text((235, 156), 'dano 19,5 · recorde 24,3',
       font=fonte(26), fill=AMARELO, anchor='ma')
painel(d, 40, 212, 300, 470)
d.text((170, 226), 'COMANDOS', font=fonte(20),
       fill=(200, 180, 230), anchor='ma')
entradas = ['↓ GARRA', '· GARRA', '→ CHUTE',
            '↘ ESPECIAL', '↓ GARRA']
for i, entrada in enumerate(entradas):
    d.text((170, 262 + i * 38), entrada, font=fonte(24),
           fill=BRANCO if i == len(entradas) - 1
           else (200, 180, 230), anchor='ma')
d.text((830, 250), 'postura baixa: defendeu o baixo',
       font=fonte(21), fill=VERDE, anchor='ma')
im.save(REND / '339-treino-hud-dano-historico.png')

# 340: matriz altura x postura
im, d = base('DEFESA POR ALTURA × POSTURA',
             'baixo só agachado · alto só em pé · '
             'médio dos dois · agarrão fura tudo')
cenas = [
    ('BAIXO × EM PÉ', 'ENTRA!', VERMELHO,
     ('alex', 'agachar', False),
     ('rodolpho', 'bloquear', True)),
    ('ALTO × AGACHADO', 'ENTRA!', VERMELHO,
     ('piu', 'chute', False), ('nuscas', 'agachar', True)),
    ('MIXUP × DEFENDE TUDO', 'DEFENDEU', VERDE,
     ('mushi', 'soco', False), ('rodolpho', 'agachar', True)),
]
for i, (titulo, veredito, cor, a, b) in enumerate(cenas):
    x0 = 40 + i * 420
    painel(d, x0, 140, x0 + 400, 640)
    d.text((x0 + 200, 158), titulo, font=fonte(24),
           fill=BRANCO, anchor='ma')
    d.text((x0 + 200, 196), veredito, font=fonte(30),
           fill=cor, anchor='ma')
    por(im, sprite(a[0], a[1], 330, espelhar=a[2]),
        x0 + 115, 610)
    por(im, sprite(b[0], b[1], 300, espelhar=b[2]),
        x0 + 300, 610)
im.save(REND / '340-defesa-altura-postura.png')
print('renders 338-340 ok')
