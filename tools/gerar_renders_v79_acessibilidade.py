#!/usr/bin/env python3
"""Renders-espelho 353-355 (Mobile 0.79.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): pagina ACESSIBILIDADE das OPCOES,
indicadores por forma/%/contraste na luta e
flash/tremor/vibracao/TalkBack. Nao e captura.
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
AZUL = (125, 211, 252); CINZA = (200, 190, 230)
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


# 353: OPCOES pagina 5 ACESSIBILIDADE
im, d = base('OPÇÕES — ACESSIBILIDADE (0.79.0)',
             'página 5 de 5 · tudo fica salvo no aparelho')
linhas = [
    ('Flashes da tela', 'Normal › Reduzidos › Desligados'),
    ('Tremor da tela', 'Normal › Reduzido › Desligado'),
    ('Vibração', 'Leve › Forte › Desligada'),
    ('Indicadores por forma', 'Ligados'),
    ('Alto contraste do HUD', 'Desligado'),
    ('Leitura de tela (TalkBack)', 'Ligada'),
    ('Pausa ao sair do app', 'Ligada'),
    ('Restaurar acessibilidade', 'padrão'),
]
for i, (nome, valor) in enumerate(linhas):
    y = 128 + i * 62
    painel(d, 70, y, 850, y + 50,
           AMARELO if i == 0 else BORDA)
    d.text((105, y + 25), nome, font=fonte(25),
           fill=BRANCO, anchor='lm')
    d.text((820, y + 25), valor, font=fonte(21),
           fill=AMARELO, anchor='rm')
por(im, sprite('guigo', 'idle', 430), 1065, 660)
d.text((1065, 128), 'DARKNESS', font=fonte(24),
       fill=ROXO, anchor='ma')
im.convert('RGB').save(
    REND / '353-opcoes-acessibilidade.png')

# 354: luta com indicadores por forma + % + contraste
im, d = base('LUTA — FORMA + % SEM DEPENDER DE COR',
             '▲ J1 · ■ J2 · forma em cada botão · '
             'alto contraste opcional do HUD')
# barras de vida com rotulo forma+%
for x, frac, cor, rotulo in (
        (60, 0.73, VERDE, '▲ J1 73%'),
        (700, 0.41, AMARELO, '■ J2 41%')):
    d.rounded_rectangle([x, 128, x + 520, 172], 10,
                        fill=(30, 30, 30, 255),
                        outline=BRANCO, width=4)
    d.rounded_rectangle([x + 4, 132, x + 4 + 512 * frac, 168],
                        8, fill=cor)
    # J1 rotula na ponta esquerda, J2 na direita
    # (igual barraVida no jogo)
    if x < 640:
        d.text((x + 18, 150), rotulo, font=fonte(26),
               fill=(10, 10, 10), anchor='lm')
    else:
        d.text((x + 502, 150), rotulo, font=fonte(26),
               fill=BRANCO, anchor='rm')
d.text((640, 150), '60', font=fonte(30), fill=BRANCO,
       anchor='mm')
por(im, sprite('guigo', 'soco', 360), 380, 620)
por(im, sprite('alex', 'bloquear', 360, espelhar=True),
    900, 620)
d.text((380, 218), 'DARKNESS (garra)', font=fonte(22),
       fill=ROXO, anchor='ma')
d.text((900, 218), 'ALEX (guarda)', font=fonte(22),
       fill=AZUL, anchor='ma')
# botoes de toque com forma
for i, (forma, rotulo, cor) in enumerate((
        ('●', 'GARRA', VERMELHO), ('▲', 'CHUTE', AZUL),
        ('■', 'GARRAS', ROXO), ('◆', 'TAUNT', AMARELO))):
    cy = 600
    cx = 150 + i * 135
    d.ellipse([cx - 48, cy - 48, cx + 48, cy + 48],
              fill=PAINEL, outline=cor, width=4)
    d.text((cx, cy - 26), forma, font=fonte(24),
           fill=BRANCO, anchor='mm')
    d.text((cx, cy + 16), rotulo, font=fonte(19),
           fill=BRANCO, anchor='mm')
im.convert('RGB').save(
    REND / '354-luta-indicadores-forma.png')

# 355: flash/tremor/vibracao/TalkBack
im, d = base('FLASH · TREMOR · VIBRAÇÃO · TALKBACK',
             'reduzido = 35% · desligado = zero · '
             'vibração com trava de 70ms')
colunas = [
    ('FLASH', ['Normal: alfa 52', 'Reduzido: alfa 18',
               'Desligado: alfa 0',
               'sprite não estoura branco',
               'guarda/tontura sem piscar'], AMARELO),
    ('TREMOR', ['Normal: até 13px (K.O.)',
                'Reduzido: até 4,6px',
                'Desligado: 0px',
                'só o desenho local',
                'PvP sem campo novo'], AZUL),
    ('VIBRAÇÃO', ['Leve: 14–45ms', 'Forte: 28–90ms',
                  'só no seu lutador',
                  'super: 1º + final',
                  'demo/replay: nunca'], VERDE),
]
for i, (titulo, itens, cor) in enumerate(colunas):
    x = 60 + i * 410
    painel(d, x, 140, x + 380, 430, cor)
    d.text((x + 190, 172), titulo, font=fonte(28),
           fill=cor, anchor='ma')
    for j, item in enumerate(itens):
        d.text((x + 28, 228 + j * 40), '· ' + item,
               font=fonte(21, False), fill=BRANCO)
painel(d, 60, 462, 1220, 640, ROXO)
d.text((640, 486), 'LEITURA DE TELA (TalkBack)',
       font=fonte(26), fill=ROXO, anchor='ma')
d.text((640, 536),
       '“Luta. DARKNESS com 73 por cento de vida, '
       'ALEX com 41 por cento. LUTEM!”',
       font=fonte(23, False), fill=BRANCO, anchor='ma')
d.text((640, 582),
       'anuncia tela, foco e avisos — nunca a cada quadro',
       font=fonte(21, False), fill=CINZA, anchor='ma')
im.convert('RGB').save(
    REND / '355-flash-tremor-vibracao-talkback.png')
print('renders 353-355 ok')
