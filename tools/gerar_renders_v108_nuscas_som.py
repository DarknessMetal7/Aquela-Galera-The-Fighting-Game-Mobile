#!/usr/bin/env python3
"""Renders-espelho 437-439 (Mobile 0.108.0, Nuscas
3/6: sons/efeitos dele -- giro/folha no lugar do
glitch, 13 tipos, folha girando tipo 7, trilha de
samambaia). Sprites reais aprovados (poses limpas,
sem janela) + onda simulada do PCM + praca. NAO
sao capturas. Guardados, nao mostrar (3 img/3h).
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
VERDE2 = (34, 197, 94)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)
SR = 22050
NOTAS = {'giroMudaLado': [1.0, 1.335, 1.782, 1.335, 2.0, 1.5],
         'tauntNuscas': [1.335, 1.782, 1.335, 1.0, 1.5],
         'giroSamambaiaTotal': [0.5, 0.75, 1.0, 1.5, 2.0]}


def sprite(im, quem, pose, cx, chao, altura, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height * 0.82))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def pcm_giro(tipo, dur, f0=1.0, f1=1.0):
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
        passo = min(7, int(u * 8))
        t_passo = t - passo * dur / 8
        barriga = math.sin(math.pi * u)
        whoosh = suave * 0.55 * barriga
        farfalhar = (cru - suave) * \
            math.exp(-t_passo * 55.0) * \
            (0.20 + 0.30 * barriga)
        fase_a += (261.6 * 2.2 * mult +
                   260.0 * barriga) / SR
        assobio = math.sin(2 * math.pi * fase_a) * \
            (0.05 if tipo in ('giro', 'impactoGiro')
             else 0.14) * (0.35 + 0.65 * barriga)
        estalo = cru * math.exp(-t * 60.0) * 0.35 \
            if tipo == 'impactoGiro' else 0.0
        extra = whoosh + farfalhar + assobio + estalo
        queda = (1.0 - u) ** (1.25 if tipo ==
                              'impactoGiro' else 0.85)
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


def folha(d, cx, cy, comp, ang_graus, cor):
    ang = math.radians(ang_graus)
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    ponta = (cx + ux * comp, cy + uy * comp)
    base = (cx - ux * comp, cy - uy * comp)
    lado1 = (cx + px * comp * 0.42, cy + py * comp * 0.42)
    lado2 = (cx - px * comp * 0.42, cy - py * comp * 0.42)
    d.polygon([ponta, lado1, base, lado2], fill=cor)
    d.line([base, ponta], fill=(220, 252, 231), width=2)


# 437 ondas
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 190))
texto(d, 'NUSCAS — SONS DELE (0.108.0)', 480, 34, 28, AMARELO)
sprite(im, 'nuscas', 'taunt2', 140, CHAO, 300)
for k, (pcm, rotulo, cor) in enumerate([
        (pcm_giro('giro', 0.20, 2.2, 0.9),
         'giro no vazio: whoosh giratório + folha', VERDE),
        (pcm_giro('impactoGiro', 0.32, 1.35, 0.38),
         'impacto: farfalhar + estalo de folha', VERDE2),
        (pcm_giro('giroEspecial', 0.42, 1.2, 2.8),
         'giro especial: assobio subindo contínuo', AZUL),
        (pcm_giro('giroSamambaiaTotal', 0.78),
         'GIRO SAMAMBAIA TOTAL 0,78s (SDM 0,96s)',
         AMARELO)]):
    yc = 118 + k * 104
    texto(d, rotulo, 600, yc - 44, 18, ROXO)
    d.line([300, yc, 900, yc], fill=(120, 100, 180), width=1)
    onda(d, pcm, 300, 900, yc, 42, cor)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '437-nuscas-sons-onda.png')

# 438 luta giro especial com folhas
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ NUSCAS 88%', '▲ PIU 76%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'GIRO ESPECIAL: FOLHAS GIRANDO (0.108.0)',
      480, 122, 24, AMARELO)
sprite(im, 'nuscas', 'chute', 330, CHAO, 300)
sprite(im, 'piu', 'bloquear', 800, CHAO, 300, flip=True)
for k in range(3):
    r = 70 + k * 36
    d.arc([380 - r, 300 - r, 380 + r, 300 + r],
          start=-72, end=72, fill=VERDE2, width=7 - k)
for i in range(9):
    ang = -70 + i * 18
    r = 150 + (i % 3) * 28
    fx = 380 + math.cos(math.radians(ang)) * r
    fy = 300 + math.sin(math.radians(ang)) * r
    folha(d, fx, fy, 20, ang + 70 + i * 40,
          VERDE if i % 2 == 0 else VERDE2)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([90, 494, 870, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Sem janela de erro: samambaia, vento e giro',
      480, 512, 18, AMARELO)
im.save(OUT / '438-nuscas-giro-folhas-luta.png')

# 439 antes x agora
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'NUSCAS 3/6: ANTES × AGORA (0.108.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(20),
           fill=cor, anchor='rm')


linha(146, 'Antes', 'pulso do Alex + assobio em degrau',
      AMARELO)
linha(188, 'Whiff e impacto agora',
      'giro + impacto de folha dele')
linha(230, 'Especial/frente/recuo/único',
      'cada giro com leitura própria')
linha(272, 'Taunt/entrada/vitória/seleção/MAX',
      'assinatura samambaia dele')
linha(314, 'Super GIRO SAMAMBAIA TOTAL',
      '0,78s e SDM 0,96s próprios')
linha(356, 'Assombrado e os outros',
      'intactos (só o Nuscas)', AZUL)
linha(398, 'Do Nuscas ainda faltam',
      'CPU do kit, desenho, vozes, aparelho', AMARELO)
texto(d, 'Só som/efeito: dano, caixa e frame data intactos',
      480, 462, 20, BRANCO)
im.save(OUT / '439-nuscas-som-antes-agora.png')
print('renders 437-439 ok')
