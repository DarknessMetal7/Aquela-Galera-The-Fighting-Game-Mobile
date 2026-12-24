#!/usr/bin/env python3
"""Renders-espelho 401-403 (Mobile 0.96.0, Darkness
1/6: corpo dele no resto todo). Sprites reais
aprovados nas poses/alturas (fatorPose x escY) e
rotacoes lidas dos clips novos no MainActivity.kt
+ paineis. NAO sao capturas do aparelho.
Guardados, nao mostrar ainda (3 img/3h)."""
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
         'cair2': 0.55, 'levantar': 0.64}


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
                      num('rot', 0.0), num('dy', 0.0),
                      num('ghost', 0.0)))
    return filme


IDLE = parse_clip('IDLE_DARKNESS')
ANDAR = parse_clip('ANDAR_DARKNESS')
CORRER = parse_clip('CORRER_DARKNESS')
PULAR = parse_clip('PULAR_DARKNESS')
TONTO = parse_clip('TONTO_DARKNESS')
assert len(IDLE) == 40 and len(ANDAR) == 30
assert len(CORRER) == 18 and len(PULAR) == 16
assert len(TONTO) == 36


def sprite(im, quem, pose, cx, chao, altura, rot=0,
           alfa=255, flip=False):
    sp = Image.open(SPR / quem / 'skin1' / f'{pose}.png') \
        .convert('RGBA')
    larg = max(8, int(altura * sp.width / sp.height * 0.82))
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
    for k, (pose, escy, rot, dy, ghost) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 28, chao - 3, cx + 28, chao + 8],
                  fill=(0, 0, 0, 140))
        sprite(im, 'guigo', pose, cx, chao + int(dy),
               int(altura * FATOR[pose] * escy), rot)


# 401 tiras: idle cruzado / andar predador / correr cacada
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'DARKNESS — CORPO DELE NO RESTO TODO (0.96.0)',
      480, 34, 28, AMARELO)
tira(im, d, IDLE[::4], 196, 112,
     'idle dele: braços cruzados segurando o pico, tronco alerta')
tira(im, d, ANDAR[::3], 356, 112,
     'andar dele: passo de predador inclinado, garra pronta')
tira(im, d, CORRER[::2], 510, 112,
     'correr dele: disparo inclinado de caçada')
im.save(OUT / '401-darkness-corpo-tiras.png')

# 402 luta: pular dele (sobe fechado, mergulha de
# garra) sobre o Alex na guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ ALEX 52%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PULAR DELE: SOBE FECHADO, MERGULHA DE GARRA (0.96.0)',
      480, 122, 24, AMARELO)
alturas = [0, 46, 86, 118, 142, 158, 166, 168,
           164, 152, 134, 110, 82, 52, 24, 4]
for k in range(0, 16, 2):
    pose, escy, rot, dy, ghost = PULAR[k]
    sprite(im, 'guigo', pose, 120 + k * 40,
           CHAO - alturas[k] + int(dy),
           int(178 * FATOR[pose] * escy), rot,
           alfa=110 + k * 9)
sprite(im, 'alex', 'bloquear', 820, CHAO, 250, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma vy, mesma caixa: só o corpo dele lê no ar',
      480, 512, 19, AMARELO)
im.save(OUT / '402-darkness-pular-luta.png')

# 403 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'DARKNESS 1/6: ANTES × AGORA (0.96.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Idle/andar/correr antes', 'clip igual ao de todos',
      AMARELO)
linha(192, 'Idle/andar/correr agora',
      'cruzado / predador / caçada')
linha(236, 'Pular/apanhar/tonto',
      'mergulho de garra / recoil / balanço')
linha(280, 'Bloquear/agachar/cair',
      'inclinados; levanta e fecha cruzado')
linha(324, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(368, 'Outros lutadores',
      'intactos (só o Darkness)', AZUL)
texto(d, '1257 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '403-darkness-corpo-antes-agora.png')
print('renders 401-403 ok')
