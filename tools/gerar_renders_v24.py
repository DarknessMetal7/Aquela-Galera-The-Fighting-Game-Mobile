#!/usr/bin/env python3
"""Renders-espelho 0.24.0 (nao e captura de aparelho): personagens de
volta a arte anterior v22 (~440px, assets reais), magia do Darkness
como chama/garra das trevas alongada (sem bola roxa) e Batuta mais
alto (alturaEscala 1.20). Cenario pixel da 0.23.0 mantido."""
from PIL import Image, ImageDraw, ImageFont
import math, os

RAIZ = os.path.join(os.path.dirname(__file__), '..')
A = os.path.join(RAIZ, 'app/src/main/assets')
CHAO = 474
ALTURA = 348

def fonte(s):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()

def spr(ch, pose, esc, fator=1.0, flip=False):
    im = Image.open(f'{A}/sprites/{ch}/skin1/{pose}.png').convert('RGBA')
    h = round(ALTURA * esc * fator)
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def fundo():
    im = Image.open(f'{A}/cenarios/bar.png').convert('RGB').resize((960, 540), Image.NEAREST)
    veil = Image.new('RGB', (960, 540), (8, 4, 18))
    im = Image.blend(im, veil, 0.35).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, CHAO, 960, 540], fill=(18, 10, 30, 235))
    d.line([0, CHAO, 960, CHAO], fill=(168, 85, 247), width=3)
    return im

def quad(p0, p1, p2, n=14):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append(((1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0],
                    (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]))
    return pts

def chama(d, x, cy, dir=1, escala=1.0):
    """Mesma geometria/cores de desenharChamaTrevas (MainActivity)."""
    def P(vx, vy): return (x + dir * vx * escala, cy + vy * escala)
    for ponta, dy, g in [(-92, -13, 7), (-104, 1, 9), (-84, 14, 6)]:
        pts = quad(P(-18, dy-g), P(-52, dy-g*0.4), P(ponta, dy))
        pts += quad(P(ponta, dy), P(-50, dy+g*0.7), P(-16, dy+g))
        d.polygon(pts, fill=(88, 28, 135, 120))
    def corpo(esc, cor):
        seg = [((52,0),(30,-11),(16,-20)), ((16,-20),(11,-17),(6,-14)),
               ((6,-14),(-10,-20),(-26,-23)), ((-26,-23),(-24,-17),(-22,-12)),
               ((-22,-12),(-42,-8),(-62,2)), ((-62,2),(-42,9),(-24,12)),
               ((-24,12),(-26,17),(-28,22)), ((-28,22),(-10,17),(4,13)),
               ((4,13),(9,16),(14,20)), ((14,20),(30,10),(52,0))]
        pts = []
        for a, b, c in seg:
            pts += quad(P(a[0]*esc, a[1]*esc), P(b[0]*esc, b[1]*esc),
                        P(c[0]*esc, c[1]*esc))
        d.polygon(pts, fill=cor)
    corpo(1.0, (18, 4, 34, 255))
    corpo(0.78, (88, 28, 135, 255))
    corpo(0.55, (124, 58, 237, 255))
    pts = quad(P(40,0), P(8,-8), P(-30,1)) + quad(P(-30,1), P(6,7), P(40,0))
    d.polygon(pts, fill=(216, 180, 254, 255))
    pts = quad(P(38,0), P(14,-3.5), P(-8,0.5)) + quad(P(-8,0.5), P(14,3), P(38,0))
    d.polygon(pts, fill=(255, 255, 255, 255))
    for dy, comp in [(-15, 27), (0, 34), (15, 27)]:
        pts = quad(P(12, dy*0.55), P(12+comp*0.6, dy), P(12+comp, dy*1.2))
        d.line(pts, fill=(192, 132, 252, 220), width=max(2, round(4.5*escala)))

