#!/usr/bin/env python3
"""Opcoes 146-148: pose unica de assinatura por lutador
(pedido do Guigo 2026-12-17: "Faz cada um com uma pose
unica"). Renders-espelho com sprites reais, NAO captura.

Escala corrigida (faixa coerente 0.30.2): Darkness 1.02,
Batuta 1.06 = Mushi 1.06 (largura x0.88, menos musculoso),
Nuscas 1.00, Piu 1.00 (era 0.88 e encolhia), Alex 1.04,
Assombrado 1.05. Pes de todos na mesma linha do chao.
Sem overlay de expressao (sem rabisco), sem raposa, sem
bola roxa, sem computador do Nuscas, sem raio do Mushi.
"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os

RAIZ = os.path.join(os.path.dirname(__file__), '..')
A = os.path.join(RAIZ, 'app/src/main/assets')
W, H, CHAO, ALTURA = 1600, 900, 742, 560
ESC = {'guigo': 1.02, 'rodolpho': 1.06, 'nuscas': 1.00,
       'piu': 1.00, 'mushi': 1.06, 'alex': 1.04,
       'assombrado': 1.05}
LARG = {'rodolpho': 0.88}
# fator de altura da pose (mesma ideia do fatorPose do jogo;
# agachar fica mais baixo de proposito, sem encolher o corpo)
FATOR = {'idle': 1.0, 'idle2': 1.0, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria2': 1.0, 'especial2': 0.97,
         'soco2': 0.92, 'chute2': 0.96, 'agachar': 0.80,
         'bloquear': 0.97}
NOMES = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA',
         'nuscas': 'NUSCAS', 'piu': 'PIU', 'mushi': 'MUSHI',
         'alex': 'ALEX', 'assombrado': 'ASSOMBRADO'}
CORES = {'guigo': (192, 132, 252), 'rodolpho': (248, 113, 113),
         'nuscas': (74, 222, 128), 'piu': (56, 189, 248),
         'mushi': (248, 113, 113), 'alex': (251, 146, 60),
         'assombrado': (239, 68, 68)}

OPCOES = {
    'a': ('OPÇÃO A · PERSONALIDADE', [
        ('guigo', 'idle', 'Braços cruzados'),
        ('rodolpho', 'taunt2', 'Chifres do metal'),
        ('nuscas', 'taunt2', 'Pensando lento'),
        ('piu', 'taunt', 'Apontando e rindo'),
        ('mushi', 'taunt', 'Guarda de judô'),
        ('alex', 'taunt2', 'Aponta dramático'),
        ('assombrado', 'idle', 'Sombra que copia'),
    ]),
    'b': ('OPÇÃO B · ENTRADA TRIUNFAL', [
        ('guigo', 'vitoria2', 'Garras recolhidas'),
        ('rodolpho', 'vitoria2', 'Dois punhos pro alto'),
        ('nuscas', 'vitoria2', 'Punho erguido lento'),
        ('piu', 'vitoria2', 'Comemora pulando'),
        ('mushi', 'vitoria2', 'Punho do judô'),
        ('alex', 'vitoria2', 'Punho dramático'),
        ('assombrado', 'idle', 'Sombra que copia'),
    ]),
    'c': ('OPÇÃO C · GOLPE ASSINATURA', [
        ('guigo', 'especial2', 'Garras das trevas'),
        ('rodolpho', 'soco2', 'Punho pesado'),
        ('nuscas', 'chute2', 'Joelho do giro'),
        ('piu', 'soco2', 'Soco esforçado'),
        ('mushi', 'agachar', 'Base baixa de judô'),
        ('alex', 'especial2', 'Avanço baixo'),
        ('assombrado', 'idle', 'Sombra que copia'),
    ]),
}


def fonte(s):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, s) if os.path.exists(p) else \
        ImageFont.load_default()


def spr(ch, pose):
    pasta = 'guigo' if ch == 'assombrado' else ch
    im = Image.open(f'{A}/sprites/{pasta}/skin1/{pose}.png') \
        .convert('RGBA')
    h = round(ALTURA * ESC[ch] * FATOR.get(pose, 1.0))
    w = round(im.width * h / im.height * LARG.get(ch, 1.0))
    im = im.resize((w, h), Image.LANCZOS)
    if ch == 'assombrado':
        alfa = im.getchannel('A')
        sil = Image.new('RGBA', im.size, (8, 4, 16, 255))
        sil.putalpha(alfa)
        d = ImageDraw.Draw(sil)
        # olho vermelho de perfil (posicao aprox. da cabeca)
        ex, ey = round(w * 0.62), round(h * 0.10)
        d.ellipse([ex - 5, ey - 4, ex + 5, ey + 4],
                  fill=(255, 40, 40, 255))
        im = sil
    return im


def fundo():
    im = Image.open(f'{A}/cenarios/bar.png').convert('RGB')
    im = im.resize((W, H), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.4))
    im = Image.blend(im, Image.new('RGB', (W, H), (8, 4, 18)),
                     0.42).convert('RGBA')
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, CHAO, W, H], fill=(16, 9, 28, 242))
    d.line([0, CHAO, W, CHAO], fill=(168, 85, 247, 200), width=3)
    return im


def sombra(im, cx, larg):
    w, h = larg * 2, 34
    mask = Image.new('L', (w, h), 0)
    px = mask.load()
    for yy in range(h):
        for xx in range(w):
            dx = (xx - w / 2) / (w / 2)
            dy = (yy - h / 2) / (h / 2)
            px[xx, yy] = int(150 * max(0.0, 1 - math.hypot(dx, dy))
                             ** 1.6)
    preto = Image.new('RGBA', (w, h), (0, 0, 0, 255))
    preto.putalpha(mask)
    im.alpha_composite(preto, (int(cx - larg), CHAO - 14))


out = os.path.join(RAIZ, 'renders')
for letra, (titulo, elenco) in OPCOES.items():
    im = fundo()
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, 54), titulo, font=fonte(44),
           fill=(250, 204, 21), anchor='mm',
           stroke_width=3, stroke_fill=(10, 5, 20))
    d.text((W / 2, 102), 'Cada lutador com a sua pose única · '
           'escala corrigida, pés na mesma linha',
           font=fonte(24), fill=(230, 215, 255), anchor='mm')
    slot = W / len(elenco)
    medidas = []
    for i, (ch, pose, rotulo) in enumerate(elenco):
        cx = slot * (i + 0.5) + (36 if letra == 'c' and i == 0 else 0)
        s = spr(ch, pose)
        sombra(im, cx, max(70, s.width // 3))
        im.alpha_composite(s, (int(cx - s.width / 2),
                               int(CHAO - s.height)))
        medidas.append(f'{NOMES[ch]} {s.height}px')
        d.text((cx, CHAO + 34), NOMES[ch], font=fonte(27),
               fill=(255, 255, 255), anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
        d.text((cx, CHAO + 68), rotulo, font=fonte(18),
               fill=CORES[ch], anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
    d.text((W / 2, H - 30),
           'ESPELHO - Batuta do tamanho do Mushi, Piu sem '
           'encolher, ninguém cresce nem diminui de pose',
           font=fonte(20), fill=(220, 200, 255), anchor='mm')
    nome = {'a': '146-poses-assinatura-opcao-a.png',
            'b': '147-poses-assinatura-opcao-b.png',
            'c': '148-poses-assinatura-opcao-c.png'}[letra]
    im.convert('RGB').save(os.path.join(out, nome))
    print(nome, ' | '.join(medidas))
print('146-148 ok')
