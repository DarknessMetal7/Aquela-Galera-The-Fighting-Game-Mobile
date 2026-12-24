#!/usr/bin/env python3
"""Renders-espelho 476-478 (Mobile 0.121.0, Mushi
6/6: golpes dele, 13 clips proprios, sem raio).
Sprites reais aprovados nas poses/alturas
(fatorPose x escY), larguras (escX) e rotacoes
lidas dos clips novos no MainActivity.kt +
praca. NAO sao capturas do aparelho. Guardados,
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
praca, hud = ns['praca'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
VERMELHO = (248, 113, 113)
BRANCO = (255, 255, 255)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial': 0.97,
         'especial2': 0.97, 'bloquear': 0.97,
         'bloquear2': 0.97, 'agachar2': 0.80,
         'pular2': 0.82, 'correr': 0.94,
         'correr2': 0.94, 'correr3': 0.94,
         'taunt2': 0.98, 'hit2': 0.94}


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini),
              KT.find('\nval CLIPS_ANIM', ini)) if x > 0)
    trecho = KT[ini:fim]
    filme = []
    for m in re.finditer(r'QuadroAnim\("(\w+)", (\d+)',
                         trecho):
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while j < len(trecho):
            prof += (trecho[j] == '(') - (trecho[j] == ')')
            if prof == 0:
                break
            j += 1
        args = trecho[m.end():j]

        def num(chave, padrao):
            mm = re.search(chave + r' = (-?[\d.]+)f', args)
            return float(mm.group(1)) if mm else padrao
        filme.append((m.group(1), num('escX', 1.0),
                      num('escY', 1.0), num('rot', 0.0),
                      num('dy', 0.0), num('ghost', 0.0)))
    return filme


PROJECAO = parse_clip('MUSHI_PROJECAO')
LONGE = parse_clip('MUSHI_JUDO_LONGE')
POSTURA = parse_clip('MUSHI_CONTRA_ATAQUE')
SOCO = parse_clip('SOCO')
assert len(PROJECAO) == 16 and len(LONGE) == 16
assert all(p not in ('especial', 'especial2', 'vitoria')
           for p, *_ in PROJECAO + LONGE + POSTURA)


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           escx=1.0, alfa=255, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height
                      * 0.7102 * escx))
    sp = sp.resize((larg, altura), Image.LANCZOS)
    if flip:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    if rot:
        sp = sp.rotate(-rot if not flip else rot,
                       resample=Image.BICUBIC, expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    im.paste(sp, (cx - sp.width // 2, chao - sp.height), sp)


def tira(im, d, filme, chao, altura, rotulo):
    texto(d, rotulo, 480, chao - altura - 24, 19, ROXO)
    n = len(filme)
    passo = 880 // n
    x0 = 480 - passo * (n - 1) // 2
    for k, (pose, escx, escy, rot, dy, ghost) in \
            enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 28, chao - 3, cx + 28, chao + 8],
                  fill=(0, 0, 0, 140))
        alt = int(altura * FATOR[pose] * escy)
        sprite(im, 'mushi', pose, cx, chao + int(dy),
               alt, rot, escx)


# 476 tiras: projecao / judo longe / antes generico
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'MUSHI — GOLPES DELE (0.121.0)',
      480, 34, 28, AMARELO)
tira(im, d, [PROJECAO[k] for k in (0, 3, 5, 6, 8, 10, 12, 15)],
     196, 112,
     'projeção de judô: entra baixo na pegada, gira e projeta')
tira(im, d, [LONGE[k] for k in (0, 3, 5, 6, 8, 10, 12, 15)],
     356, 112,
     'judô que joga longe: chama falando, joga longe')
tira(im, d, [SOCO[k] for k in (0, 3, 5, 6, 8, 10, 12, 15)],
     510, 112,
     'antes: projeção, postura e super no soco genérico')
im.save(OUT / '476-mushi-golpes-tiras.png')

# 477 luta: projecao pegando, Alex projetado; postura
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ MUSHI 82%', '▲ ALEX 47%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PROJEÇÃO DE JUDÔ DO MUSHI (0.121.0)',
      480, 122, 24, AMARELO)
for k in (3, 5, 6, 8):
    pose, escx, escy, rot, dy, ghost = PROJECAO[k]
    sprite(im, 'mushi', pose, 170 + (k - 3) * 105,
           CHAO + int(dy * 1.6),
           int(185 * FATOR[pose] * escy), rot, escx,
           alfa=130 + (k - 3) * 25)
# Alex caindo projetado (pose cair2 dele, espelhada)
sprite(im, 'alex', 'cair2', 800, CHAO - 60, 150,
       rot=-18, flip=True)
d.rounded_rectangle([52, 150, 448, 330], 14,
                    fill=(10, 6, 24, 205),
                    outline=VERMELHO, width=2)
texto(d, 'POSTURA: guarda cruzada, pegada aberta',
      250, 172, 18, VERMELHO)
for k in (5, 7):
    pose, escx, escy, rot, dy, ghost = POSTURA[k]
    cx = 165 + (k - 5) * 85
    d.ellipse([cx - 34, 312, cx + 34, 324],
              fill=(0, 0, 0, 140))
    sprite(im, 'mushi', pose, cx,
           318 + int(dy), int(118 * FATOR[pose] * escy),
           rot, escx, alfa=235)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma caixa, mesmo dano: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '477-mushi-projecao-luta.png')

# 478 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'MUSHI 6/6: ANTES × AGORA (0.121.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Todos os golpes dele antes',
      'genéricos; postura lia um soco', AMARELO)
linha(192, '13 clips próprios agora',
      'palma, projeção, postura, super…')
linha(236, 'Raio azul das poses',
      'fora de todos os golpes dele')
linha(280, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(324, 'Assombrado copiando ele',
      'genérico limpo (sem exceção)', AZUL)
linha(368, 'Corpo/vitória (raio)/sons/CPU',
      'próximas levas dele', AMARELO)
texto(d, '5338 subquadros em 345 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '478-mushi-golpes-antes-agora.png')
print('renders 476-478 ok')