def sombra(d, cx):
    d.ellipse([cx-70, CHAO-8, cx+70, CHAO+10], fill=(0, 0, 0, 140))

def hud(d, nome1, nome2):
    d.rectangle([24, 18, 424, 40], fill=(40, 8, 18), outline=(250, 204, 21), width=2)
    d.rectangle([24, 18, 24+330, 40], fill=(60, 220, 60))
    d.rectangle([536, 18, 936, 40], fill=(40, 8, 18), outline=(250, 204, 21), width=2)
    d.rectangle([936-260, 18, 936, 40], fill=(60, 220, 60))
    d.rectangle([448, 12, 512, 56], fill=(10, 6, 20), outline=(250, 204, 21), width=2)
    d.text((480, 34), '87', font=fonte(30), fill=(255, 255, 255), anchor='mm')
    d.text((24, 46), nome1, font=fonte(22), fill=(255, 255, 255))
    d.text((936, 46), nome2, font=fonte(22), fill=(255, 255, 255), anchor='ra')

if __name__ == '__main__':
    out = os.path.join(RAIZ, 'renders')
    # 76: Darkness soltando a chama/garra (arte v22) no Batuta mais alto
    im = fundo(); d = ImageDraw.Draw(im, 'RGBA')
    sombra(d, 270); sombra(d, 700)
    dk = spr('guigo', 'especial', 1.02, fator=0.97)
    im.alpha_composite(dk, (270 - dk.width//2, CHAO - dk.height))
    bt = spr('rodolpho', 'idle', 1.20, flip=True)
    im.alpha_composite(bt, (700 - bt.width//2, CHAO - bt.height))
    # rastro de particulas atras da chama (como atualizarProjeteis)
    for i, (px_, py_) in enumerate([(408, 300), (428, 316), (448, 296), (466, 310)]):
        d.rectangle([px_-3, py_-3, px_+3, py_+3], fill=(124, 58, 237, 200))
    chama(d, 520, 306, dir=1)
    hud(d, 'DARKNESS', 'BATUTA')
    d.text((24, 512), 'ESPELHO 0.24.0 - arte v22 de volta | magia = chama/garra das trevas (sem bola roxa) | Batuta 1,20',
           font=fonte(16), fill=(220, 200, 255))
    im.convert('RGB').save(os.path.join(out, '76-magia-chama-garra-v22.png'))

    # 77: comparativo de altura, pes na mesma linha do chao
    im = fundo(); d = ImageDraw.Draw(im, 'RGBA')
    sombra(d, 300); sombra(d, 660)
    dk = spr('guigo', 'idle', 1.02)
    im.alpha_composite(dk, (300 - dk.width//2, CHAO - dk.height))
    bt = spr('rodolpho', 'idle', 1.20, flip=True)
    im.alpha_composite(bt, (660 - bt.width//2, CHAO - bt.height))
    def tracejada(y, cor, rotulo):
        for x in range(196, 900, 26):
            d.line([x, y, x+15, y], fill=cor, width=2)
        d.rectangle([18, y-11, 192, y+11], fill=(10, 5, 22, 210))
        d.text((24, y), rotulo, font=fonte(14), fill=cor, anchor='lm')
    tracejada(CHAO - round(ALTURA*1.02), (216, 180, 254, 255), 'Darkness')
    tracejada(CHAO - round(ALTURA*1.12), (250, 204, 21, 220), 'Batuta antes 1,12')
    tracejada(CHAO - round(ALTURA*1.20), (248, 113, 113, 255), 'Batuta agora 1,20')
    hud(d, '', 'BATUTA')
    d.text((24, 512), 'ESPELHO 0.24.0 - Batuta um pouco mais alto, pes no chao (arte v22)',
           font=fonte(16), fill=(220, 200, 255))
    im.convert('RGB').save(os.path.join(out, '77-batuta-mais-alto-v22.png'))
    print('renders 76/77 ok', dk.size, bt.size)
