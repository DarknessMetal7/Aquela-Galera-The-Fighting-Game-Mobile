#!/usr/bin/env python3
"""Renders-espelho 347-349 (Mobile 0.77.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): limpeza SOCD -- direcoes opostas se
anulam, fim do walk-block, diagonal intacta, fontes
e bordas sem farm. Nao e captura do aparelho.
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
    d.text((40, 74), sub, font=fonte(21, False),
           fill=CINZA)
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


def chao(d, y=620):
    d.rectangle([0, y, 1280, 720], fill=(30, 22, 48, 255))
    d.line([(0, y), (1280, y)], fill=BORDA, width=3)


def seta(d, x, y, dx, cor, rotulo):
    d.line([(x, y), (x + dx, y)], fill=cor, width=7)
    ponta = x + dx
    sinal = 1 if dx > 0 else -1
    d.polygon([(ponta, y), (ponta - sinal * 22, y - 13),
               (ponta - sinal * 22, y + 13)], fill=cor)
    d.text((x + dx / 2, y - 42), rotulo, font=fonte(20),
           fill=cor, anchor='ma')


def cruz(d, cx, cy, ativas, rotulo, cor_rotulo=BRANCO):
    """Direcional: ativas = conjunto limpo aceso."""
    r = 34
    for nome, (ox, oy), glifo in (
            ('cima', (0, -r), '▲'), ('baixo', (0, r), '▼'),
            ('esq', (-r, 0), '◀'), ('dir', (r, 0), '▶')):
        aceso = nome in ativas
        d.rounded_rectangle(
            [cx + ox - 26, cy + oy - 26,
             cx + ox + 26, cy + oy + 26], 8,
            fill=(124, 58, 237) if aceso else (38, 30, 62),
            outline=AMARELO if aceso else (90, 75, 140),
            width=3)
        d.text((cx + ox, cy + oy - 13), glifo,
               font=fonte(22),
               fill=BRANCO if aceso else (130, 120, 165),
               anchor='ma')
    d.text((cx, cy + 78), rotulo, font=fonte(19),
           fill=cor_rotulo, anchor='ma')


# 347: walk-block antes/depois
im, d = base('DIREÇÕES OPOSTAS SE ANULAM (SOCD)',
             '◀+▶ ou ▲+▼ ao mesmo tempo = neutro no eixo · '
             'padrão de torneio · diagonal normal intacta')
chao(d)
d.line([(640, 130), (640, 620)], fill=(70, 55, 110), width=3)
por(im, sprite('guigo', 'andar', 330), 250, 625)
por(im, sprite('alex', 'idle2', 330, espelhar=True),
    500, 625)
seta(d, 245, 205, -105, VERMELHO, '◀')
seta(d, 295, 205, 105, VERMELHO, '▶')
d.text((320, 140), 'ANTES: ANDAVA + DEFENDIA',
       font=fonte(24), fill=VERMELHO, anchor='ma')
d.text((320, 585), 'prioridade fixa da esquerda',
       font=fonte(19, False), fill=CINZA, anchor='ma')
por(im, sprite('guigo', 'idle2', 330), 800, 625)
por(im, sprite('alex', 'idle2', 330, espelhar=True),
    1060, 625)
seta(d, 885, 205, -95, VERDE, '◀')
seta(d, 935, 205, 95, VERDE, '▶')
d.text((960, 140), 'AGORA: NEUTRO, SEM DEFENDER',
       font=fonte(24), fill=VERDE, anchor='ma')
d.text((960, 585), 'soltou um lado, o outro volta na hora',
       font=fonte(19, False), fill=CINZA, anchor='ma')
im.save(REND / '347-socd-walk-block-antes-depois.png')

# 348: tabela dos eixos + diagonal
im, d = base('SOCD — TABELA DOS EIXOS',
             'opostos se anulam · eixo livre continua valendo · '
             'baixo+trás defende agachado igual a antes')
casos = [
    ({'esq', 'dir'}, '◀+▶', 'NEUTRO', VERMELHO),
    ({'cima', 'baixo'}, '▲+▼', 'NEUTRO', VERMELHO),
    ({'esq', 'baixo'}, '◀+▼ diag.', 'DEF. AGACH.',
     VERDE),
    ({'dir', 'cima'}, '▶+▲ diag.', 'PULO FRENTE',
     VERDE),
    ({'esq', 'dir', 'baixo'}, '◀+▶+▼', 'SÓ ▼ AGACHA',
     AMARELO),
    ({'esq', 'dir', 'cima', 'baixo'}, '◀+▶+▲+▼',
     'NEUTRO TOTAL', VERMELHO),
]
for i, (bruto, rotulo, resultado, cor) in enumerate(casos):
    cx = 222 + (i % 3) * 418
    cy = 255 + (i // 3) * 245
    painel(d, cx - 202, cy - 105, cx + 202, cy + 105)
    limpo = set(bruto)
    if 'esq' in bruto and 'dir' in bruto:
        limpo -= {'esq', 'dir'}
    if 'cima' in bruto and 'baixo' in bruto:
        limpo -= {'cima', 'baixo'}
    cruz(d, cx - 112, cy - 18, limpo, '')
    d.text((cx + 18, cy - 62), rotulo, font=fonte(21),
           fill=BRANCO)
    d.text((cx + 18, cy - 22), '→ ' + resultado,
           font=fonte(17), fill=cor)
    d.text((cx + 18, cy + 18),
           'bruto: ' + (' '.join(sorted(bruto)) if len(bruto) <= 2 else f'{len(bruto)} direções'),
           font=fonte(17, False), fill=CINZA)
im.save(REND / '348-socd-tabela-eixos.png')

# 349: fontes + bordas sem farm
im, d = base('SOCD — TODAS AS FONTES, SEM FARM',
             'dedo + tecla + analógico · PvP antigo · sequência '
             'antiga do boneco · bordas pela direção bruta')
por(im, sprite('piu', 'idle2', 300), 215, 640)
por(im, sprite('nuscas', 'idle2', 300, espelhar=True),
    1065, 640)
linhas = [
    ('FONTES UNIDAS', 'dois dedos, teclado, gamepad/hat: '
     'a união limpa é uma só', VERDE),
    ('PvP', 'bits já saem limpos; host limpa amigo de '
     'versão antiga', VERDE),
    ('BONECO', 'sequência antiga oposta reproduz neutro; '
     'gravação nova nem salva oposto', VERDE),
    ('DASH / PULO / HOP', 'apertar o oposto não cria; '
     'soltar o oposto não re-dispara', AMARELO),
    ('MASH DA TONTURA', '1 por aperto novo, igual antes '
     '— sem contar a soltura', AMARELO),
    ('DEFESA PERFEITA', 'idade pelo trás bruto: oposto '
     'não renova a janela de 6f', AMARELO),
    ('ESPECIAL / SUPER', 'cima+baixo e frente+trás viram '
     'especial normal; comando espera', ROXO),
]
painel(d, 370, 135, 910, 645)
for i, (titulo, texto, cor) in enumerate(linhas):
    y = 158 + i * 69
    d.text((395, y), titulo, font=fonte(20), fill=cor)
    # quebra simples em 2 linhas
    palavras = texto.split()
    l1 = ''
    while palavras and len(l1 + palavras[0]) < 44:
        l1 += palavras.pop(0) + ' '
    d.text((395, y + 27), l1.strip(),
           font=fonte(17, False), fill=CINZA)
    if palavras:
        d.text((395, y + 48), ' '.join(palavras),
               font=fonte(17, False), fill=CINZA)
im.save(REND / '349-socd-fontes-bordas.png')
print('renders 347-349 gerados')
