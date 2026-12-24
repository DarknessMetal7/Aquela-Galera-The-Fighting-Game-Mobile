#!/usr/bin/env python3
"""Renders-espelho 160-167 (0.30.3, pedido do Guigo
2026-12-17): TODOS na mesma proporcao do Darkness
(alturaEscala 1.02 = 355px de idle na luta pra todos;
larguraEscala iguala a largura do idle a do Darkness,
162px na luta), Alex normal de camiseta comum (opcao
paleto poser separada, so render pra ele escolher) e
Darkness sempre de mao aberta em garra (overlay + trilhas
de 3 garras, nunca punho socando). Sprites reais do jogo,
NAO e captura do aparelho. Logo Opcao A/icone intocados,
sem raposa, sem bola roxa, Punho Sismico preservado."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os, sys

RAIZ = os.path.join(os.path.dirname(__file__), '..')
A = os.path.join(RAIZ, 'app/src/main/assets')
sys.path.insert(0, os.path.dirname(__file__))
from corrigir_alex_camiseta import mascara_camisa  # noqa: E402
import numpy as np  # noqa: E402
from scipy import ndimage  # noqa: E402

W, H, CHAO, ALTURA = 1600, 900, 742, 560
# Proporcao unica do Darkness (0.30.3)
ESC = 1.02
LARG = {'guigo': 1.0, 'rodolpho': 0.7336, 'nuscas': 0.8204,
        'piu': 0.8204, 'mushi': 0.7102, 'alex': 0.6931,
        'assombrado': 1.0}
FATOR = {'idle': 1.0, 'idle2': 1.0, 'taunt': 0.98,
         'taunt2': 0.98, 'vitoria2': 1.0, 'especial2': 0.97,
         'soco': 0.92, 'soco2': 0.92, 'chute': 0.96,
         'chute2': 0.96, 'agachar': 0.72, 'bloquear': 0.97,
         'especial': 0.97}
NOMES = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA',
         'nuscas': 'NUSCAS', 'piu': 'PIU', 'mushi': 'MUSHI',
         'alex': 'ALEX', 'assombrado': 'ASSOMBRADO'}
CORES = {'guigo': (192, 132, 252), 'rodolpho': (248, 113, 113),
         'nuscas': (74, 222, 128), 'piu': (56, 189, 248),
         'mushi': (248, 113, 113), 'alex': (251, 146, 60),
         'assombrado': (239, 68, 68)}
ELENCO = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi',
          'alex', 'assombrado']


def fonte(s):
    p = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    return ImageFont.truetype(p, s) if os.path.exists(p) else \
        ImageFont.load_default()


def spr(ch, pose, altura_base=ALTURA):
    pasta = 'guigo' if ch == 'assombrado' else ch
    im = Image.open(f'{A}/sprites/{pasta}/skin1/{pose}.png') \
        .convert('RGBA')
    h = round(altura_base * ESC * FATOR.get(pose, 1.0))
    w = round(im.width * h / im.height * LARG[ch])
    im = im.resize((w, h), Image.LANCZOS)
    if ch == 'assombrado':
        alfa = im.getchannel('A')
        sil = Image.new('RGBA', im.size, (8, 4, 16, 255))
        sil.putalpha(alfa)
        d = ImageDraw.Draw(sil)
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


def titulo(im, texto, sub):
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, 54), texto, font=fonte(44),
           fill=(250, 204, 21), anchor='mm',
           stroke_width=3, stroke_fill=(10, 5, 20))
    d.text((W / 2, 102), sub, font=fonte(24),
           fill=(230, 215, 255), anchor='mm')


def rodape(im, texto):
    d = ImageDraw.Draw(im, 'RGBA')
    d.text((W / 2, H - 30), texto, font=fonte(20),
           fill=(220, 200, 255), anchor='mm')


def mao_garra(tamanho=1.0):
    """Mao aberta em garra (espelho do overlay do jogo):
    palma + dedos abertos curvados + unhas roxas."""
    t = 220
    im = Image.new('RGBA', (t, t), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, 'RGBA')
    cx = cy = t // 2
    pele = (232, 190, 160, 255)
    contorno = (30, 16, 34, 255)
    dedos = [(-16, 40), (-5, 49), (5, 45), (16, 37), (23, 26)]
    for passada in (0, 1):
        for base_y, comp in dedos:
            bx, by = cx + 9, cy + base_y
            mx = cx + comp * 0.55
            my = cy + base_y * 1.15 + 5
            tx = cx + comp
            ty = cy + base_y * 1.25 + 14
            pts = []
            for i in range(13):
                u = i / 12
                x = (1 - u) ** 2 * bx + 2 * (1 - u) * u * mx + u * u * tx
                y = (1 - u) ** 2 * by + 2 * (1 - u) * u * my + u * u * ty
                pts.append((x, y))
            d.line(pts, fill=contorno if passada == 0 else pele,
                   width=15 if passada == 0 else 10, joint='curve')
            if passada == 1:
                ux, uy = tx + 13, ty + 7
                d.line([tx, ty, ux, uy], fill=(168, 85, 247, 255),
                       width=6)
                d.line([tx, ty, tx + (ux - tx) * 0.55,
                        ty + (uy - ty) * 0.55],
                       fill=(216, 180, 254, 255), width=3)
    d.ellipse([cx - 27, cy - 23, cx + 27, cy + 23], fill=contorno)
    d.ellipse([cx - 22, cy - 18, cx + 22, cy + 18], fill=pele)
    d.ellipse([cx - 16, cy + 2, cx + 18, cy + 17],
              fill=(198, 150, 118, 255))
    if tamanho != 1.0:
        im = im.resize((round(t * tamanho), round(t * tamanho)),
                       Image.LANCZOS)
    return im


def por_garra(im, cx, cy, angulo, tamanho=1.0):
    mao = mao_garra(tamanho * 0.62)  # tamanho real do jogo
    mao = mao.rotate(-angulo, resample=Image.BICUBIC, expand=True)
    im.alpha_composite(mao, (int(cx - mao.width / 2),
                             int(cy - mao.height / 2)))


def trilhas(im, cx, base, etapa=1, baixo=False):
    """Trilhas de 3 garras preto-roxo (espelho do jogo)."""
    altura = ALTURA * ESC
    esc = altura / 355.0
    if baixo:
        geo = (38, -0.28, 120, -0.32, 156, -0.16)
    elif etapa == 3:
        geo = (44, -0.44, 152, -0.56, 126, -0.92)
    elif etapa == 2:
        geo = (38, -0.54, 108, -0.68, 156, -0.86)
    else:
        geo = (38, -0.88, 145, -0.84, 148, -0.56)
    d = ImageDraw.Draw(im, 'RGBA')
    for dxg, dyg in [(-13, -0.038), (0, 0), (13, 0.038)]:
        x0 = cx + (geo[0] + dxg) * esc
        y0 = base + (geo[1] + dyg) * altura
        xc = cx + (geo[2] + dxg) * esc
        yc = base + (geo[3] + dyg) * altura
        x1 = cx + (geo[4] + dxg * 0.6) * esc
        y1 = base + (geo[5] + dyg) * altura
        pts = []
        for i in range(25):
            u = i / 24
            pts.append(((1 - u) ** 2 * x0 + 2 * (1 - u) * u * xc
                        + u * u * x1,
                        (1 - u) ** 2 * y0 + 2 * (1 - u) * u * yc
                        + u * u * y1))
        for larg, cor in [(15, (18, 4, 34, 235)),
                          (9, (124, 58, 237, 235)),
                          (4, (216, 180, 254, 235))]:
            d.line(pts, fill=cor, width=larg, joint='curve')


def alex_paleto(pose):
    """Opcao paleto poser (SO render): mesma mascara da
    camisa vira paleto escuro + camisa branca em V + lapela."""
    im = np.array(Image.open(
        f'{A}/sprites/alex/skin1/{pose}.png').convert('RGBA')
    ).astype(float)
    keep = mascara_camisa(im)
    lum = im[:, :, :3].mean(2)
    blur = ndimage.gaussian_filter(lum, 10)
    fator = np.clip(0.55 + 0.55 * blur / 220.0, 0.55, 1.15)
    base = np.array([44., 40., 66.])  # paleto azul-roxo poser
    for c in range(3):
        im[:, :, c] = np.where(keep, base[c] * fator, im[:, :, c])
    out = Image.fromarray(np.clip(im, 0, 255).astype('uint8'),
                          'RGBA')
    ys, xs = np.where(keep)
    if len(xs):
        x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
        cxm = (x0 + x1) / 2
        larg = x1 - x0
        d = ImageDraw.Draw(out, 'RGBA')
        # Camisa branca em V estreito + lapelas + lenco
        alt = y1 - y0
        topo = y0 + alt * 0.07
        fundo_v = y0 + alt * 0.40
        d.polygon([(cxm - larg * 0.085, topo),
                   (cxm + larg * 0.085, topo),
                   (cxm, fundo_v)],
                  fill=(232, 232, 238, 255))
        # Lapelas mais claras que o paleto
        d.polygon([(cxm - larg * 0.20, topo),
                   (cxm - larg * 0.085, topo),
                   (cxm, fundo_v),
                   (cxm - larg * 0.13, y0 + alt * 0.30)],
                  fill=(66, 60, 96, 255))
        d.polygon([(cxm + larg * 0.20, topo),
                   (cxm + larg * 0.085, topo),
                   (cxm, fundo_v),
                   (cxm + larg * 0.13, y0 + alt * 0.30)],
                  fill=(66, 60, 96, 255))
        # Gravata roxa fina do poser dentro do V
        d.polygon([(cxm - larg * 0.022, topo + 2),
                   (cxm + larg * 0.022, topo + 2),
                   (cxm + larg * 0.012, fundo_v - 2),
                   (cxm, fundo_v + alt * 0.03),
                   (cxm - larg * 0.012, fundo_v - 2)],
                  fill=(124, 58, 237, 255))
        # Botoes do paleto abaixo do V
        for fy in (0.52, 0.66):
            by = y0 + alt * fy
            d.ellipse([cxm - 4, by - 4, cxm + 4, by + 4],
                      fill=(18, 16, 30, 255))
        d.polygon([(cxm - larg * 0.30, y0 + alt * 0.34),
                   (cxm - larg * 0.19, y0 + alt * 0.34),
                   (cxm - larg * 0.245, y0 + alt * 0.43)],
                  fill=(249, 115, 22, 255))
    h = round(ALTURA * ESC * FATOR.get(pose, 1.0))
    w = round(out.width * h / out.height * LARG['alex'])
    return out.resize((w, h), Image.LANCZOS)


out = os.path.join(RAIZ, 'renders')
os.makedirs(out, exist_ok=True)

# 149: elenco medido, todos na proporcao do Darkness
im = fundo()
titulo(im, 'TODOS NA PROPORÇÃO DO DARKNESS',
       'Mesma altura e mesma largura pra turma toda · pés na mesma linha')
d = ImageDraw.Draw(im, 'RGBA')
slot = W / len(ELENCO)
medidas = []
for i, ch in enumerate(ELENCO):
    cx = slot * (i + 0.5)
    s = spr(ch, 'idle')
    sombra(im, cx, max(70, s.width // 3))
    im.alpha_composite(s, (int(cx - s.width / 2),
                           int(CHAO - s.height)))
    topo = CHAO - s.height
    d.line([cx - s.width / 2, topo - 16, cx + s.width / 2,
            topo - 16], fill=(250, 204, 21, 255), width=3)
    d.text((cx, topo - 40), '355px', font=fonte(24),
           fill=(125, 211, 252), anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
    d.text((cx, CHAO + 34), NOMES[ch], font=fonte(27),
           fill=(255, 255, 255), anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
    d.text((cx, CHAO + 68), '162px de largura', font=fonte(18),
           fill=CORES[ch], anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
    medidas.append(f'{NOMES[ch]} {s.width}x{s.height}')
rodape(im, 'ESPELHO 0.30.3 - altura 355px e largura 162px no idle pra todos (medida real da luta)')
im.convert('RGB').save(os.path.join(
    out, '160-elenco-proporcao-darkness-medido.png'))
print('149', ' | '.join(medidas))

# 150-152: poses assinatura A/B/C na nova proporcao
OPCOES = {
    'a': ('OPÇÃO A · PERSONALIDADE', '161-poses-assinatura-a-proporcao-darkness.png', [
        ('guigo', 'idle', 'Braços cruzados'),
        ('rodolpho', 'taunt2', 'Chifres do metal'),
        ('nuscas', 'taunt2', 'Pensando lento'),
        ('piu', 'taunt', 'Apontando e rindo'),
        ('mushi', 'taunt', 'Guarda de judô'),
        ('alex', 'taunt2', 'Aponta dramático'),
        ('assombrado', 'idle', 'Sombra que copia')]),
    'b': ('OPÇÃO B · ENTRADA TRIUNFAL', '162-poses-assinatura-b-proporcao-darkness.png', [
        ('guigo', 'vitoria2', 'Garras recolhidas'),
        ('rodolpho', 'vitoria2', 'Dois punhos pro alto'),
        ('nuscas', 'vitoria2', 'Punho erguido lento'),
        ('piu', 'vitoria2', 'Comemora pulando'),
        ('mushi', 'vitoria2', 'Punho do judô'),
        ('alex', 'vitoria2', 'Punho dramático'),
        ('assombrado', 'idle', 'Sombra que copia')]),
    'c': ('OPÇÃO C · GOLPE ASSINATURA', '163-poses-assinatura-c-proporcao-darkness.png', [
        ('guigo', 'especial2', 'Garra aberta'),
        ('rodolpho', 'soco2', 'Punho pesado'),
        ('nuscas', 'chute2', 'Joelho do giro'),
        ('piu', 'soco2', 'Soco esforçado'),
        ('mushi', 'agachar', 'Base baixa de judô'),
        ('alex', 'especial2', 'Avanço baixo'),
        ('assombrado', 'idle', 'Sombra que copia')]),
}
for letra, (tit, nome, elenco) in OPCOES.items():
    im = fundo()
    titulo(im, tit, 'Nova proporção do Darkness pra todos · Alex de camiseta comum')
    d = ImageDraw.Draw(im, 'RGBA')
    slot = W / len(elenco)
    for i, (ch, pose, rotulo) in enumerate(elenco):
        cx = slot * (i + 0.5) + (36 if letra == 'c' and i == 0 else 0)
        s = spr(ch, pose)
        sombra(im, cx, max(70, s.width // 3))
        im.alpha_composite(s, (int(cx - s.width / 2),
                               int(CHAO - s.height)))
        if ch == 'guigo' and letra == 'c':
            garra_c = cx  # desenhada depois, por cima de todos
        d.text((cx, CHAO + 34), NOMES[ch], font=fonte(27),
               fill=(255, 255, 255), anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
        d.text((cx, CHAO + 68), rotulo, font=fonte(18),
               fill=CORES[ch], anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
    if letra == 'c':
        altura = ALTURA * ESC
        por_garra(im, garra_c + 66 * altura / 355,
                  CHAO - altura * 0.58, -10, 1.0)
    rodape(im, 'ESPELHO 0.30.3 - mesma altura/largura do Darkness, ninguém maior nem mais musculoso')
    im.convert('RGB').save(os.path.join(out, nome))
    print(nome)

# 153: Alex opcao camiseta comum (aplicada no jogo)
# 154: Alex opcao paleto poser (so render, pra escolher)
for nome, tit, sub, paleto in [
        ('164-alex-opcao-camiseta-comum.png',
         'ALEX · OPÇÃO 1 · CAMISETA COMUM',
         'Normal, sem camisa de metal · já aplicada no jogo', False),
        ('165-alex-opcao-paleto-poser.png',
         'ALEX · OPÇÃO 2 · PALETÓ POSER',
         'Só render pra escolher · ainda não está no jogo', True)]:
    im = fundo()
    titulo(im, tit, sub)
    d = ImageDraw.Draw(im, 'RGBA')
    poses = [('idle', 'Guarda'), ('soco', 'Soco preciso'),
             ('taunt2', 'Aponta dramático'),
             ('vitoria2', 'Vitória')]
    slot = W / len(poses)
    for i, (pose, rotulo) in enumerate(poses):
        cx = slot * (i + 0.5)
        s = alex_paleto(pose) if paleto else spr('alex', pose)
        sombra(im, cx, max(70, s.width // 3))
        im.alpha_composite(s, (int(cx - s.width / 2),
                               int(CHAO - s.height)))
        d.text((cx, CHAO + 34), 'ALEX', font=fonte(27),
               fill=(255, 255, 255), anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
        d.text((cx, CHAO + 68), rotulo, font=fonte(18),
               fill=CORES['alex'], anchor='mm',
               stroke_width=2, stroke_fill=(10, 5, 20))
    rodape(im, 'ESPELHO 0.30.3 - Alex na proporção do Darkness, rosto e bandana dele')
    im.convert('RGB').save(os.path.join(out, nome))
    print(nome)

# 155: Darkness mao aberta em garra, pose a pose
im = fundo()
titulo(im, 'DARKNESS · MÃO ABERTA EM GARRA',
       'Arranhando sempre · nunca punho socando')
d = ImageDraw.Draw(im, 'RGBA')
altura = ALTURA * ESC
esc = altura / 355.0
quadros = [
    ('soco', 'Rasgo descendente', 1, False,
     [(82, 0.77, 35, 1.1), (-84, 0.67, -140, 0.85)]),
    ('soco', 'Rasgo cruzado', 2, False,
     [(82, 0.77, -25, 1.1), (-84, 0.67, -140, 0.85)]),
    ('especial', 'Gancho das trevas', 3, False,
     [(60, 0.71, -50, 1.1)]),
    ('soco2', 'Antecipação · duas garras', 0, False,
     [(96, 0.54, -20, 0.95), (-40, 0.80, -140, 0.9)]),
]
slot = W / len(quadros)
for i, (pose, rotulo, etapa, baixo, maos) in enumerate(quadros):
    cx = slot * (i + 0.5)
    s = spr('guigo', pose)
    sombra(im, cx, max(70, s.width // 3))
    im.alpha_composite(s, (int(cx - s.width / 2),
                           int(CHAO - s.height)))
    if etapa:
        trilhas(im, cx, CHAO, etapa, baixo)
    for ax, ay, ang, tam in maos:
        por_garra(im, cx + ax * esc, CHAO - altura * ay, ang, tam)
    d.text((cx, CHAO + 34), 'DARKNESS', font=fonte(27),
           fill=(255, 255, 255), anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
    d.text((cx, CHAO + 68), rotulo, font=fonte(18),
           fill=CORES['guigo'], anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
rodape(im, 'ESPELHO 0.30.3 - garra aberta sobre o punho do sprite + trilhas de 3 garras')
im.convert('RGB').save(os.path.join(
    out, '166-darkness-mao-aberta-garra.png'))
print('166 ok')

# 156: luta espelho Darkness garra x Alex camiseta comum
im = fundo()
titulo(im, 'DARKNESS x ALEX · NOVA PROPORÇÃO',
       'Garra aberta arranhando · Alex normal de camiseta comum')
d = ImageDraw.Draw(im, 'RGBA')
cx1, cx2 = 520, 1080
s1 = spr('guigo', 'soco')
sombra(im, cx1, 90)
im.alpha_composite(s1, (int(cx1 - s1.width / 2),
                        int(CHAO - s1.height)))
trilhas(im, cx1, CHAO, 1)
por_garra(im, cx1 + 82 * esc, CHAO - altura * 0.77, 35, 1.1)
por_garra(im, cx1 - 84 * esc, CHAO - altura * 0.67, -140, 0.85)
s2 = spr('alex', 'idle').transpose(Image.FLIP_LEFT_RIGHT)
sombra(im, cx2, 90)
im.alpha_composite(s2, (int(cx2 - s2.width / 2),
                        int(CHAO - s2.height)))
for cx, nome, rotulo, cor in [
        (cx1, 'DARKNESS', 'Rasgo de garra', CORES['guigo']),
        (cx2, 'ALEX', 'Guarda', CORES['alex'])]:
    d.text((cx, CHAO + 34), nome, font=fonte(27),
           fill=(255, 255, 255), anchor='mm',
           stroke_width=2, stroke_fill=(10, 5, 20))
    d.text((cx, CHAO + 68), rotulo, font=fonte(18), fill=cor,
           anchor='mm', stroke_width=2, stroke_fill=(10, 5, 20))
rodape(im, 'ESPELHO 0.30.3 - os dois com 355px de altura e 162px de largura no idle')
im.convert('RGB').save(os.path.join(
    out, '167-luta-darkness-garra-alex-camiseta.png'))
print('167 ok')
print('160-167 ok')
