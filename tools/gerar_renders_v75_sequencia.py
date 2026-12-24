#!/usr/bin/env python3
"""Renders-espelho 341-343 (Mobile 0.75.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados (poses existentes, sem
arte nova): gravando a sequencia do boneco, reproduzindo
em loop pra defender/punir e o fluxo completo. Nao e
captura do aparelho.
"""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (134, 239, 172)
VERMELHO = (248, 113, 113)
FUNDO = (22, 16, 36, 255); PAINEL = (16, 12, 34, 255)
BORDA = (139, 92, 246)


def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)


def base(titulo, sub):
    im = Image.new('RGBA', (1280, 720), FUNDO)
    d = ImageDraw.Draw(im)
    for y in range(720):
        d.line([(0, y), (1280, y)],
               fill=(22 + y // 40, 16, 36 + y // 30, 255))
    d.text((40, 26), titulo, font=fonte(36), fill=BRANCO)
    d.text((40, 74), sub, font=fonte(21, False),
           fill=(200, 190, 230))
    d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
           'GUARDADO — não mostrar ainda', font=fonte(19),
           fill=AMARELO)
    return im, d


def sprite(pers, pose, altura, espelhar=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    return im


def por(im, spr, cx, chao_y):
    im.alpha_composite(spr, (int(cx - spr.width / 2),
                             int(chao_y - spr.height)))


def painel(d, x0, y0, x1, y1, cor=BORDA):
    d.rounded_rectangle([x0, y0, x1, y1], 14, fill=PAINEL,
                        outline=cor, width=3)


# 341: gravando (voce controla o boneco)
im, d = base('TREINO — GRAVANDO A SEQUÊNCIA',
             'você controla o boneco · seu lutador parado · '
             'até 15s · pausa pra parar')
d.rectangle([0, 620, 1280, 720], fill=(30, 22, 48, 255))
d.line([(0, 620), (1280, 620)], fill=BORDA, width=3)
por(im, sprite('guigo', 'idle2', 380), 580, 625)
por(im, sprite('alex', 'chute', 400, espelhar=True), 950, 625)
d.text((640, 150), 'TREINO · boneco: Grava sequência',
       font=fonte(24), fill=(200, 180, 230), anchor='ma')
d.text((640, 190), '● GRAVANDO 4,2s / 15s — você controla '
       'o boneco · pausa pra parar',
       font=fonte(24), fill=VERMELHO, anchor='ma')
painel(d, 40, 240, 400, 420)
d.text((220, 262), 'PAUSA DO TREINO', font=fonte(21),
       fill=AMARELO, anchor='ma')
for i, item in enumerate(['CONTINUAR', 'RESETAR POSIÇÃO',
                          'PARAR E REPRODUZIR']):
    y = 300 + i * 40
    d.text((220, y), item, font=fonte(20),
           fill=VERDE if i == 2 else BRANCO, anchor='ma')
d.text((580, 250), 'seu lutador parado', font=fonte(20),
       fill=(200, 180, 230), anchor='ma')
d.text((950, 250), 'boneco na sua mão', font=fonte(20),
       fill=VERDE, anchor='ma')
im.save(REND / '341-treino-gravando-sequencia.png')

# 342: reproduzindo em loop (defender/punir)
im, d = base('TREINO — REPRODUZINDO EM LOOP',
             'ele repete o mixup gravado · você defende '
             'por altura e pune · respiro de 0,6s')
d.rectangle([0, 620, 1280, 720], fill=(30, 22, 48, 255))
d.line([(0, 620), (1280, 620)], fill=BORDA, width=3)
por(im, sprite('guigo', 'agachar', 320), 420, 545)
por(im, sprite('alex', 'agachar', 320, espelhar=True), 850, 545)
d.text((640, 150), 'TREINO · boneco: Reproduz sequência',
       font=fonte(24), fill=(200, 180, 230), anchor='ma')
d.text((640, 190), '▶ REPRODUZINDO 2,8s de 6,0s · em loop',
       font=fonte(24), fill=VERDE, anchor='ma')
# linha do tempo da sequencia
painel(d, 240, 565, 1040, 625)
d.rectangle([260, 595, 260 + int(760 * 2.8 / 6.0), 611],
            fill=VERDE)
d.text((640, 575), 'sequência salva no aparelho',
       font=fonte(18), fill=BRANCO, anchor='ma')
d.text((420, 250), 'defesa baixa: segurou o baixo',
       font=fonte(21), fill=VERDE, anchor='ma')
d.text((850, 250), 'baixo gravado do boneco',
       font=fonte(21), fill=(200, 180, 230), anchor='ma')
im.save(REND / '342-treino-reproduzindo-loop.png')

# 343: fluxo completo
im, d = base('BONECO QUE GRAVA — FLUXO',
             'grava até 15s · salva no aparelho · '
             'reproduz em loop · frente/trás relativos')
cenas = [
    ('1 · GRAVAR', 'você controla\no boneco',
     ('alex', 'soco', False), VERMELHO),
    ('2 · PARAR E SALVAR', 'pausa do treino\nou OPÇÕES',
     ('nuscas', 'idle2', False), AMARELO),
    ('3 · DEFENDER E PUNIR', 'loop com respiro\nde 0,6s',
     ('guigo', 'bloquear', False), VERDE),
]
for i, (titulo, nota, spr, cor) in enumerate(cenas):
    x0 = 40 + i * 420
    painel(d, x0, 140, x0 + 400, 640)
    d.text((x0 + 200, 162), titulo, font=fonte(25),
           fill=cor, anchor='ma')
    d.multiline_text((x0 + 200, 205), nota, font=fonte(21),
                     fill=BRANCO, anchor='ma',
                     align='center')
    por(im, sprite(spr[0], spr[1], 330, espelhar=spr[2]),
        x0 + 200, 615)
    if i < 2:
        d.text((x0 + 410, 380), '▶', font=fonte(34),
               fill=AMARELO, anchor='ma')
im.save(REND / '343-boneco-sequencia-fluxo.png')
print('renders 341-343 ok')
