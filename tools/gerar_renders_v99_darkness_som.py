#!/usr/bin/env python3
"""Renders-espelho 410-412 (Mobile 0.99.0, Darkness
1/6: som de assinatura dele + rasgo no vazio).
Sprites reais aprovados + forma de onda simulada
do PCM da assinatura (espelho das formulas do
MainActivity.kt) + praca. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3/3h)."""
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


def pcm_assinatura(tipo, dur):
    base, n = 110.0, int(SR * dur)
    degraus = [1.0, 0.89, 0.75, 0.67, 0.75, 0.63, 0.5, 0.5]
    passos = 4 if tipo == 'dash' else 8
    passo_dur = dur / passos
    fase, semente, suave, saida = 0.0, 22222, 0.0, []
    for i in range(n):
        t, u = i / SR, i / n
        passo = min(passos - 1, int(u * passos))
        t_passo = t - passo * passo_dur
        fase += base * 2.0 * degraus[passo % 8] / SR
        semente = (semente * 1103515245 + 12345) & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        acorde = math.tanh(
            2.6 * math.sin(2 * math.pi * fase) +
            1.4 * math.sin(2 * math.pi * fase * 1.5) +
            0.8 * math.sin(2 * math.pi * fase * 2.02)) \
            * math.exp(-t_passo * 18.0)
        rasgo = (cru - suave) * math.sin(math.pi * u) * 0.42
        sino = math.sin(2 * math.pi * base * 8.0 * t) \
            * math.exp(-t * 7.0) * 0.16 \
            if tipo in ('taunt', 'unico') else 0.0
        v = (acorde * 0.52 + rasgo + sino) \
            * min(1.0, t / 0.006) \
            * (0.40 + 0.60 * (1.0 - u) ** 0.85)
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


# 410 forma de onda da assinatura + taunt dele
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 150))
texto(d, 'DARKNESS — SOM DE ASSINATURA DELE (0.99.0)',
      480, 34, 28, AMARELO)
sprite(im, 'guigo', 'taunt2', 150, CHAO, 300)
for k, (tipo, dur, rotulo) in enumerate([
        ('taunt', 0.72, 'taunt: acorde menor + rasgo + sino de lua'),
        ('especial', 0.48, 'especial/garras: acorde descendo + rasgo'),
        ('super', 0.72, 'super: assinatura sobre o acorde do desespero')]):
    yc = 140 + k * 130
    texto(d, rotulo, 590, yc - 52, 19, ROXO)
    d.line([300, yc, 880, yc], fill=(120, 100, 180), width=1)
    onda(d, pcm_assinatura(tipo, dur), 300, 880, yc, 55,
         AMARELO if k == 0 else AZUL)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '410-darkness-assinatura-onda.png')

# 411 luta: rasgo no vazio com som de garra
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 82%', '■ BATUTA 64%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'RASGO NO VAZIO SOA GARRA, NÃO SOCO (0.99.0)',
      480, 122, 24, AMARELO)
sprite(im, 'guigo', 'soco2', 300, CHAO, 300)
sprite(im, 'guigo', 'soco', 430, CHAO, 310)
sprite(im, 'rodolpho', 'bloquear', 800, CHAO, 300, flip=True)
for k in range(3):
    d.arc([430, 210 + k * 26, 640, 330 + k * 26],
          start=-40, end=40, fill=ROXO, width=5)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'GARRA e CHUTE dele: raspada aguda de 0,16s',
      480, 512, 19, AMARELO)
im.save(OUT / '411-darkness-rasgo-vazio-luta.png')

# 412 antes x agora
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'DARKNESS 1/6: ANTES × AGORA (0.99.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Assinatura dele antes',
      'único sem: tom genérico', AMARELO)
linha(192, 'Agora', 'acorde menor + rasgo de garra')
linha(236, 'Taunt/único', 'sino de lua por cima')
linha(280, 'Whiff GARRA/CHUTE', 'som "garra" de 0,16s')
linha(324, 'Voz', 'nenhuma imitada (só síntese)', AZUL)
linha(368, 'Assombrado e os outros',
      'intactos (só o Darkness)', AZUL)
texto(d, '1584 subquadros em 104 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '412-darkness-som-antes-agora.png')
print('renders 410-412 ok')
