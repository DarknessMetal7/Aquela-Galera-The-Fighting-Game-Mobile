#!/usr/bin/env python3
"""Renders-espelho 398-400 (Mobile 0.95.0, Darkness
1/6: leituras que faltavam dele). Sprites reais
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
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'idle3': 1.0,
         'soco': 0.92, 'soco2': 0.92, 'especial': 0.97,
         'especial2': 0.97, 'agachar2': 0.80,
         'bloquear2': 0.97, 'taunt': 0.98, 'taunt2': 0.98,
         'vitoria': 1.0, 'vitoria2': 1.0}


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


TELEPORTE = parse_clip('TELEPORTE_SOMBRIO')
ENTRADA = parse_clip('ENTRADA_DARKNESS')
REKKA1 = parse_clip('GARRA_REKKA1')
assert len(TELEPORTE) == 21 and len(ENTRADA) == 22
assert len(REKKA1) == 21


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


def tira(im, d, filme, chao, altura, rotulo, alfa_ghost=False):
    texto(d, rotulo, 480, chao - altura - 26, 20, ROXO)
    n = len(filme)
    passo = 880 // n
    x0 = 480 - passo * (n - 1) // 2
    for k, (pose, escy, rot, dy, ghost) in enumerate(filme):
        cx = x0 + k * passo
        d.ellipse([cx - 30, chao - 3, cx + 30, chao + 8],
                  fill=(0, 0, 0, 140))
        alfa = 255
        if alfa_ghost and k < 9:  # sumindo no teleporte
            alfa = 255 - int(ghost * 320)
        sprite(im, 'guigo', pose, cx, chao + int(dy),
               int(altura * FATOR[pose] * escy), rot, alfa=alfa)
        texto(d, f'f{k}', cx, chao + 18, 15, AZUL)


# 398 tiras: teleporte sombrio e entrada assinatura
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'DARKNESS — LEITURAS QUE FALTAVAM (0.95.0)',
      480, 40, 29, AMARELO)
tira(im, d, TELEPORTE, 252, 128,
     'teleporte sombrio: fecha cruzado, some, surge de garra',
     alfa_ghost=True)
tira(im, d, ENTRADA, 478, 128,
     'entrada do round: braços cruzados, abre, volta cruzado')
texto(d, 'mesmos ticks/dx/caixas do clip-base · só a leitura muda',
      480, 522, 18, BRANCO)
im.save(OUT / '398-darkness-teleporte-entrada-tiras.png')

# 399 luta: Darkness avança rasgando (rekka 1
# descendo), Alex apanhando
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 82%', '■ ALEX 47%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'AVANÇO RASGANDO — REKKA 1 DESCE (0.95.0)',
      480, 122, 25, AMARELO)
for k, (pose, escy, rot, dy, ghost) in enumerate(REKKA1[::3]):
    sprite(im, 'guigo', pose, 230 + k * 64, CHAO + 4 + int(dy),
           int(210 * FATOR[pose] * escy), rot,
           alfa=70 + k * 26)
sprite(im, 'alex', 'hit', 720, CHAO - 50, 250, rot=-9,
       flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Arma alto e desce rasgando: etapa 1 se lê de longe',
      480, 512, 19, AMARELO)
im.save(OUT / '399-darkness-rekka1-luta.png')

# 400 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'DARKNESS 1/6: ANTES × AGORA (0.95.0)')
linha(d, 148, 'Teleporte antes', 'especial igual ao de todos',
      AMARELO)
linha(d, 192, 'Teleporte agora', 'some cruzado, surge de garra')
linha(d, 236, 'Rekka 1 / super 1·3', 'desce rasgando avançando')
linha(d, 280, 'Garras aéreas e CD', 'leitura de pulo / empurrão')
linha(d, 324, 'Entrada/taunt/vitória/MAX',
      'assinatura braços cruzados')
linha(d, 368, 'Caixa por frame', 'idêntica ao clip-base (dx igual)',
      AZUL)
linha(d, 412, 'Outros lutadores', 'intactos (só o Darkness)',
      AZUL)
texto(d, '996 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '400-darkness-leituras-antes-agora.png')
print('renders 398-400 ok')
