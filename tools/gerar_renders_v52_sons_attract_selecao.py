#!/usr/bin/env python3
"""Renders-espelho 270-272 de sons/attract/selecao 0.52.0.

Espelha em Python as telas do MainActivity.kt (960x540):
270 selecao nova (grade 32 sem esticar + estilo/comando),
271 attract (demo CPU x CPU, toque para jogar),
272 painel dos sons novos (formas de onda dos motivos).
Sprites/cenario reais do jogo. ESPELHO: nao e captura.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
SAIDA = RAIZ / 'renders'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (139, 92, 246); OURO = (250, 204, 21); LILAS = (216, 180, 254)
VERM = (248, 113, 113)

LUT = [('guigo', 'DARKNESS', 'Of The Moon · Garras das Trevas',
        'GARRAS: rasgos em sequência', (0.32, 0.76)),
       ('rodolpho', 'BATUTA', 'O Barbudo · Força Bruta',
        'SÍSMICO: onda no chão + ombrada', (0.50, 0.88)),
       ('nuscas', 'NUSCAS', 'Samambaia · Giro Rápido',
        'GIRO: avança girando, troca de lado', (0.42, 0.82)),
       ('piu', 'PIU', 'Pói Pangua · Esforçado',
        'RODADO: chute rodado que avança', (0.42, 0.90)),
       ('mushi', 'MUSHI', 'Sales Mushimba · Judô',
        'AGARRÃO: projeções de judô de perto', (0.44, 0.86)),
       ('alex', 'ALEX', 'Freire · Preciso',
        'AVANÇO: some e ataca pelas costas', (0.54, 0.96))]


def fonte(t, bold=True):
    return ImageFont.truetype(FB if bold else FR, t)


def texto(d, s, x, y, t, cor, bold=True, ancora='ma'):
    d.text((x + 2, y + 2), s, font=fonte(t, bold), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(t, bold), fill=cor, anchor=ancora)


def fundo_noite(img):
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(27):
        f = i / 27
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(10 + 16 * f), int(6 + 8 * f),
                          int(34 - 14 * f)))
    for i in range(90):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 300
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(220, 228, 255, 180))
    halo = Image.new('RGBA', (960, 540))
    ImageDraw.Draw(halo).ellipse([670, 40, 826, 196],
                                 fill=(168, 85, 247, 46))
    img.alpha_composite(halo)
    d.ellipse([702, 72, 794, 164], fill=(232, 224, 252))
    d.ellipse([727, 53, 745, 71], fill=(202, 188, 238))
    return d


def painel(d, x0, y0, x1, y1, destaque=False, corte=16):
    pts = [(x0 + corte, y0), (x1, y0), (x1 - corte, y1), (x0, y1)]
    d.polygon(pts, fill=(24, 12, 44, 235))
    d.line(pts + [pts[0]], fill=OURO if destaque else ROXO, width=3)


def sprite(img, quem, pose, cx, base, altura, flip=False,
           largura_fator=0.82):
    im = Image.open(SPR / quem / 'skin1' / f'{pose}.png').convert('RGBA')
    larg = int(altura * im.width / im.height * largura_fator)
    im = im.resize((larg, altura), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(im, (int(cx - larg / 2), int(base - altura)))


def rotulo(d, s):
    d.rectangle([0, 514, 960, 540], fill=(0, 0, 0, 205))
    texto(d, s, 480, 519, 15, OURO)


def celula(img, d, lut, r):
    d.rectangle(r, fill=(24, 10, 46))
    if lut is None:
        d.rectangle(r, outline=(180, 190, 255, 140), width=2)
        texto(d, '?', (r[0] + r[2]) / 2, r[1] + 14, 30,
              (167, 139, 250))
        return
    pasta, _, _, _, (fx0, fx1) = lut
    im = Image.open(SPR / pasta / 'skin1/idle.png').convert('RGBA')
    dst_w, dst_h = r[2] - r[0] - 2, r[3] - r[1] - 2
    src_h = int(im.height * 0.42)
    src_w = min(int(src_h * dst_w / dst_h), im.width)
    centro = int(im.width * (fx0 + fx1) / 2)
    x0 = max(0, min(im.width - src_w, centro - src_w // 2))
    rec = im.crop((x0, 0, x0 + src_w, src_h)).resize(
        (dst_w, dst_h), Image.LANCZOS)
    img.alpha_composite(rec, (r[0] + 1, r[1] + 1))
    d.rectangle(r, outline=(220, 228, 255), width=2)


def achatar(img):
    fundo = Image.new('RGBA', img.size, (8, 5, 20, 255))
    fundo.alpha_composite(img)
    return fundo.convert('RGB')


def selecao():
    img = Image.new('RGBA', (960, 540), (8, 5, 20, 255))
    d = fundo_noite(img)
    for hx in (300, 480, 660):
        d.polygon([(hx, 66), (hx - 115, 435), (hx + 115, 435)],
                  fill=(125, 211, 252, 26))
        d.ellipse([hx - 15, 67, hx + 15, 97], fill=(205, 242, 255))
    d.ellipse([16, 66, 260, 524], fill=(168, 85, 247, 60))
    d.ellipse([700, 66, 944, 524], fill=(239, 68, 68, 50))
    sprite(img, 'guigo', 'idle', 138, 542, 470)
    sprite(img, 'mushi', 'idle', 822, 542, 470, flip=True)
    painel(d, 424, 8, 536, 38, corte=10)
    texto(d, '≡ VOLTAR', 480, 13, 17, (255, 255, 255))
    d.ellipse([456, 56, 480, 76], outline=(165, 220, 255), width=4)
    d.ellipse([480, 56, 504, 76], outline=(165, 220, 255), width=4)
    texto(d, 'ARCADE SOLO · ESCOLHA O 1º DO SEU TIME', 480, 86, 15,
          LILAS, bold=False)
    texto(d, '1P', 14, 8, 15, OURO, ancora='la')
    texto(d, 'Trevas Profundas', 250, 9, 13, LILAS, bold=False,
          ancora='ra')
    d.rectangle([14, 30, 250, 52], fill=OURO)
    texto(d, 'DARKNESS', 132, 32, 16, (30, 16, 8))
    texto(d, 'sorteada', 710, 9, 13, LILAS, bold=False, ancora='la')
    texto(d, '2P', 946, 8, 15, VERM, ancora='ra')
    d.rectangle([710, 30, 946, 52], fill=(220, 38, 38))
    texto(d, 'TIME DA CPU', 828, 32, 16, (255, 255, 255))
    painel(d, 6, 408, 270, 452, destaque=True)
    painel(d, 690, 408, 954, 452)
    texto(d, 'DARKNESS', 138, 414, 36, (255, 255, 255))
    texto(d, 'TIME DA CPU', 822, 418, 30, (255, 255, 255))
    texto(d, LUT[0][2], 138, 454, 14, LILAS, bold=False)
    texto(d, 'times da escada + chefão no final', 822, 454, 14,
          LILAS, bold=False)
    texto(d, LUT[0][3], 138, 474, 12, OURO, bold=False)
    texto(d, 'Darkness penúltimo · Assombrado chefão', 822, 474,
          12, (248, 180, 180), bold=False)
    indice = 0
    for linha, colunas in enumerate([6, 10, 10, 6]):
        larg = colunas * 38 + (colunas - 1) * 2
        x0 = 480 - larg // 2
        y0 = 150 + linha * 66
        for coluna in range(colunas):
            r = [x0 + coluna * 40, y0, x0 + coluna * 40 + 38,
                 y0 + 64]
            celula(img, d, LUT[indice] if indice < 6 else None, r)
            if indice == 0:
                d.rectangle([r[0] - 2, r[1] - 2, r[2] + 2, r[3] + 2],
                            outline=OURO, width=4)
                d.rectangle([r[0], r[1], r[0] + 20, r[1] + 16],
                            fill=OURO)
                texto(d, '1P', r[0] + 10, r[1] + 2, 11, (30, 16, 8))
            indice += 1
    r = [441, 216, 519, 346]
    d.rounded_rectangle(r, 6, fill=(8, 5, 20),
                        outline=(220, 38, 38), width=3)
    texto(d, '?', 480, 238, 76, OURO)
    texto(d, 'ALEATÓRIO', 480, 322, 12, (255, 255, 255))
    texto(d, 'VS', 480, 414, 36, OURO)
    texto(d, 'Seu time: ? · escada até o chefão', 480, 446, 15,
          (200, 180, 230), bold=False)
    painel(d, 350, 468, 610, 520, destaque=True, corte=18)
    texto(d, 'CONFIRMAR 1º ▶', 480, 482, 21, (255, 255, 255))
    painel(d, 10, 490, 196, 534, destaque=True, corte=12)
    painel(d, 764, 490, 950, 534, corte=12)
    texto(d, 'JOGADOR 1 · VOCÊ', 100, 496, 15, OURO)
    texto(d, 'JOGADOR 2 · CPU', 858, 496, 15, VERM)
    rotulo(d, '270 · SELEÇÃO 0.52.0 — ESPELHO (não é captura)')
    achatar(img).save(SAIDA / '270-selecao-estilo-comando.png')


def attract():
    img = Image.open(RAIZ / 'app/src/main/assets/cenarios/bar.png'
                     ).convert('RGBA').resize((960, 540))
    veu = Image.new('RGBA', (960, 540), (5, 3, 16, 70))
    img.alpha_composite(veu)
    d = ImageDraw.Draw(img, 'RGBA')
    # HUD simplificado (retrato A: foto abaixo da ponta externa)
    for lado, nome in [(0, 'PIU'), (1, 'NUSCAS')]:
        x0 = 70 if lado == 0 else 560
        d.rectangle([x0, 26, x0 + 330, 48], fill=(20, 16, 30),
                    outline=(220, 228, 255), width=2)
        vida = 250 if lado == 0 else 190
        vx = x0 + 4 if lado == 0 else x0 + 330 - 4 - vida
        d.rectangle([vx, 30, vx + vida, 44], fill=(250, 204, 21))
        texto(d, nome, x0 + (10 if lado == 0 else 320), 52, 16,
              (255, 255, 255), ancora='la' if lado == 0 else 'ra')
    texto(d, '60', 480, 22, 34, (255, 255, 255))
    d.ellipse([250, 462, 470, 492], fill=(0, 0, 0, 130))
    d.ellipse([520, 462, 740, 492], fill=(0, 0, 0, 130))
    sprite(img, 'piu', 'chute', 360, 478, 380)
    sprite(img, 'nuscas', 'bloquear', 630, 478, 380, flip=True)
    d.rounded_rectangle([290, 476, 670, 524], 12,
                        fill=(12, 4, 28, 225), outline=OURO, width=3)
    texto(d, 'DEMO · TOQUE PARA JOGAR', 480, 488, 26, OURO)
    rotulo(d, '271 · ATTRACT CPU x CPU 0.52.0 — ESPELHO')
    achatar(img).save(SAIDA / '271-attract-demo-cpu.png')


def onda(d, x0, y, larg, notas, base, cor):
    d.line([x0, y, x0 + larg, y], fill=(90, 80, 130), width=1)
    fase = 0.0
    pts = []
    total = 420
    for i in range(total):
        u = i / total
        mult = notas[min(len(notas) - 1, int(u * len(notas)))]
        fase += base * mult / 22050 * 14
        env = (1 - u) ** 0.7
        v = 0.82 * math.tanh((math.sin(2 * math.pi * fase) +
                               0.3 * math.sin(4 * math.pi * fase))
                              * env / 0.82)
        pts.append((x0 + larg * u, y - v * 26))
    d.line(pts, fill=cor, width=2)


def sons():
    img = Image.new('RGBA', (960, 540), (8, 5, 20, 255))
    d = fundo_noite(img)
    painel(d, 60, 30, 900, 500, corte=24)
    texto(d, 'SONS NOVOS 0.52.0', 480, 46, 36, OURO)
    texto(d, 'sintetizados originais · sem voz · teto suave anti-clipping',
          480, 92, 15, LILAS, bold=False)
    linhas = [
        ('VS', 'impacto grave + subida', [0.5, 0.75, 1.0, 1.5], 220),
        ('VITÓRIA', 'fanfarra no timbre do vencedor',
         [1.0, 1.26, 1.5, 2.0, 1.5, 2.0], 196),
        ('SELECIONAR', 'confirmar no timbre do lutador',
         [1.0, 1.5, 2.0], 262),
        ('ATTRACT', 'chamada de fliperama', [1.0, 1.5, 2.0, 1.5], 220),
        ('TEMPO ESGOTADO', 'sino descendo (não é K.O.)',
         [1.5, 1.26, 1.0, 0.75], 220),
        ('K.O.', 'queda grave de sempre', [0.55, 0.4, 0.28, 0.18], 220),
    ]
    for i, (nome, desc, notas, base) in enumerate(linhas):
        y = 140 + i * 58
        texto(d, nome, 100, y - 12, 19, (255, 255, 255), ancora='la')
        texto(d, desc, 100, y + 12, 13, LILAS, bold=False,
              ancora='la')
        onda(d, 380, y + 4, 470, notas, base,
             OURO if i % 2 == 0 else (125, 211, 252))
    rotulo(d, '272 · SONS NOVOS 0.52.0 — ESPELHO (formas de onda)')
    achatar(img).save(SAIDA / '272-sons-novos-ondas.png')


if __name__ == '__main__':
    selecao(); attract(); sons()
    print('renders 270-272 gerados')
