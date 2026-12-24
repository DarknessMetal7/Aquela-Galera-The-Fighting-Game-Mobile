#!/usr/bin/env python3
"""Renders-espelho 290-292 do CONTROLE FISICO 0.58.0.

Espelho (nao e captura do aparelho): sprites reais dos
assets + mapeamento/geometria da implementacao no
MainActivity.kt (X/J/Espaco soco-garra, Y/K chute,
B/R1/L especial, A/L1/U taunt, START pausa; foco espacial
com anel amarelo/roxo; zona morta do analogico 0,35).
290: mapa do gamepad/teclado na luta (Darkness x Alex).
291: foco do controle nos menus (menu, selecao, opcoes).
292: fontes unificadas dedo+tecla+analogico e zona morta.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PASTAS = {'DARKNESS': 'guigo', 'BATUTA': 'rodolpho',
          'NUSCAS': 'nuscas', 'PIU': 'piu', 'MUSHI': 'mushi',
          'ALEX': 'alex'}
W, H = 960, 540
FUNDO = (16, 10, 28)
AMARELO = (250, 204, 21)
VERMELHO = (239, 68, 68)
AZUL = (56, 189, 248)
VERDE = (52, 220, 110)
ROXO = (168, 85, 247)
ROXO_CLARO = (216, 180, 254)
BRANCO = (255, 255, 255)
PAINEL = (26, 16, 44)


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
    d.text((W // 2, 32), titulo, font=fonte(29), fill=BRANCO,
           anchor='mm', stroke_width=2, stroke_fill=(60, 20, 90))
    d.text((W // 2, 62), sub, font=fonte(15, False),
           fill=ROXO_CLARO, anchor='mm')
    d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
           font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
    return img, d


def sprite(nome, altura, pose='idle', espelhar=False):
    caminho = (RAIZ / 'app/src/main/assets/sprites' /
               PASTAS[nome] / 'skin1' / f'{pose}.png')
    im = Image.open(caminho).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    largura = max(1, int(im.width * altura / im.height))
    im = im.resize((largura, altura), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def colar(img, nome, cx, base_y, altura, pose='idle',
          espelhar=False):
    sp = sprite(nome, altura, pose, espelhar)
    img.paste(sp, (int(cx - sp.width / 2),
                   int(base_y - altura)), sp)


def anel_foco(d, r):
    d.rounded_rectangle([r[0] - 5, r[1] - 5, r[2] + 5, r[3] + 5],
                        radius=14, outline=(139, 92, 246, 160),
                        width=9)
    d.rounded_rectangle([r[0] - 5, r[1] - 5, r[2] + 5, r[3] + 5],
                        radius=14, outline=AMARELO, width=4)


def botao(d, cx, cy, raio, letra, cor):
    d.ellipse([cx - raio, cy - raio, cx + raio, cy + raio],
              fill=cor, outline=BRANCO, width=3)
    d.text((cx, cy), letra, font=fonte(26), fill=(20, 10, 30),
           anchor='mm')


# ---------------- 290: mapa na luta ----------------
img, d = base('CONTROLE FÍSICO NA LUTA',
              'gamepad Bluetooth/USB e teclado · mesmo buffer, CD, mash e PvP do toque')
# chao e lutadores reais
d.rectangle([0, 452, W, H], fill=(24, 14, 40))
d.line([(0, 452), (W, 452)], fill=ROXO, width=3)
colar(img, 'DARKNESS', 150, 452, 300, pose='soco')
colar(img, 'ALEX', 812, 452, 300, pose='bloquear', espelhar=True)
d.text((150, 478), 'DARKNESS · GARRA', font=fonte(17),
       fill=BRANCO, anchor='mm')
d.text((812, 478), 'ALEX', font=fonte(17), fill=BRANCO,
       anchor='mm')
# corpo do gamepad desenhado por codigo
d.rounded_rectangle([268, 150, 692, 392], radius=70,
                    fill=PAINEL, outline=ROXO, width=4)
d.rounded_rectangle([300, 128, 430, 158], radius=12,
                    fill=PAINEL, outline=ROXO_CLARO, width=2)
d.text((365, 143), 'L1 · TAUNT', font=fonte(15), fill=BRANCO,
       anchor='mm')
d.rounded_rectangle([530, 128, 660, 158], radius=12,
                    fill=PAINEL, outline=ROXO_CLARO, width=2)
d.text((595, 143), 'R1 · ESPECIAL', font=fonte(15), fill=BRANCO,
       anchor='mm')
# cruz do D-pad
cx, cy = 372, 262
d.polygon([(cx - 22, cy - 66), (cx + 22, cy - 66),
           (cx + 22, cy - 22), (cx + 66, cy - 22),
           (cx + 66, cy + 22), (cx + 22, cy + 22),
           (cx + 22, cy + 66), (cx - 22, cy + 66),
           (cx - 22, cy + 22), (cx - 66, cy + 22),
           (cx - 66, cy - 22), (cx - 22, cy - 22)],
          fill=(46, 16, 101), outline=ROXO_CLARO, width=3)
d.text((cx, cy - 44), '▲', font=fonte(20), fill=BRANCO, anchor='mm')
d.text((cx, cy + 44), '▼', font=fonte(20), fill=BRANCO, anchor='mm')
d.text((cx - 44, cy), '◀', font=fonte(20), fill=BRANCO, anchor='mm')
d.text((cx + 44, cy), '▶', font=fonte(20), fill=BRANCO, anchor='mm')
d.text((cx + 14, 374), 'andar · defender · pular', font=fonte(13, False),
       fill=ROXO_CLARO, anchor='mm')
# analogico
d.ellipse([438, 300, 502, 364], fill=(20, 10, 38),
          outline=ROXO_CLARO, width=3)
d.ellipse([456, 318, 484, 346], fill=ROXO, outline=BRANCO, width=2)
# botoes de acao
botao(d, 596, 206, 30, 'Y', AZUL)
botao(d, 540, 262, 30, 'X', VERMELHO)
botao(d, 652, 262, 30, 'B', ROXO)
botao(d, 596, 318, 30, 'A', AMARELO)
d.text((596, 362), 'X garra · Y chute', font=fonte(13),
       fill=BRANCO, anchor='mm')
d.text((596, 380), 'B especial · A taunt', font=fonte(13),
       fill=BRANCO, anchor='mm')
d.text((480, 196), 'START', font=fonte(13), fill=BRANCO, anchor='mm')
d.rounded_rectangle([448, 206, 512, 228], radius=10,
                    fill=(20, 10, 38), outline=ROXO_CLARO, width=2)
d.text((480, 242), 'pausa', font=fonte(12, False),
       fill=ROXO_CLARO, anchor='mm')
d.text((480, 420), 'teclado: WASD/setas · J/Espaço garra · K chute · L especial · U taunt · P pausa',
       font=fonte(16), fill=BRANCO, anchor='mm',
       stroke_width=2, stroke_fill=(0, 0, 0))
img.save(RAIZ / 'renders/290-controle-fisico-luta.png')

# ---------------- 291: foco nos menus ----------------
img, d = base('FOCO DO CONTROLE NOS MENUS',
              'direcional move o anel amarelo · A confirma · B volta · volta circular nas bordas')
# painel menu
d.rounded_rectangle([36, 96, 316, 470], radius=16, fill=PAINEL,
                    outline=ROXO, width=3)
d.text((176, 122), 'MENU', font=fonte(20), fill=AMARELO, anchor='mm')
itens = ['ARCADE', 'VS', 'TREINO', 'PONTUAÇÕES', 'OPÇÕES', 'CRÉDITOS']
for i, nome in enumerate(itens):
    y = 146 + i * 50
    r = [56, y, 296, y + 40]
    d.rounded_rectangle(r, radius=10, fill=(38, 22, 66),
                        outline=(90, 70, 130), width=2)
    d.text((176, y + 20), nome, font=fonte(17), fill=BRANCO,
           anchor='mm')
    if i == 0:
        anel_foco(d, r)
d.text((176, 452), 'foco inicial: ARCADE', font=fonte(13, False),
       fill=ROXO_CLARO, anchor='mm')
# painel selecao
d.rounded_rectangle([340, 96, 648, 470], radius=16, fill=PAINEL,
                    outline=ROXO, width=3)
d.text((494, 122), 'SELEÇÃO', font=fonte(20), fill=AMARELO,
       anchor='mm')
nomes = ['DARKNESS', 'BATUTA', 'NUSCAS', 'PIU', 'MUSHI', 'ALEX']
for i, nome in enumerate(nomes):
    x = 362 + i * 46
    r = [x, 146, x + 40, 230]
    d.rectangle(r, fill=(12, 8, 30), outline=(90, 70, 130), width=2)
    if i == 0:
        anel_foco(d, r)
for i, nome in enumerate(nomes):
    colar(img, nome, 382 + i * 46, 228, 76)
d.rounded_rectangle([444, 252, 544, 352], radius=10,
                    fill=(12, 8, 30), outline=VERMELHO, width=2)
d.text((494, 302), '?', font=fonte(52), fill=ROXO_CLARO, anchor='mm')
r = [394, 392, 594, 440]
d.rounded_rectangle(r, radius=12, fill=(109, 40, 217),
                    outline=AMARELO, width=2)
d.text((494, 416), 'LUTAR ▶', font=fonte(24), fill=BRANCO,
       anchor='mm')
d.text((494, 458), 'baixo do ? cai no LUTAR', font=fonte(13, False),
       fill=ROXO_CLARO, anchor='mm')
# painel opcoes
d.rounded_rectangle([672, 96, 924, 470], radius=16, fill=PAINEL,
                    outline=ROXO, width=3)
d.text((798, 122), 'OPÇÕES', font=fonte(20), fill=AMARELO,
       anchor='mm')
ops = [('Tempo', '60'), ('Dificuldade', 'Normal'),
       ('Som', 'Ligado'), ('Música', 'Ligada'),
       ('Cenário', 'Aleatório')]
for i, (nome, valor) in enumerate(ops):
    y = 146 + i * 52
    r = [692, y, 904, y + 42]
    d.rounded_rectangle(r, radius=10, fill=(38, 22, 66),
                        outline=(90, 70, 130), width=2)
    d.text((706, y + 21), nome, font=fonte(15), fill=BRANCO,
           anchor='lm')
    d.text((890, y + 21), valor, font=fonte(15), fill=AMARELO,
           anchor='rm')
    if i == 1:
        anel_foco(d, r)
d.text((798, 440), 'A troca o valor', font=fonte(14, False),
       fill=ROXO_CLARO, anchor='mm')
img.save(RAIZ / 'renders/291-controle-fisico-foco-menus.png')

# ---------------- 292: fontes + zona morta ----------------
img, d = base('DEDO + TECLA + ANALÓGICO JUNTOS',
              'nenhuma fonte apaga a outra · segurar não repete ação · sair limpa o segurado')
fontes = [('DEDO', 'direcional da tela', AZUL),
          ('TECLA', 'D-pad · WASD/setas', VERDE),
          ('ANALÓGICO', 'zona morta 0,35', AMARELO)]
for i, (nome, sub, cor) in enumerate(fontes):
    y = 116 + i * 92
    d.rounded_rectangle([48, y, 330, y + 72], radius=14,
                        fill=PAINEL, outline=cor, width=3)
    d.text((189, y + 24), nome, font=fonte(21), fill=BRANCO,
           anchor='mm')
    d.text((189, y + 50), sub, font=fonte(14, False),
           fill=ROXO_CLARO, anchor='mm')
    d.line([(330, y + 36), (430, 252)], fill=cor, width=4)
    d.polygon([(430, 252), (412, 242), (414, 262)], fill=cor)
d.rounded_rectangle([438, 196, 640, 308], radius=16, fill=PAINEL,
                    outline=AMARELO, width=4)
d.text((539, 228), 'apertados', font=fonte(24), fill=AMARELO,
       anchor='mm')
d.text((539, 258), 'mesmo conjunto do toque', font=fonte(13, False),
       fill=ROXO_CLARO, anchor='mm')
d.text((539, 282), 'buffer · CD · mash · PvP', font=fonte(14, False),
       fill=BRANCO, anchor='mm')
d.line([(640, 252), (700, 252)], fill=BRANCO, width=4)
d.polygon([(700, 252), (682, 242), (684, 262)], fill=BRANCO)
colar(img, 'PIU', 792, 392, 240, pose='idle')
d.text((792, 418), 'PIU responde igual', font=fonte(16),
       fill=BRANCO, anchor='mm')
# diagrama da zona morta
cx, cy, raio = 210, 452, 62
d.ellipse([cx - raio, cy - raio, cx + raio, cy + raio],
          fill=(20, 10, 38), outline=ROXO_CLARO, width=3)
zm = raio * 0.35
d.ellipse([cx - zm, cy - zm, cx + zm, cy + zm],
          fill=(60, 40, 90), outline=AMARELO, width=2)
for ang in (45, 135, 225, 315):
    a = math.radians(ang)
    d.line([(cx, cy), (cx + raio * math.cos(a),
                       cy + raio * math.sin(a))],
           fill=(90, 70, 130), width=2)
px, py = cx + raio * 0.72, cy + raio * 0.72
d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=AMARELO,
          outline=BRANCO, width=2)
d.text((cx + 96, cy - 22), 'dentro de 0,35: parado',
       font=fonte(15), fill=BRANCO, anchor='lm')
d.text((cx + 96, cy + 6), 'fora: direção (diagonal inclusa)',
       font=fonte(15), fill=BRANCO, anchor='lm')
d.text((cx + 96, cy + 34), 'hat do D-pad manda no analógico',
       font=fonte(15, False), fill=ROXO_CLARO, anchor='lm')
img.save(RAIZ / 'renders/292-controle-fisico-fontes-zona-morta.png')
print('renders 290-292 ok')
