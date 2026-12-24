#!/usr/bin/env python3
"""Renders-espelho 482-484 (Mobile 0.123.0, Mushi
6/6: sons/efeitos dele + convidado -- baque de
tatame/pegada de pano/falante no lugar da
quadrada do Batuta, do generico e do ciano do
raio, 14 tipos, anel de tatame tipo 10, trilha
de projecao, sem raio/avental). Sprites reais
aprovados (poses limpas) + onda simulada do PCM
+ praca. NAO sao capturas. Guardados, nao
mostrar (3/3h).
"""
import math
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468
fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, hud = ns['praca'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']
AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERMELHO = (220, 38, 38)
AREIA = (214, 188, 140)
BRANCO = (255, 255, 255)
SR = 22050
SIL = {'tauntMushi': [392, 466, 415, 494, 440, 523,
                      466, 0, 0, 0, 587, 523, 466,
                      330, 392, 440],
       'unicoMushi': [392, 466, 440, 523, 0, 330,
                      392, 440]}
GOLPE = {'palmaJudo', 'impactoJudo', 'defesaJudo',
         'projecaoJudo', 'avancoAgarrao',
         'posturaRecuo'}
BAQUE = {'impactoJudo': 0.62, 'projecaoJudo': 0.55,
         'judoLonge': 0.55, 'defesaJudo': 0.42,
         'posturaRecuo': 0.42, 'unicoMushi': 0.42,
         'palmaJudo': 0.30, 'avancoAgarrao': 0.30}
LARG = {'mushi': 0.71, 'alex': 0.69, 'piu': 0.82}


def sprite(im, quem, pose, cx, chao, altura, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height *
                      LARG.get(quem, 0.82)))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def pcm_mushi(tipo, dur):
    n = int(SR * dur)
    semente, suave, fase_a = 22222, 0.0, 0.0
    saida = []
    silabas = SIL.get(
        tipo, [330, 392, 349, 392, 330, 0, 0, 0]
        if tipo in GOLPE else
        [392, 466, 440, 523, 466, 440, 392, 440])
    passos = 16 if tipo == 'tauntMushi' else 8
    for i in range(n):
        t, u = i / SR, i / n
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * dur / passos
        freq = silabas[passo % len(silabas)]
        birra = tipo == 'tauntMushi' and 10 <= passo <= 12
        amigo = (tipo == 'tauntMushi' and passo >= 13) \
            or (tipo == 'unicoMushi' and passo >= 5)
        deslize = 1 - 0.22 * (t_passo / (dur / passos)) \
            if birra else 1 + 0.14 * (t_passo / (dur / passos)) \
            if amigo else 1 - 0.10 * (t_passo / (dur / passos))
        fase_a += freq * deslize / SR
        fala = 0.0 if freq <= 0 else math.tanh(
            1.7 * math.sin(2 * math.pi * fase_a) +
            0.8 * math.sin(2 * math.pi * fase_a * 2.76) +
            0.4 * math.sin(2 * math.pi * fase_a * 4.13)) \
            * math.exp(-t_passo * (26 if amigo else 44)) \
            * (0.36 if birra else 0.20 if tipo in GOLPE
               else 0.32)
        baque = math.sin(2 * math.pi *
                         (88 + 52 * math.exp(-t * 11)) * t) \
            * math.exp(-t * (16 if tipo in GOLPE else 9)) \
            * BAQUE.get(tipo, 0.22)
        pano = (cru - suave) * math.exp(-t_passo * 60) \
            * 0.30 if tipo in GOLPE else 0.0
        queda = (1.0 - u) ** (1.25 if tipo in
                              ('impactoJudo',
                               'defesaJudo') else 0.85)
        v = (fala + baque + pano) * min(1.0, t / 0.006) \
            * (0.40 + 0.60 * queda)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


