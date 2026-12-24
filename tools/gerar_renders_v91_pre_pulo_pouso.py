#!/usr/bin/env python3
"""Renders-espelho 386-388 (Mobile 0.91.0 clips do
pre-pulo e do pouso em toda saida). Sprites reais
aprovados nas poses/alturas (fatorPose x escY) e
rotacoes lidas dos clips no MainActivity.kt +
paineis. NAO sao capturas do aparelho. Guardados,
nao mostrar ainda (3 img/3h)."""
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
         'andar2': 0.99, 'andar3': 0.99, 'correr': 0.94,
         'correr2': 0.94, 'correr3': 0.94, 'agachar': 0.72,
         'agachar2': 0.80, 'pular': 0.82, 'pular2': 0.82}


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


PRE = parse_clip('PRE_PULO')
POUSO = parse_clip('POUSO')
CORRIDA = parse_clip('POUSO_CORRIDA')
ANDAR = parse_clip('POUSO_ANDAR')
AGACHADO = parse_clip('POUSO_AGACHADO')
assert len(PRE) == 5 and len(POUSO) == 11
assert len(CORRIDA) == len(ANDAR) == len(AGACHADO) == 11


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



# 386 tiras do pre-pulo e do pouso pra guarda
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'PRÉ-PULO E POUSO — CLIPS (0.91.0)', 480, 40, 29, AMARELO)
tira(im, d, PRE, 'guigo', 252, 128,
     'pré-pulo: 5 subquadros, guarda dobra pro impulso')
tira(im, d, POUSO, 'rodolpho', 478, 128,
     'pouso pra guarda: 11 subquadros, compressão e assenta')
texto(d, 'caixa da fatia antiga/estado real · física intacta',
      480, 522, 18, BRANCO)
im.save(OUT / '386-pre-pulo-pouso-tiras.png')

# 387 luta: pouso correndo do Darkness, pouso agachado do Piu
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ PIU 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'POUSO COM SAÍDA DE VERDADE (0.91.0)', 480, 122, 27, AMARELO)
for k, (pose, escy, rot) in enumerate(CORRIDA[1:8:2]):
    sprite(im, 'guigo', pose, 230 + k * 55, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot, alfa=55 + k * 25)
sprite(im, 'guigo', 'correr2', 450, CHAO + 4,
       int(162 * 0.94), rot=5)
sprite(im, 'piu', 'pular2', 620, CHAO - 60,
       int(162 * 0.82 * 0.98), rot=5, alfa=70, flip=True)
sprite(im, 'piu', 'agachar', 700, CHAO + 4,
       int(162 * 0.72), rot=1, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Pousou correndo sai em passada; agachado fica no fundo',
      480, 512, 19, AMARELO)
im.save(OUT / '387-pouso-saidas-luta.png')

# 388 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'PRÉ-PULO E POUSO: ANTES × AGORA (0.91.0)')
linha(d, 148, 'Pré-pulo antes', 'fatia do agachar, teleporte',
      AMARELO)
linha(d, 192, 'Pré-pulo agora', '5 subquadros, guarda dobra')
linha(d, 236, 'Pouso antes', 'só parado; resto troca seca',
      AMARELO)
linha(d, 280, 'Pouso agora', '4 saídas de 11 subquadros')
linha(d, 324, 'Golpe/hit/dash', 'cancela o desenho, snap igual',
      AZUL)
linha(d, 368, 'Caixa por frame', 'fatia antiga/estado real, dx = 0',
      AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo',
      AZUL)
texto(d, '603 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '388-pre-pulo-pouso-antes-agora.png')
print('renders 386-388 ok')
