#!/usr/bin/env python3
"""Renders-espelho 407-409 (Mobile 0.98.0, Darkness
1/6: rasgos basicos dele + snap do desenho).
Sprites reais aprovados nas poses/alturas
(fatorPose x escY), larguras (escX) e rotacoes
lidas dos clips novos no MainActivity.kt + praca.
NAO sao capturas do aparelho. Guardados, nao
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
         'bloquear2': 0.97}


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini)) if x > 0)
    filme = []
    for m in re.finditer(r'QuadroAnim\("(\w+)", (\d+)',
                         KT[ini:fim]):
        trecho = KT[ini:fim]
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


DESC = parse_clip('GARRA_DESCENDENTE')
LARGO = parse_clip('GARRA_LARGO')
SOCO = parse_clip('SOCO')
assert len(DESC) == 16 and len(LARGO) == 18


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
        sprite(im, 'guigo', pose, cx, chao + int(dy),
               alt, rot, escx)


# 407 tiras: descendente / largo / soco generico antes
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'DARKNESS — RASGOS BÁSICOS DELE (0.98.0)',
      480, 34, 28, AMARELO)
tira(im, d, [DESC[k] for k in (0, 2, 4, 5, 6, 8, 10, 15)],
     196, 112,
     'rasgo descendente: arma alto e desce rasgando')
tira(im, d, [LARGO[k] for k in (0, 3, 6, 7, 9, 11, 14, 17)],
     356, 112,
     'rasgo largo: abre o tronco e varre reto fechando')
tira(im, d, [SOCO[k] for k in (0, 2, 4, 5, 6, 8, 10, 15)],
     510, 112,
     'antes: soco genérico, leitura igual à de todos')
im.save(OUT / '407-darkness-rasgos-tiras.png')

# 408 luta: descendente ativo com snap, Batuta na guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ BATUTA 52%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'RASGO DESCENDENTE COM SNAP DO IMPACTO (0.98.0)',
      480, 122, 24, AMARELO)
for k in (4, 5, 6, 8, 10):
    pose, escx, escy, rot, dy, ghost = DESC[k]
    sprite(im, 'guigo', pose, 120 + (k - 4) * 95,
           CHAO + int(dy * 1.6),
           int(178 * FATOR[pose] * escy), rot, escx,
           alfa=120 + (k - 4) * 22)
sprite(im, 'rodolpho', 'bloquear', 830, CHAO, 188,
       flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma caixa, mesmo dano: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '408-darkness-descendente-luta.png')

# 409 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'DARKNESS 1/6: ANTES × AGORA (0.98.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Rasgo descendente/largo antes',
      'soco e chute genéricos', AMARELO)
linha(192, 'Descendente agora',
      'arma alto, desce rasgando de garra')
linha(236, 'Largo agora',
      'abre o tronco, varre reto fechando')
linha(280, 'Snap do impacto nas garras',
      'ativo travado, sem deslizar')
linha(324, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(368, 'Assombrado e os outros',
      'intactos (só o Darkness)', AZUL)
texto(d, '1584 subquadros em 104 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '409-darkness-rasgos-antes-agora.png')
print('renders 407-409 ok')
