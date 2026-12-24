#!/usr/bin/env python3
"""Renders-espelho 404-406 (Mobile 0.97.0, Darkness
1/6: transicoes curtas dele). Sprites reais
aprovados nas poses/alturas (fatorPose x escY),
larguras (escX) e rotacoes lidas dos clips novos
no MainActivity.kt + paineis. NAO sao capturas
do aparelho. Guardados, nao mostrar ainda
(3 img/3h)."""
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


VIRAR = parse_clip('VIRAR_DARKNESS')
DESCER_DEF = parse_clip('DESCER_DEFESA_DARKNESS')
ESQUIVA = parse_clip('ESQUIVA_DARKNESS')
POUSO_COR = parse_clip('POUSO_CORRIDA_DARKNESS')
FREDA = parse_clip('FREDA_DARKNESS')
assert len(VIRAR) == 8 and len(DESCER_DEF) == 8
assert len(ESQUIVA) == 27 and len(POUSO_COR) == 11
assert len(FREDA) == 10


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
        # giro completo: rotacao em torno do centro,
        # altura menor pra nao varrer o chao no espelho
        alt = int(altura * FATOR[pose] * escy)
        if abs(rot) > 20:
            # giro em torno do centro: ancora pelo meio
            sprite(im, 'guigo', pose, cx,
                   chao - altura // 3 + int(dy),
                   alt, rot, escx)
        else:
            sprite(im, 'guigo', pose, cx, chao + int(dy),
                   alt, rot, escx)


# 404 tiras: virar / descer defendendo / esquiva
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 135))
texto(d, 'DARKNESS — TRANSIÇÕES CURTAS DELE (0.97.0)',
      480, 34, 28, AMARELO)
tira(im, d, VIRAR, 196, 112,
     'virar dele: perfil estreito de braços cruzados')
tira(im, d, DESCER_DEF, 356, 112,
     'descer defendendo: guarda alta dobra pra guarda baixa')
tira(im, d, [ESQUIVA[k] for k in
             (0, 3, 6, 9, 13, 17, 21, 26)], 510, 112,
     'esquiva dele: entra cruzado, gira e sai cruzado')
im.save(OUT / '404-darkness-transicoes-tiras.png')

# 405 luta: pouso correndo dele + freada assentando
# cruzado, Batuta na guarda
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ BATUTA 52%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'POUSO DELE SAINDO NA CORRIDA (0.97.0)',
      480, 122, 24, AMARELO)
for k in range(0, 11, 2):
    pose, escx, escy, rot, dy, ghost = POUSO_COR[k]
    sprite(im, 'guigo', pose, 110 + k * 52,
           CHAO + int(dy),
           int(178 * FATOR[pose] * escy), rot, escx,
           alfa=110 + k * 13)
sprite(im, 'rodolpho', 'bloquear', 830, CHAO, 188,
       flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Mesmo pouso, mesma caixa: só a leitura é dele',
      480, 512, 19, AMARELO)
im.save(OUT / '405-darkness-pouso-corrida-luta.png')

# 406 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
d.rounded_rectangle([60, 46, 900, 494], 18,
                    fill=(18, 14, 36, 240),
                    outline=AMARELO, width=3)
texto(d, 'DARKNESS 1/6: ANTES × AGORA (0.97.0)',
      480, 86, 29, AMARELO)


def linha(y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


linha(148, 'Transições antes', 'clip igual ao de todos',
      AMARELO)
linha(192, 'Virar/descer/subir agora',
      'perfil estreito, guarda de garra')
linha(236, 'Esquiva/rolamento/dash',
      'giro sombrio, sai de braços cruzados')
linha(280, 'Pouso/freada/guarda',
      'toda saída com a leitura dele')
linha(324, 'Caixa por frame',
      'idêntica ao clip-base (ticks/dx iguais)', AZUL)
linha(368, 'Assombrado e os outros',
      'intactos (só o Darkness)', AZUL)
texto(d, '1550 subquadros em 102 clips, mesmas 30 poses',
      480, 462, 20, BRANCO)
im.save(OUT / '406-darkness-transicoes-antes-agora.png')
print('renders 404-406 ok')
