#!/usr/bin/env python3
"""Renders-espelho 557-559 da 0.148.0 (CPU le o
relogio do MAX do oponente). Espelho desenhado
com os sprites reais, NAO e captura do aparelho.
Guardados em renders/, nao mostrar (Regra das
3 imagens a cada 3 horas)."""
import pathlib
import random

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FONTE = '/usr/share/fonts/truetype/dejavu/' \
        'DejaVuSans-Bold.ttf'
W, H = 960, 540


def fonte(tam):
    return ImageFont.truetype(FONTE, tam)


def fundo():
    img = Image.new('RGB', (W, H), (16, 4, 38))
    d = ImageDraw.Draw(img, 'RGBA')
    rng = random.Random(7)
    for _ in range(90):
        x, y = rng.randrange(W), rng.randrange(300)
        d.point((x, y), fill=(200, 190, 255, 160))
    # lua
    d.ellipse([892, 86, 952, 146], fill=(235, 238, 250))
    d.ellipse([876, 76, 932, 132], fill=(16, 4, 38))
    # predios
    for x, larg, alt in [(0, 110, 210), (110, 120, 260),
                         (760, 110, 250), (870, 90, 200)]:
        d.rectangle([x, 470 - alt, x + larg, 470],
                    fill=(30, 16, 58))
        for wy in range(470 - alt + 18, 450, 34):
            for wx in range(x + 14, x + larg - 18, 34):
                d.rectangle([wx, wy, wx + 16, wy + 20],
                            fill=(120, 96, 40))
    d.rectangle([0, 470, W, H], fill=(10, 2, 26))
    d.line([0, 470, W, 470], fill=(140, 80, 255),
           width=2)
    return img, d


def hud(d, nome1, pct1, nome2, pct2, timer='60'):
    for x0, pct, cor in [(70, pct1, (255, 210, 60)),
                         (570, pct2, (255, 120, 120))]:
        d.rounded_rectangle([x0, 28, x0 + 320, 52],
                            6, outline=(255, 255, 255),
                            width=3)
        d.rounded_rectangle(
            [x0 + 4, 32, x0 + 4 + 312 * pct / 100, 48],
            4, fill=cor)
    d.text((480, 40), timer, font=fonte(40),
           fill=(255, 210, 60), anchor='mm')
    d.text((70, 72), f'▲ {nome1} {pct1}%',
           font=fonte(20), fill=(255, 255, 255))
    d.text((890, 72), f'■ {nome2} {pct2}%',
           font=fonte(20), fill=(255, 255, 255),
           anchor='ra')


def lutador(img, caminho, cx, altura=300, espelha=False):
    sp = Image.open(SPR / caminho).convert('RGBA')
    esc = altura / sp.height
    sp = sp.resize((int(sp.width * esc), altura))
    if espelha:
        sp = sp.transpose(Image.FLIP_LEFT_RIGHT)
    img.paste(sp, (int(cx - sp.width / 2), 470 - altura),
              sp)


def titulo(d, linha1, linha2):
    d.text((480, 118), linha1, font=fonte(30),
           fill=(255, 210, 60), anchor='mm')
    d.text((480, 152), linha2, font=fonte(21),
           fill=(80, 255, 170), anchor='mm')


def etiqueta(d, texto, cx=480, cy=262):
    f = fonte(18)
    larg = d.textlength(texto, font=f) + 28
    d.rounded_rectangle([cx - larg / 2, cy - 17,
                         cx + larg / 2, cy + 17], 14,
                        fill=(40, 10, 80, 220),
                        outline=(180, 120, 255), width=2)
    d.text((cx, cy), texto, font=f,
           fill=(255, 255, 255), anchor='mm')


def rodape(d, texto):
    d.rounded_rectangle([36, 488, W - 36, 528], 12,
                        outline=(255, 190, 40), width=2)
    d.text((480, 508), texto, font=fonte(20),
           fill=(255, 210, 90), anchor='mm')


def aura_max(d, cx):
    d.ellipse([cx - 95, 180, cx + 95, 475],
              outline=(255, 170, 40), width=4)
    d.ellipse([cx - 80, 195, cx + 80, 475],
              outline=(255, 220, 120), width=2)


# 557 espera de longe contra janela cheia
img, d = fundo()
hud(d, 'DARKNESS', 82, 'NUSCAS', 64)
titulo(d, 'CPU LÊ O RELÓGIO DO MAX (0.148.0)',
       'janela cheia de longe: ela espera passar')
aura_max(d, 270)
lutador(img, 'guigo/skin1/idle.png', 270)
lutador(img, 'nuscas/skin1/bloquear.png', 700,
        altura=270, espelha=True)
etiqueta(d, 'MAX DELE 6s · JANELA CHEIA (NÍVEL 2)')
rodape(d, 'longe aproxima 213→76/400 (planta na guarda)')
img.save(RAIZ / 'renders/557-cpu-max-oponente-espera.png')

# 558 expirando: volta a entrar, nao responde MAX
img, d = fundo()
hud(d, 'PIU', 58, 'ALEX', 71)
titulo(d, 'MAX EXPIRANDO: ELA VOLTA A ENTRAR',
       'e não liga o MAX dela pra responder')
aura_max(d, 195)
lutador(img, 'piu/skin1/p_rastro.png', 300)
lutador(img, 'alex/skin1/idle.png', 690, espelha=True)
etiqueta(d, 'MAX DELE 2s · EXPIRANDO (NÍVEL 1)')
rodape(d, 'perto risco 46→112/400 · MAX-resposta 257→211')
img.save(RAIZ /
         'renders/558-cpu-max-oponente-expirando.png')

# 559 matriz antes/depois
img, d = fundo()
titulo(d, 'RELÓGIO DO MAX: ANTES → DEPOIS (0.148.0)',
       'mesmas sementes, difícil, de 400 planos')
linhas = [
    ('risco de perto (MAX 8s/3s/0,5s)',
     '46/46/46', '46/112/112'),
    ('aproxima de longe (8s/3s/0,5s)',
     '213/213/213', '76/251/251'),
    ('MAX-resposta (8s/3s/0,5s)',
     '257/257/257', '257/211/211'),
    ('desespero de longe (MAX cheio)',
     '213', '213 (não espera)'),
    ('super+MAX cheio (ameaça)',
     '2', '3 (teto)'),
]
y = 205
for rotulo, antes, depois in linhas:
    d.text((90, y), rotulo, font=fonte(19),
           fill=(255, 255, 255))
    d.text((560, y), antes, font=fonte(19),
           fill=(255, 150, 150), anchor='ma')
    d.text((700, y), '→', font=fonte(19),
           fill=(255, 210, 60), anchor='ma')
    d.text((730, y), depois, font=fonte(19),
           fill=(120, 255, 190))
    y += 46
rodape(d, 'só decisão da CPU · frame data/dano intactos')
img.save(RAIZ / 'renders/559-cpu-max-oponente-matriz.png')
print('renders 557-559 gerados')
