#!/usr/bin/env python3
"""Renders-espelho 449-451 (Mobile 0.112.0, Alex
4/6: corpo/transicoes/entrada/taunt/vitoria/MAX
dele, 44 clips proprios, sem camiseta branca nem
punho de fogo). Sprites reais aprovados nas
poses/alturas (fatorPose x escY), larguras (escX)
e rotacoes lidas dos clips novos no
MainActivity.kt + praca. NAO sao capturas do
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
praca, hud = ns['praca'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'andar': 0.99, 'andar2': 0.99, 'andar3': 0.99,
         'correr': 0.94, 'correr2': 0.94, 'correr3': 0.94,
         'pular': 0.82, 'pular2': 0.82, 'hit': 0.94,
         'hit2': 0.94, 'bloquear': 0.97, 'bloquear2': 0.97,
         'agachar': 0.72, 'agachar2': 0.80, 'cair': 0.34,
         'cair2': 0.55, 'levantar': 0.64, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria': 1.0, 'vitoria2': 1.0,
         'chute': 0.96, 'chute2': 0.96, 'soco': 0.92,
         'soco2': 0.92}
BANIDAS = ('especial', 'especial2', 'bloquear2', 'taunt',
           'taunt2', 'vitoria', 'vitoria2', 'hit', 'hit2')


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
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


ENTRADA = parse_clip('ENTRADA_ALEX')
IDLE = parse_clip('IDLE_ALEX')
VITORIA = parse_clip('VITORIA_ALEX')
assert len(ENTRADA) == 22 and len(IDLE) == 40
assert len(VITORIA) == 26
assert all(p not in BANIDAS
           for p, *_ in ENTRADA + IDLE + VITORIA)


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
        sprite(im, 'alex', pose, cx, chao + int(dy),
               alt, rot, escx)


# 449 tiras: entrada correndo / idle baixo / vitoria
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'ALEX — CORPO DELE (0.112.0)',
      480, 34, 28, AMARELO)
tira(im, d, [ENTRADA[k] for k in (0, 3, 6, 8, 10, 13, 17, 21)],
     196, 112,
     'entrada: corre baixo, freia no joelho e aponta')
tira(im, d, [IDLE[k] for k in (0, 6, 12, 18, 24, 30, 35, 39)],
     356, 112,
     'idle: guarda baixa inclinada, bounce curto e seco')
tira(im, d, [VITORIA[k] for k in (0, 5, 8, 10, 13, 17, 22, 25)],
     510, 112,
     'vitória: chute alto dramático, fecha de soco2 limpo')
im.save(OUT / '449-alex-corpo-tiras.png')

# 450 luta: entrada do Alex apontando, Nuscas na guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ ALEX 100%', '▲ NUSCAS 100%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'ENTRADA DO ALEX (0.112.0)',
      480, 122, 24, AMARELO)
for k in (0, 4, 8, 10):
    pose, escx, escy, rot, dy, ghost = ENTRADA[k]
    sprite(im, 'alex', pose, 120 + (k // 2) * 105,
           CHAO + int(dy * 1.6),
           int(185 * FATOR[pose] * escy), rot, escx,
           alfa=130 + (k // 2) * 40)
# rastro azul da bandana atras da corrida
for i in range(7):
    x = 560 + i * 22
    y = CHAO - 150 - (i % 3) * 26
    d.ellipse([x, y, x + 16, y + 7], fill=AZUL + (200,))
sprite(im, 'nuscas', 'bloquear', 835, CHAO, 188, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma caixa, mesmo tempo: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '450-alex-entrada-luta.png')

# 451 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'ALEX 4/6: ANTES × AGORA (0.112.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Corpo e transições antes',
      'clips genéricos', AMARELO)
linha(192, '44 clips próprios agora',
      'corpo, transições, entrada, MAX…')
linha(236, 'Camiseta branca antes',
      'taunt/vitória/guarda/apanhar', AMARELO)
linha(280, 'Agora',
      'só poses limpas, bandana azul')
linha(324, 'Caixa por frame',
      'idêntica ao genérico (ticks/dx iguais)', AZUL)
linha(368, 'Do Alex ainda faltam',
      'sons/efeitos, convidado, CPU', AMARELO)
texto(d, '4230 subquadros em 275 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '451-alex-corpo-antes-agora.png')
print('renders 449-451 ok')
