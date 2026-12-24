#!/usr/bin/env python3
"""Renders-espelho 461-463 (Mobile 0.116.0, Piu
5/6: golpes dele, 13 clips proprios, sem
teclado/instrumento nem nota solta). Sprites
reais aprovados nas poses/alturas (fatorPose x
escY), larguras (escX) e rotacoes lidas dos
clips novos no MainActivity.kt + praca. NAO
sao capturas do aparelho. Guardados, nao
mostrar ainda (3 img/3h)."""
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


RODADO = parse_clip('PIU_RODADO_ESFORCADO')
BEAT = parse_clip('PIU_BEAT_FINAL')
ESPECIAL = parse_clip('ESPECIAL')
assert len(RODADO) == 21 and len(BEAT) == 21
assert all(p not in ('especial', 'especial2', 'chute2')
           for p, *_ in RODADO + BEAT)


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           escx=1.0, alfa=255, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height
                       * 0.82 * escx))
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
        sprite(im, 'piu', pose, cx, chao + int(dy),
               alt, rot, escx)


# 461 tiras: rodado / beat final / antes generico
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'PIU — GOLPES DELE (0.116.0)',
      480, 34, 28, AMARELO)
tira(im, d, [RODADO[k] for k in (0, 3, 6, 8, 9, 11, 13, 20)],
     196, 112,
     'rodado esforçado: avança girando, tropeça')
tira(im, d, [BEAT[k] for k in (0, 3, 6, 8, 9, 11, 13, 20)],
     356, 112,
     'beat final da turma: bounce no beat, rodado alto')
tira(im, d, [ESPECIAL[k]
             for k in (0, 3, 6, 8, 9, 11, 13, 20)],
     510, 112,
     'antes: especial genérico com teclado e notas')
im.save(OUT / '461-piu-golpes-tiras.png')

# 462 luta: beat final girando, Mushi na guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ PIU 76%', '▲ MUSHI 41%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'BEAT FINAL DA TURMA DO PIU (0.116.0)',
      480, 122, 24, AMARELO)
for k in (6, 8, 9, 11):
    pose, escx, escy, rot, dy, ghost = BEAT[k]
    sprite(im, 'piu', pose, 190 + (k - 6) * 105,
           CHAO + int(dy * 1.6),
           int(185 * FATOR[pose] * escy), rot, escx,
           alfa=130 + (k - 6) * 25)
# rastro azul do giro atras do chute (sem nota/instrumento)
for i in range(7):
    x = 560 + i * 22
    y = CHAO - 150 - (i % 3) * 26
    d.ellipse([x, y, x + 16, y + 7], fill=AZUL + (200,))
sprite(im, 'mushi', 'bloquear', 835, CHAO, 188, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma caixa, mesmo dano: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '462-piu-beat-final-luta.png')

# 463 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'PIU 5/6: ANTES × AGORA (0.116.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Todos os golpes dele antes',
      'genéricos, com teclado e notas', AMARELO)
linha(192, '13 clips próprios agora',
      'rodado, esforço, recuo, super…')
linha(236, 'Teclado/nota solta',
      'fora de todos os golpes dele')
linha(280, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(324, 'Assombrado copiando ele',
      'clips limpos também (sem teclado)', AZUL)
linha(368, 'Corpo/entrada/taunt/vitória',
      'próximas levas dele', AMARELO)
texto(d, '4476 subquadros em 288 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '463-piu-golpes-antes-agora.png')
print('renders 461-463 ok')
