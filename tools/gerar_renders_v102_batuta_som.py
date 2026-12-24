#!/usr/bin/env python3
"""Renders-espelho 419-421 (Mobile 0.102.0, Batuta
2/6: sons dele -- pesado/impacto sismico, disparo
do Punho/onda, agarrao/ombrada, taunt/unico
longos, entrada/vitoria/selecao/MAX com
assinatura). Sprites reais aprovados + forma de
onda simulada do PCM (espelho das formulas do
MainActivity.kt) + praca. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3/3h).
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
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
LARANJA = (249, 115, 22)
BRANCO = (255, 255, 255)
SR = 22050


def sprite(im, quem, pose, cx, chao, altura, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height * 0.82))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def pcm_sismico(tipo, dur):
    grave = {'ondaGigante': 34.0,
             'impactoPesado': 46.0}.get(tipo, 52.0)
    n = int(SR * dur)
    semente, suave, saida = 22222, 0.0, []
    for i in range(n):
        t, u = i / SR, i / n
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        tremor = math.sin(2 * math.pi *
                          (grave + 38.0 *
                           math.exp(-t * 9.0)) * t) * \
            math.exp(-t * (14.0 if tipo == 'pesado'
                           else 8.0))
        terra = suave * math.sin(math.pi * u) * (
            0.55 if tipo in ('pesado', 'ombradaBatuta')
            else 0.38)
        estalo = cru * math.exp(-t * 70.0) * 0.45 \
            if tipo in ('impactoPesado',
                        'agarraoBatuta') else 0.0
        extra = tremor * (0.34 if tipo == 'pesado'
                          else 0.58) + terra + estalo
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoPesado' else 0.85)
        barriga = math.sin(math.pi * u) if tipo in (
            'pesado', 'ombradaBatuta') else 1.0
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * queda) * barriga
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


def pcm_riff(dur, gutural=True):
    base, n = 73.4, int(SR * dur)
    riff_notas = [1.0, 1.0, 1.189, 1.0,
                  0.89, 1.0, 1.335, 1.189]
    passos, passo_dur = 8, dur / 8
    fase, fase_g, semente, suave, saida = \
        0.0, 0.0, 22222, 0.0, []
    for i in range(n):
        t, u = i / SR, i / n
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        fase += base * 2.0 * riff_notas[passo] / SR
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        riff = math.tanh(
            3.0 * math.sin(2 * math.pi * fase) +
            1.5 * math.sin(2 * math.pi * fase * 2.0)) \
            * math.exp(-t_passo * 42.0)
        bumbo = math.sin(2 * math.pi *
                         (52.0 + 68.0 *
                          math.exp(-t_passo * 42.0)) *
                         t_passo) * \
            math.exp(-t_passo * 30.0) \
            if passo % 2 == 0 else 0.0
        caixa = cru * math.exp(-t_passo * 48.0) \
            if passo % 4 == 2 else 0.0
        gut = 0.0
        if gutural:
            fase_g += base * (1.18 - 0.48 * u) / SR
            gut = math.tanh(
                2.4 * math.sin(2 * math.pi * fase_g) +
                1.1 * math.sin(2 * math.pi *
                               fase_g * 3.02)) * \
                (0.62 + 0.38 * math.sin(
                    2 * math.pi * 27.0 * t)) * \
                math.sin(math.pi * u) * 0.52
        extra = riff * 0.58 + bumbo * 0.46 + \
            caixa * 0.34 + gut
        v = extra * min(1.0, t / 0.006) * \
            (0.40 + 0.60 * (1.0 - u) ** 0.85)
        saida.append(0.82 * math.tanh(v / 0.82))
    return saida


def onda(d, pcm, x0, x1, yc, amp, cor):
    passo = max(1, len(pcm) // (x1 - x0))
    for x in range(x0, x1):
        seg = pcm[(x - x0) * passo:(x - x0 + 1) * passo]
        if not seg:
            continue
        lo, hi = min(seg), max(seg)
        d.line([x, yc - hi * amp, x, yc - lo * amp],
               fill=cor, width=1)


# 419 formas de onda: pesado / impacto / onda / taunt
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 190))
texto(d, 'BATUTA — SONS DELE (0.102.0)',
      480, 34, 28, AMARELO)
sprite(im, 'rodolpho', 'taunt2', 140, CHAO, 300)
for k, (pcm, rotulo, cor) in enumerate([
        (pcm_sismico('pesado', 0.24),
         'pesado no vazio: whoosh grave de tank', AZUL),
        (pcm_sismico('impactoPesado', 0.36),
         'impacto: tremor de terra + estalo seco',
         LARANJA),
        (pcm_sismico('ondaGigante', 0.55),
         'onda gigante no disparo: tremor mais grave',
         LARANJA),
        (pcm_riff(0.78),
         'taunt 0,78s: riff + bateria + gutural',
         AMARELO)]):
    yc = 118 + k * 104
    texto(d, rotulo, 600, yc - 44, 18, ROXO)
    d.line([300, yc, 900, yc], fill=(120, 100, 180),
           width=1)
    onda(d, pcm, 300, 900, yc, 42, cor)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '419-batuta-sons-onda.png')

# 420 luta: disparo do Punho Sismico tremendo a terra
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ BATUTA 88%', '▲ DARKNESS 76%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PUNHO SÍSMICO: CARGA ≠ DISPARO (0.102.0)',
      480, 122, 24, AMARELO)
sprite(im, 'rodolpho', 'especial2', 240, CHAO, 300)
sprite(im, 'guigo', 'bloquear', 810, CHAO, 300,
       flip=True)
for k in range(3):
    r = 58 + k * 34
    d.arc([600 - r, 292 - r, 600 + r, 292 + r],
          start=-48, end=48, fill=LARANJA, width=6)
d.ellipse([560, 252, 640, 332], fill=(249, 115, 22, 200),
          outline=AMARELO, width=4)
for x in range(180, 820, 46):
    d.line([x, CHAO + 10, x + 24, CHAO + 22],
           fill=LARANJA, width=4)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([90, 494, 870, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Disparo treme a terra; agarrão e ombrada '
         'soam diferente', 480, 512, 18, AMARELO)
im.save(OUT / '420-batuta-punho-disparo-luta.png')

# 421 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'BATUTA 2/6: ANTES × AGORA (0.102.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(20),
           fill=cor, anchor='rm')


linha(146, 'Assinatura antes',
      'só especial/único/taunt/dash/super', AMARELO)
linha(188, 'Whiff e impacto agora',
      'pesado + tremor sísmico dele')
linha(230, 'Punho/onda, agarrão, ombrada',
      'cada disparo com leitura própria')
linha(272, 'Taunt/único',
      '0,78s/0,72s (antes 0,48/0,55)')
linha(314, 'Entrada/vitória/seleção/MAX',
      'riff + gutural dele')
linha(356, 'Assombrado e os outros',
      'intactos (só o Batuta)', AZUL)
linha(398, 'Do Batuta ainda faltam',
      'desenho novo, vozes, aparelho', AMARELO)
texto(d, 'Só som: dano, caixa e frame data intactos',
      480, 462, 20, BRANCO)
im.save(OUT / '421-batuta-som-antes-agora.png')
print('renders 419-421 ok')
