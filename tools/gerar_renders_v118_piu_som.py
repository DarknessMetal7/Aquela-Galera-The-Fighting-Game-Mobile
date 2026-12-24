#!/usr/bin/env python3
"""Renders-espelho 467-469 (Mobile 0.118.0, Piu
5/6: sons/efeitos dele + convidado -- beat/rima/
quack no lugar do pato puro e do generico, 13
tipos, anel de bounce tipo 9, trilha de bounce,
sem teclado/nota solta). Sprites reais aprovados
(poses limpas) + onda simulada do PCM + praca.
NAO sao capturas. Guardados, nao mostrar (3/3h).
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
AZUL = (56, 189, 248)
AZUL_CLARO = (219, 234, 254)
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


def pcm_piu(tipo, dur):
    n = int(SR * dur)
    semente, suave, fase_a, fase_g = 22222, 0.0, 0.0, 0.0
    saida = []
    rima = [523.3, 587.3, 659.3, 587.3, 784.0, 659.3,
            587.3, 523.3]
    forca_beat = {'rodadoPiu': 0.35,
                  'impactoRodado': 0.50}.get(tipo, 1.0)
    for i in range(n):
        t, u = i / SR, i / n
        semente = (semente * 1103515245 + 12345) \
            & 0x7fffffff
        cru = semente / 1073741824.0 - 1.0
        suave += (cru - suave) * 0.22
        passo = min(7, int(u * 8))
        t_passo = t - passo * dur / 8
        bumbo = math.sin(2 * math.pi *
                         (48 + 104 * math.exp(
                             -t_passo * 38)) * t_passo) \
            * math.exp(-t_passo * 22) \
            if passo in (0, 3, 6) else 0.0
        caixa = (cru * 0.8 + suave * 0.5) * \
            math.exp(-t_passo * 40) \
            if passo in (2, 6) else 0.0
        chimbal = (cru - suave) * math.exp(-t_passo * 95)
        baixo = math.sin(2 * math.pi * 55 * t) * \
            math.exp(-t_passo * 14) * 0.42 \
            if passo in (0, 3) else 0.0
        rima_v = 0.0
        if tipo not in ('rodadoPiu', 'impactoRodado'):
            fase_a += rima[passo] / SR
            rima_v = (math.sin(2 * math.pi * fase_a) +
                      0.42 * math.sin(
                          4 * math.pi * fase_a)) * \
                math.exp(-t_passo * 30) * 0.34
        rodado = 0.0
        if tipo in ('rodadoPiu', 'impactoRodado'):
            rodado = suave * math.sin(math.pi * u) * 0.50
            if tipo == 'impactoRodado':
                rodado += cru * math.exp(-t * 62) * 0.40
        quack = 0.0
        if tipo in ('tauntPiu', 'unicoPiu') and u >= 0.72:
            local_q = (u - 0.72) / 0.28
            tq = local_q * 2 if local_q < 0.5 \
                else (local_q - 0.5) * 2
            env_q = math.sin(math.pi * tq) ** 0.7
            fase_g += (540 - 260 * tq) / SR
            quack = math.tanh(
                1.9 * math.sin(2 * math.pi * fase_g) +
                0.95 * math.sin(
                    2 * math.pi * fase_g * 2.76)) \
                * env_q * 0.72
        extra = (bumbo * 0.58 + caixa * 0.36 +
                 chimbal * (0.22 if passo % 2 else 0.12) +
                 baixo + rima_v) * forca_beat + \
            rodado + quack
        queda = (1.0 - u) ** 0.85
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


def anel(d, cx, cy, r, cor, largura=4):
    d.arc([cx - r, cy - r * 0.82, cx + r, cy + r * 0.82],
          start=292, end=68, fill=cor, width=largura)
    r2 = r * 0.68
    d.arc([cx - r2, cy - r2 * 0.82, cx + r2,
           cy + r2 * 0.82], start=302, end=58,
          fill=BRANCO, width=2)


# 467 ondas
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 190))
texto(d, 'PIU — SONS DELE (0.118.0)', 480, 34, 28, AMARELO)
sprite(im, 'piu', 'taunt', 140, CHAO, 300)
for k, (pcm, rotulo, cor) in enumerate([
        (pcm_piu('rodadoPiu', 0.19),
         'rodado no vazio: whoosh + tropeço', AZUL_CLARO),
        (pcm_piu('impactoRodado', 0.31),
         'impacto: bounce com estalo', AZUL),
        (pcm_piu('tauntPiu', 0.92),
         'taunt: bocejo, rima e quack-quack', AMARELO),
        (pcm_piu('beatFinal', 0.82),
         'BEAT FINAL DA TURMA 0,82s (SDM 1,00s)',
         AZUL_CLARO)]):
    yc = 118 + k * 104
    texto(d, rotulo, 600, yc - 44, 18, ROXO)
    d.line([300, yc, 900, yc], fill=(120, 100, 180), width=1)
    onda(d, pcm, 300, 900, yc, 42, cor)
texto(d, 'ESPELHO: onda simulada do PCM, não é captura',
      480, 516, 17, BRANCO)
im.save(OUT / '467-piu-sons-onda.png')

# 468 luta rodado especial com aneis de bounce
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ PIU 88%', '▲ MUSHI 76%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'RODADO ESPECIAL: ANÉIS DE BOUNCE (0.118.0)',
      480, 122, 24, AMARELO)
sprite(im, 'piu', 'chute', 330, CHAO, 300)
sprite(im, 'mushi', 'bloquear', 800, CHAO, 300, flip=True)
for k in range(3):
    dy = (k - 1) * 26
    d.arc([300, 300 + dy, 640, 470 + dy],
          start=200, end=335, fill=AZUL, width=6 - k)
    d.arc([300, 300 + dy, 640, 470 + dy],
          start=200, end=335, fill=AZUL_CLARO, width=2)
for i in range(9):
    fx = 480 + (i % 3) * 80
    fy = 290 + (i // 3) * 52
    anel(d, fx, fy, 22 + (i % 3) * 7,
         AMARELO if i % 4 == 2 else AZUL)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([90, 494, 870, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Sem teclado nem nota: bounce azul do beat dele',
      480, 512, 18, AMARELO)
im.save(OUT / '468-piu-rodado-aneis-luta.png')

# 469 antes x agora
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'PIU 5/6: ANTES × AGORA (0.118.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=AZUL_CLARO):
    d.text((110, y), rotulo, font=fonte(20),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(20),
           fill=cor, anchor='rm')


linha(146, 'Antes', 'pato puro + genérico', AMARELO)
linha(188, 'Whiff e impacto agora',
      'rodado esforçado + bounce dele')
linha(230, 'Especial/frente/recuo',
      'rodado/tropeço com leitura própria')
linha(272, 'Taunt/único/entrada',
      'bocejo, rima e quack no fecho')
linha(314, 'Super BEAT FINAL DA TURMA',
      '0,82s e SDM 1,00s próprios')
linha(356, 'Convidado/replay',
      'infere do snapshot, sem campo novo')
linha(398, 'Do Piu ainda falta',
      'CPU do kit, desenho, vozes, aparelho', AMARELO)
texto(d, 'Só som/efeito: dano, caixa e frame data intactos',
      480, 462, 20, BRANCO)
im.save(OUT / '469-piu-som-antes-agora.png')
print('renders 467-469 ok')
