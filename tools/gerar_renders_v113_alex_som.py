#!/usr/bin/env python3
"""Renders-espelho 452-454 (Mobile 0.113.0, Alex
4/6: sons/efeitos dele + convidado -- corte seco
no lugar do pulso generico e do laranja de fogo,
13 tipos, corte tipo 8, trilha de corte). Sprites
reais aprovados (poses limpas, sem fogo/camiseta
branca) + onda simulada do PCM + praca. NAO sao
capturas. Guardados, nao mostrar (3 img/3h).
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
AZUL = (59, 130, 246)
AZUL_CLARO = (147, 197, 253)
BRANCO = (255, 255, 255)
SR = 22050
NOTAS = {'sumicoCostas': [1.0, 1.335, 1.782, 2.0, 1.0, 0.75],
         'tauntAlex': [1.0, 1.26, 1.5, 1.782, 2.378,
                       1.782, 1.5, 2.0],
         'corteCostas': [0.5, 0.75, 1.0, 1.5, 2.0]}


def sprite(im, quem, pose, cx, chao, altura, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height * 0.82))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def pcm_corte(tipo, dur, f0=1.0, f1=1.0):
    n = int(SR * dur)
    semente, suave, fase_a, saida = 22222, 0.0, 0.0, []
    notas = NOTAS.get(tipo, [])
    for i in range(n):
        t, u = i / SR, i / n
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        mult = notas[min(len(notas) - 1,
                         int(u * len(notas)))] if notas \
            else f0 * (f1 / f0) ** u
        barriga = math.sin(math.pi * u)
        corte = (cru - suave) * barriga * \
            (0.62 if tipo == 'corte' else 0.42)
        fase_a += (220.0 * 3.4 * mult +
                   320.0 * barriga) / SR
        fio = math.sin(2 * math.pi * fase_a) * \
            (0.06 if tipo in ('corte', 'impactoCorte')
             else 0.13) * (0.35 + 0.65 * barriga)
        estalo = cru * math.exp(-t * 68.0) * 0.40 \
            if tipo == 'impactoCorte' else 0.0
        reverso = suave * 0.55 * u ** 1.6 * \
            (1.0 if u < 0.72 else 0.25) \
            if tipo in ('sumicoCostas', 'sumicoRecuo') \
            else 0.0
        extra = corte + fio + estalo + reverso
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoCorte' else 0.85)
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda)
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


def risco(d, cx, cy, comp, ang_graus, cor):
    ang = math.radians(ang_graus)
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    ponta = (cx + ux * comp, cy + uy * comp)
    base = (cx - ux * comp * 0.7, cy - uy * comp * 0.7)
    lado1 = (cx + px * 3, cy + py * 3)
    lado2 = (cx - px * 3, cy - py * 3)
    d.polygon([ponta, lado1, base, lado2], fill=cor)
    d.line([base, ponta], fill=BRANCO, width=2)


# 452 ondas
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 190))
texto(d, 'ALEX — SONS DELE (0.113.0)', 480, 34, 28, AMARELO)
sprite(im, 'alex', 'soco2', 140, CHAO, 300)
for k, (pcm, rotulo, cor) in enumerate([
        (pcm_corte('corte', 0.15, 3.0, 1.1),
         'corte no vazio: seco e preciso', AZUL_CLARO),
        (pcm_corte('impactoCorte', 0.29, 1.5, 0.42),
         'impacto: estalo de corte', AZUL),
        (pcm_corte('sumicoCostas', 0.60),
         'sumiço: whoosh reverso pelas costas',
         AZUL_CLARO),
        (pcm_corte('corteCostas', 0.80),
         'CORTE PELAS COSTAS 0,80s (SDM 0,98s)',
         AMARELO)]):
    yc = 118 + k * 104
    texto(d, rotulo, 600, yc - 44, 18, ROXO)
    d.line([300, yc, 900, yc], fill=(120, 100, 180), width=1)
    onda(d, pcm, 300, 900, yc, 42, cor)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '452-alex-sons-onda.png')

# 453 luta avanco baixo com cortes
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ ALEX 88%', '▲ NUSCAS 76%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'AVANÇO BAIXO: CORTES SECOS (0.113.0)',
      480, 122, 24, AMARELO)
sprite(im, 'alex', 'agachar2', 330, CHAO, 300)
sprite(im, 'nuscas', 'bloquear', 800, CHAO, 300, flip=True)
for k in range(3):
    dy = (k - 1) * 26
    d.arc([300, 330 + dy, 640, 470 + dy],
          start=200, end=335, fill=AZUL, width=6 - k)
    d.arc([300, 330 + dy, 640, 470 + dy],
          start=200, end=335, fill=AZUL_CLARO, width=2)
for i in range(9):
    fx = 470 + (i % 3) * 70
    fy = 300 + (i // 3) * 46
    risco(d, fx, fy, 30, -28 + i * 4,
          AZUL if i % 2 == 0 else AZUL_CLARO)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([90, 494, 870, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Sem punho de fogo: corte azul da bandana',
      480, 512, 18, AMARELO)
im.save(OUT / '453-alex-avanco-cortes-luta.png')

# 454 antes x agora
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'ALEX 4/6: ANTES × AGORA (0.113.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=AZUL_CLARO):
    d.text((110, y), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(20),
           fill=cor, anchor='rm')


linha(146, 'Antes', 'pulso genérico + laranja de fogo',
      AMARELO)
linha(188, 'Whiff e impacto agora',
      'corte seco + impacto de corte dele')
linha(230, 'Especial/frente/recuo',
      'avanço/sumiço com leitura própria')
linha(272, 'Taunt/entrada/vitória/seleção/MAX',
      'drama de poser dele')
linha(314, 'Super CORTE PELAS COSTAS',
      '0,80s e SDM 0,98s próprios')
linha(356, 'Convidado/replay',
      'infere do snapshot, sem campo novo')
linha(398, 'Do Alex ainda falta',
      'CPU do kit, desenho, vozes, aparelho', AMARELO)
texto(d, 'Só som/efeito: dano, caixa e frame data intactos',
      480, 462, 20, BRANCO)
im.save(OUT / '454-alex-som-antes-agora.png')
print('renders 452-454 ok')
