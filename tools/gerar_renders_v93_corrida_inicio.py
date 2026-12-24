#!/usr/bin/env python3
"""Renders-espelho 392-394 (Mobile 0.93.0 clips da
entrada na corrida, andando e parado/CPU).
Sprites reais aprovados nas poses/alturas
(fatorPose x escY) e rotacoes lidas dos clips no
MainActivity.kt + paineis. NAO sao capturas do
aparelho. Guardados, nao mostrar ainda (3 img/3h).
"""
import pathlib
import re
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)
FATOR = {'idle2': 1.0, 'idle3': 1.0, 'andar': 0.99,
         'andar2': 0.99, 'andar3': 0.99,
         'correr': 0.94, 'correr2': 0.94,
         'correr3': 0.94, 'bloquear': 0.97}


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini)) if x > 0)
    filme = []
    for q in re.finditer(
            r'QuadroAnim\("(\w+)", (\d+)(.*?)(?:\),|\)\))',
            KT[ini:fim], re.S):
        args = q.group(3)

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        filme.append((q.group(1), num('escY', 1.0),
                      num('rot', 0.0)))
    return filme


INICIO = parse_clip('CORRIDA_INICIO')
PARADO = parse_clip('CORRIDA_INICIO_PARADO')
assert len(INICIO) == 10 and len(PARADO) == 10


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           alfa=255, flip=False, escx=1.0):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    sp = sp.resize((max(8, int(altura * escx)), altura),
                   Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:
        sp = sp.rotate(-rot if not flip else rot,
                       resample=Image.BICUBIC, expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def painel(im, titulo):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
    d.rounded_rectangle([60, 46, 900, 494], 18,
                        fill=(18, 14, 36, 240),
                        outline=AMARELO, width=3)
    texto(d, titulo, 480, 86, 29, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


def tira(im, d, filme, quem, chao, altura, rotulo):
    texto(d, rotulo, 480, chao - altura - 26, 20, ROXO)
    n = len(filme)
    passo = 880 // n
    x0 = 480 - passo * (n - 1) // 2
    for k, (pose, escy, rot) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 34, chao - 3, cx + 34, chao + 8],
                  fill=(0, 0, 0, 140))
        sprite(im, quem, pose, cx, chao,
               int(altura * FATOR[pose] * escy), rot)
        texto(d, f'f{k}', cx, chao + 18, 16, AZUL)



# 392 tiras da entrada na corrida (andando e parado)
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'ENTRADA NA CORRIDA — CLIPS (0.93.0)',
      480, 40, 29, AMARELO)
tira(im, d, INICIO, 'guigo', 252, 128,
     'andando longe: 10 subquadros, passo alonga e dispara')
tira(im, d, PARADO, 'guigo', 478, 128,
     'parado/CPU: 10 subquadros, guarda inclina e dispara')
texto(d, 'caixa do correr real · pelo dash já emendava',
      480, 522, 18, BRANCO)
im.save(OUT / '392-corrida-inicio-tiras.png')

# 393 luta: Darkness acelera do andar, Piu dispara
# do parado (CPU)
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ PIU 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'ANDAR → CORRER × PARADO → CORRER (0.93.0)',
      480, 122, 25, AMARELO)
for k, (pose, escy, rot) in enumerate(INICIO[::2]):
    sprite(im, 'guigo', pose, 190 + k * 56, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot,
           alfa=55 + k * 30)
sprite(im, 'guigo', 'correr3', 486, CHAO + 4,
       int(162 * 0.94), rot=5)
for k, (pose, escy, rot) in enumerate(PARADO[::2]):
    sprite(im, 'piu', pose, 830 - k * 40, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot,
           alfa=55 + k * 30, flip=True)
sprite(im, 'piu', 'correr3', 612, CHAO + 4,
       int(162 * 0.94), rot=5, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Sem dash não troca mais seco: acelera em 10 subquadros',
      480, 512, 19, AMARELO)
im.save(OUT / '393-corrida-inicio-luta.png')

# 394 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'ENTRADA NA CORRIDA: ANTES × AGORA (0.93.0)')
linha(d, 148, 'Andando longe antes', 'correr seco no meio do passo',
      AMARELO)
linha(d, 192, 'Andando longe agora', 'acelera em 10 subquadros')
linha(d, 236, 'CPU parada antes', 'correr seco da guarda',
      AMARELO)
linha(d, 280, 'CPU parada agora', 'inclina, passo largo, dispara')
linha(d, 324, 'Pelo dash / pouso', 'já emendava, sem clip novo',
      AZUL)
linha(d, 368, 'Caixa por frame', 'correr real pela fase, dx = 0',
      AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo',
      AZUL)
texto(d, '679 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '394-corrida-inicio-antes-agora.png')
print('renders 392-394 ok')
