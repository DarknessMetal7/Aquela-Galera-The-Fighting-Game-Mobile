#!/usr/bin/env python3
"""Renders-espelho 332-334 (Mobile 0.72.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): tabela canonica do SUPER com o elenco,
travessia do Arcade (Darkness penultimo -> Assombrado
chefao -> final/pontuacoes) e a guarda nova do replay
carregado em segundo plano. Nao e captura do aparelho.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERMELHO = (255, 90, 70)
VERDE = (134, 239, 172); FUNDO = (22, 16, 36, 255)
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


def sprite(pers, pose, altura, espelhar=False, sombra=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    if sombra:
        alfa = im.getchannel('A')
        preta = Image.new('RGBA', im.size, (8, 4, 16, 255))
        preta.putalpha(alfa)
        im = preta
    return im


def por(im, spr, cx, chao_y):
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(chao_y - spr.height)))


def painel(d, x0, y0, x1, y1, cor=BORDA):
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=PAINEL,
                        outline=cor, width=3)


# 332: tabela canonica do SUPER com o elenco
im, d = base('SUPER CANÔNICO — OS 6 NOMES OFICIAIS',
             'baixo, baixo-frente, frente ×2 + ESPECIAL · '
             'custo 70 · congelada 30f · SDM vida ≤25% (+35%)')
elenco = [
    ('guigo', 'especial', 'DARKNESS', 'GARRAS DO ECLIPSE',
     '24,34 · SDM 32,85'),
    ('rodolpho', 'especial', 'BATUTA', 'ONDA SÍSMICA GIGANTE',
     '24,00 · SDM 32,40'),
    ('nuscas', 'especial', 'NUSCAS', 'GIRO SAMAMBAIA TOTAL',
     '22,06 · SDM 29,79'),
    ('piu', 'especial', 'PIU', 'BEAT FINAL DA TURMA',
     '22,98 · SDM 31,03'),
    ('mushi', 'soco', 'MUSHI', 'JUDÔ QUE JOGA LONGE',
     '25,00 · SDM 33,75'),
    ('alex', 'especial', 'ALEX', 'CORTE PELAS COSTAS',
     '23,50 · SDM 31,73'),
]
for i, (pers, pose, quem, nome, dano) in enumerate(elenco):
    cx = 130 + i * 205
    painel(d, cx - 96, 128, cx + 96, 640)
    por(im, sprite(pers, pose, 300), cx, 470)
    d.text((cx, 492), quem, font=fonte(21), fill=BRANCO,
           anchor='ma')
    # nome em 2 linhas se preciso
    palavras = nome.split()
    meio = (len(palavras) + 1) // 2
    d.text((cx, 522), ' '.join(palavras[:meio]),
           font=fonte(17), fill=AMARELO, anchor='ma')
    d.text((cx, 546), ' '.join(palavras[meio:]),
           font=fonte(17), fill=AMARELO, anchor='ma')
    d.text((cx, 582), dano, font=fonte(16, False),
           fill=(216, 180, 254), anchor='ma')
im.save(REND / '332-super-canonico-tabela.png')

# 333: travessia do Arcade (penultimo -> chefao -> final)
im, d = base('TRAVESSIA DO ARCADE — INÍCIO, MEIO E FIM',
             'menu → formato → seleção → escada → '
             'cutscene final → pontuações, sem softlock')
etapas = [
    ('rodolpho', 'idle2', 'ESCADA', 'amigos sem repetir', False),
    ('guigo', 'especial', 'PENÚLTIMA', 'DARKNESS!', False),
    ('guigo', 'idle', 'CHEFÃO', 'ASSOMBRADO', True),
    ('mushi', 'vitoria', 'FINAL', 'cutscene + ending', False),
]
for i, (pers, pose, rotulo, sub, sombra) in enumerate(etapas):
    cx = 180 + i * 305
    painel(d, cx - 140, 150, cx + 140, 600,
           cor=VERMELHO if sombra else BORDA)
    por(im, sprite(pers, pose, 320, sombra=sombra), cx, 500)
    if sombra:  # olhos vermelhos do Assombrado
        d.ellipse([cx - 26, 252, cx - 8, 268], fill=(255, 60, 60))
        d.ellipse([cx + 8, 252, cx + 26, 268], fill=(255, 60, 60))
    d.text((cx, 522), rotulo, font=fonte(24),
           fill=VERMELHO if sombra else AMARELO, anchor='ma')
    d.text((cx, 554), sub, font=fonte(19, False),
           fill=BRANCO, anchor='ma')
    if i < 3:
        d.text((cx + 152, 360), '›', font=fonte(64),
               fill=ROXO, anchor='mm')
d.text((640, 632), 'derrota/empate = continua na mesma etapa · '
       'pontos sem farm · 1v1 · 2v2 · 3v3',
       font=fonte(21), fill=VERDE, anchor='ma')
im.save(REND / '333-travessia-arcade-fluxo.png')

# 334: guarda do replay carregado em segundo plano
im, d = base('REPLAY SEM SEQUESTRAR A TELA',
             'carregou em segundo plano? só toca se você '
             'ainda estiver no menu')
painel(d, 70, 140, 610, 620)
d.text((340, 168), 'ANTES (bug)', font=fonte(26),
       fill=VERMELHO, anchor='ma')
por(im, sprite('piu', 'hit', 280), 250, 520)
linhas = ['saiu do menu no meio', 'da validação...',
          'replay sequestrava a luta', 'e o attract vazava:',
          'pontos e campeão zerados']
for i, linha in enumerate(linhas):
    d.text((430, 250 + i * 44), linha, font=fonte(21, False),
           fill=BRANCO, anchor='ma')
painel(d, 670, 140, 1210, 620, cor=VERDE)
d.text((940, 168), 'AGORA (0.72.0)', font=fonte(26),
       fill=VERDE, anchor='ma')
por(im, sprite('piu', 'vitoria', 280), 830, 520)
linhas = ['só auto-inicia no MENU,', 'sem attract e sem',
          'replay ativo; senão a', 'espera é descartada e',
          'o replay segue no menu']
for i, linha in enumerate(linhas):
    d.text((1030, 250 + i * 44), linha, font=fonte(21, False),
           fill=BRANCO, anchor='ma')
im.save(REND / '334-replay-guarda-menu.png')
print('renders 332-334 gerados')