def onda(d, pcm, x0, x1, yc, amp, cor):
    passo = max(1, len(pcm) // (x1 - x0))
    for x in range(x0, x1):
        seg = pcm[(x - x0) * passo:(x - x0 + 1) * passo]
        if seg:
            d.line([x, yc - max(seg) * amp,
                    x, yc - min(seg) * amp],
                   fill=cor, width=1)


def anel_tatame(d, cx, cy, r, cor, largura=5):
    d.arc([cx - r, cy - r * 0.55, cx + r, cy + r * 0.55],
          start=308, end=52, fill=cor, width=largura)
    r2 = r * 0.66
    d.arc([cx - r2, cy - r2 * 0.55, cx + r2,
           cy + r2 * 0.55], start=316, end=44,
          fill=AREIA, width=2)


# 482 ondas
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 190))
texto(d, 'MUSHI — SONS DELE (0.123.0)', 480, 34, 28, AMARELO)
sprite(im, 'mushi', 'taunt', 140, CHAO, 300)
for k, (pcm, rotulo, cor) in enumerate([
        (pcm_mushi('palmaJudo', 0.18),
         'palma no vazio: pegada de pano', AREIA),
        (pcm_mushi('impactoJudo', 0.34),
         'impacto: baque de tatame assentando', VERMELHO),
        (pcm_mushi('tauntMushi', 0.96),
         'taunt: bla-bla, pausa, birra e amigo', AMARELO),
        (pcm_mushi('judoLonge', 0.84),
         'JUDÔ QUE JOGA LONGE 0,84s (SDM 1,02s)',
         AREIA)]):
    yc = 118 + k * 104
    texto(d, rotulo, 600, yc - 44, 18, ROXO)
    d.line([300, yc, 900, yc], fill=(120, 100, 180), width=1)
    onda(d, pcm, 300, 900, yc, 42, cor)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '482-mushi-sons-onda.png')

# 483 luta projecao com aneis de tatame
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ MUSHI 88%', '▲ PIU 64%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PROJEÇÃO DE JUDÔ: ANÉIS DE TATAME (0.123.0)',
      480, 122, 24, AMARELO)
sprite(im, 'mushi', 'soco', 330, CHAO, 300)
sprite(im, 'piu', 'hit', 800, CHAO, 300, flip=True)
for k in range(3):
    dy = (k - 1) * 26
    d.arc([300, 300 + dy, 640, 470 + dy],
          start=200, end=335, fill=VERMELHO, width=6 - k)
    d.arc([300, 300 + dy, 640, 470 + dy],
          start=200, end=335, fill=AREIA, width=2)
for i in range(9):
    fx = 480 + (i % 3) * 80
    fy = 290 + (i // 3) * 52
    anel_tatame(d, fx, fy, 24 + (i % 3) * 8,
                AREIA if i % 4 == 2 else VERMELHO)
d.ellipse([250, CHAO - 14, 410, CHAO + 14],
          outline=VERMELHO, width=4)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([90, 494, 870, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Sem raio nem avental: vermelho da camiseta e areia',
      480, 512, 18, AMARELO)
im.save(OUT / '483-mushi-projecao-aneis-luta.png')

# 484 antes x agora
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'MUSHI 6/6: ANTES × AGORA (0.123.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=AREIA):
    d.text((110, y), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(20),
           fill=cor, anchor='rm')


linha(146, 'Antes', 'quadrada do Batuta + ciano do raio',
      AMARELO)
linha(188, 'Whiff, impacto e defesa agora',
      'palma, baque de tatame e pegada')
linha(230, 'Projeção/frente/recuo',
      'judô pesado com leitura própria')
linha(272, 'Taunt/único/entrada',
      'bla-bla, pausa, birra e amigo')
linha(314, 'Super JUDÔ QUE JOGA LONGE',
      '0,84s e SDM 1,02s próprios')
linha(356, 'Convidado/replay',
      'infere do snapshot, sem campo novo')
linha(398, 'Do Mushi ainda falta',
      'CPU do kit, desenho, vozes, aparelho', AMARELO)
texto(d, 'Só som/efeito: dano, caixa e frame data intactos',
      480, 462, 20, BRANCO)
im.save(OUT / '484-mushi-som-antes-agora.png')
print('renders 482-484 ok')
