#!/usr/bin/env python3
"""Renders-espelho 389-391 (Mobile 0.92.0 clips do
inicio/fim do andar e de entrar/sair da guarda).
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
         'bloquear': 0.97, 'bloquear2': 0.97,
         'agachar': 0.72, 'agachar2': 0.80}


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


INICIO = parse_clip('ANDAR_INICIO')
FIM = parse_clip('ANDAR_FIM')
ENTRAR = parse_clip('ENTRAR_GUARDA')
SAIR = parse_clip('SAIR_GUARDA')
SAIR_PASSO = parse_clip('SAIR_GUARDA_PASSO')
ENTRAR_BAIXA = parse_clip('ENTRAR_GUARDA_AGACHADO')
SAIR_BAIXA = parse_clip('SAIR_GUARDA_AGACHADO')
assert all(len(c) == 8 for c in (
    INICIO, FIM, ENTRAR, SAIR, SAIR_PASSO,
    ENTRAR_BAIXA, SAIR_BAIXA))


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


# 389 tiras do inicio e do fim do andar
im = praca(dx=0, t=2.2)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 125))
texto(d, 'INÍCIO E FIM DO ANDAR — CLIPS (0.92.0)',
      480, 40, 29, AMARELO)
tira(im, d, INICIO, 'guigo', 252, 128,
     'começar a andar: 8 subquadros, guarda inclina e sai no passo')
tira(im, d, FIM, 'guigo', 478, 128,
     'parar de andar: 8 subquadros, pé planta e assenta na guarda')
texto(d, 'caixa do estado real · parar continua parando na hora',
      480, 522, 18, BRANCO)
im.save(OUT / '389-andar-inicio-fim-tiras.png')

# 390 luta: Darkness sai da guarda no passo, Piu
# entra na guarda recuando
im = praca(dx=6, t=2.8)
d = ImageDraw.Draw(im, 'RGBA')
d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 110))
hud(im, '▲ DARKNESS 76%', '■ PIU 61%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'SAIR DA GUARDA NO PASSO × ENTRAR NA GUARDA (0.92.0)',
      480, 122, 25, AMARELO)
for k, (pose, escy, rot) in enumerate(SAIR_PASSO[::2]):
    sprite(im, 'guigo', pose, 215 + k * 58, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot,
           alfa=55 + k * 30)
sprite(im, 'guigo', 'andar', 452, CHAO + 4,
       int(162 * 0.99), rot=2)
for k, (pose, escy, rot) in enumerate(ENTRAR[::2]):
    sprite(im, 'piu', pose, 800 - k * 42, CHAO + 4,
           int(162 * FATOR[pose] * escy), rot,
           alfa=55 + k * 30, flip=True)
sprite(im, 'piu', 'bloquear', 612, CHAO + 4,
       int(162 * 0.97 * 0.995), rot=-0.5, flip=True)
d.rectangle([0, 488, VW, VH], fill=(5, 3, 14, 255))
d.rounded_rectangle([110, 494, 850, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'Guarda abre já saindo no passo; recuar firma a guarda',
      480, 512, 19, AMARELO)
im.save(OUT / '390-guarda-entrar-sair-luta.png')

# 391 antes x agora + regras
im = praca(dx=-8, t=3.2)
d = painel(im, 'ANDAR E GUARDA: ANTES × AGORA (0.92.0)')
linha(d, 148, 'Andar antes', 'loop seco no meio do passo',
      AMARELO)
linha(d, 192, 'Andar agora', 'início e fim de 8 subquadros')
linha(d, 236, 'Guarda antes', 'entra e sai trocando seco',
      AMARELO)
linha(d, 280, 'Guarda agora', 'entra, sai parado ou no passo')
linha(d, 324, 'Guarda baixa', 'firma e abre sem levantar',
      AZUL)
linha(d, 368, 'Caixa por frame', 'estado real debaixo, dx = 0',
      AZUL)
linha(d, 412, 'PvP/replay', 'estado já viajava, sem campo novo',
      AZUL)
texto(d, '659 subquadros das mesmas 30 poses aprovadas',
      480, 462, 20, BRANCO)
im.save(OUT / '391-andar-guarda-antes-agora.png')
print('renders 389-391 ok')
