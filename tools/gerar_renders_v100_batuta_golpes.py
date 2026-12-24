#!/usr/bin/env python3
"""Renders-espelho 413-415 (Mobile 0.100.0, Batuta
2/6: golpes dele, 13 clips proprios). Sprites
reais aprovados nas poses/alturas (fatorPose x
escY), larguras (escX) e rotacoes lidas dos clips
novos no MainActivity.kt + praca. NAO sao
capturas do aparelho. Guardados, nao mostrar
ainda (3 img/3h)."""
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
LARANJA = (249, 115, 22)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'especial2': 0.97,
         'bloquear': 0.97, 'bloquear2': 0.97,
         'agachar2': 0.80, 'pular2': 0.82,
         'correr': 0.94, 'correr2': 0.94}


def parse_clip(nome):
    ini = KT.index('val CLIP_' + nome + ' = ClipAnim')
    fim = min(x for x in (KT.find('\nval CLIP_', ini + 1),
              KT.find('/** Todos os clips', ini)) if x > 0)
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


PUNHO = parse_clip('BATUTA_PUNHO_SISMICO')
OMBRADA = parse_clip('BATUTA_OMBRADA')
PESADO = parse_clip('BATUTA_SOCO_PESADO')
SOCO = parse_clip('SOCO')
assert len(PUNHO) == 16 and len(OMBRADA) == 16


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
        sprite(im, 'rodolpho', pose, cx, chao + int(dy),
               alt, rot, escx)


# 413 tiras: Punho Sismico / Ombrada / antes generico
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'BATUTA — GOLPES DELE (0.100.0)',
      480, 34, 28, AMARELO)
tira(im, d, [PUNHO[k] for k in (0, 2, 4, 5, 6, 8, 10, 15)],
     196, 112,
     'punho sísmico: ruge carregando e dispara a onda')
tira(im, d, [OMBRADA[k] for k in (0, 2, 4, 5, 6, 8, 10, 15)],
     356, 112,
     'ombrada: guarda no ombro, corpo inteiro avançando')
tira(im, d, [SOCO[k] for k in (0, 2, 4, 5, 6, 8, 10, 15)],
     510, 112,
     'antes: tudo no soco genérico de todo mundo')
im.save(OUT / '413-batuta-golpes-tiras.png')

# 414 luta: Punho Sismico ativo, onda viajando, Alex guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '■ BATUTA 82%', '▲ ALEX 57%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'PUNHO SÍSMICO DO BATUTA (0.100.0)',
      480, 122, 24, AMARELO)
for k in (3, 5, 6, 8):
    pose, escx, escy, rot, dy, ghost = PUNHO[k]
    sprite(im, 'rodolpho', pose, 110 + (k - 3) * 95,
           CHAO + int(dy * 1.6),
           int(185 * FATOR[pose] * escy), rot, escx,
           alfa=130 + (k - 3) * 30)
# onda sismica: arcos laranja viajando (espelho do efeito)
for r in (26, 44, 62):
    d.arc([560 - r, CHAO - 250 - r, 560 + r, CHAO - 250 + r],
          start=-70, end=70, fill=LARANJA + (255,), width=6)
d.ellipse([548, CHAO - 262, 572, CHAO - 238],
          fill=(254, 215, 170, 255))
sprite(im, 'alex', 'bloquear', 835, CHAO, 188, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesma caixa, mesmo dano: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '414-batuta-punho-sismico-luta.png')

# 415 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'BATUTA 2/6: ANTES × AGORA (0.100.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Todos os golpes dele antes',
      'soco/chute genéricos', AMARELO)
linha(192, '13 clips próprios agora',
      'pesados, Punho, ombrada, super…')
linha(236, 'Punho Sísmico e Onda Gigante',
      'ruge na carga, dispara o punho')
linha(280, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(324, 'Assombrado e os outros',
      'intactos (só o Batuta)', AZUL)
linha(368, 'Corpo/entrada/taunt/vitória',
      'próximas levas dele', AMARELO)
texto(d, '1800 subquadros em 117 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '415-batuta-golpes-antes-agora.png')
print('renders 413-415 ok')
