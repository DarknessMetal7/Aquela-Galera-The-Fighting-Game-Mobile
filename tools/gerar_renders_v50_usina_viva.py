#!/usr/bin/env python3
"""Renders-espelho 264-266 da Usina do Metal viva 0.50.0.

Espelha em Python a camada desenharUsinaViva do MainActivity.kt
(mesmas coordenadas 960x540, CHAO=474, parallax so horizontal dx,
paleta verde/amarelo radiacao) sobre o fundo real bar.png com o
mesmo zoom 1,12x do jogo e sprites aprovados. ESPELHO: nao e
captura do aparelho.
"""
import math, pathlib
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FUNDO = RAIZ / 'app/src/main/assets/cenarios/bar.png'
SPRITES = RAIZ / 'app/src/main/assets/sprites'
SAIDA = RAIZ / 'renders'
CHAO, VW, VH = 474.0, 960.0, 540.0
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

# paleta radiacao (a mesma do Kotlin)
VERDE = (74, 222, 128); VERDE_FORTE = (34, 197, 94)
AMARELO = (250, 204, 21); AMBAR = (245, 158, 11)
ESCURO = (10, 20, 16); METAL = (24, 38, 34)


def q3(v):
    return round(v / 3) * 3


def trevo(d, cx, cy, r, cor_fundo, cor_trevo):
    """Simbolo de radiacao: disco + 3 setores + centro."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor_fundo)
    for i in range(3):
        a0 = -90 + i * 120 - 30
        d.pieslice([cx - r * .82, cy - r * .82, cx + r * .82,
                    cy + r * .82], a0, a0 + 60, fill=cor_trevo)
    d.ellipse([cx - r * .2, cy - r * .2, cx + r * .2, cy + r * .2],
              fill=cor_trevo)


def caneca(d, x, y, s, ang=0.0):
    """Caneca de cerveja com espuma (s = escala da figura)."""
    w, h = 13 * s, 16 * s
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2],
                        2 * s, fill=(217, 164, 65, 255),
                        outline=(90, 60, 20, 255), width=max(1, int(2 * s)))
    d.rectangle([x - w / 2, y - h / 2, x + w / 2, y - h / 6],
                fill=(255, 248, 220, 255))
    d.arc([x + w / 2 - 2 * s, y - 5 * s, x + w / 2 + 7 * s, y + 5 * s],
          -80, 80, fill=(160, 160, 160, 255), width=max(1, int(2.4 * s)))


PELES = [(214, 166, 130), (182, 128, 86), (128, 84, 54),
         (222, 182, 150), (156, 106, 70), (198, 150, 110)]
CAMISAS = [(26, 26, 32), (112, 30, 34), (38, 68, 44),
           (32, 48, 78), (28, 28, 34), (88, 58, 28)]
CABELOS = [(190, 40, 50), (28, 20, 16), (20, 20, 24),
           (120, 84, 48), (30, 90, 80), (60, 40, 24)]


def figura(d, cx, base0, altura, i, t, agit, virado=1):
    """Figura da plateia (tribo do rock): cabelo/camisa por indice,
    acao ciclica beber -> torcer -> headbang. Espelha o Kotlin."""
    s = altura / 96.0
    acao = (i + int(t / 2.4)) % 3
    fase = i * 1.37
    vibra = 1 + agit * 1.8
    pulo = abs(math.sin(t * 3.4 + fase)) * (7 if acao == 1 else 2.5) * vibra * s
    base = base0 - pulo
    pele = PELES[i % 6] + (255,)
    camisa = CAMISAS[i % 6] + (255,)
    cabelo = CABELOS[i % 6] + (255,)
    calca = (30, 34, 48, 255)
    # headbang: tronco/cabeca inclinam no ritmo
    incl = math.sin(t * 6.8 + fase) * 7 * s if acao == 2 else 0
    quadril_y = base - 46 * s
    ombro_y = base - 82 * s + (abs(incl) * .35 if acao == 2 else 0)
    ombro_x = cx + incl
    cabeca_x = cx + incl * 1.5
    cabeca_y = ombro_y - 12 * s + (abs(incl) * .5 if acao == 2 else 0)
    if acao == 0:  # beber: cabeca levemente pra tras
        cabeca_y -= 2 * s
    d.ellipse([cx - 16 * s, base0 - 4 * s, cx + 16 * s, base0 + 3 * s],
              fill=(0, 0, 0, 70))  # sombra no piso
    # cabelao atras do corpo (tipo 1) balanca no headbang
    if i % 6 == 1:
        bal = incl * 1.8
        d.polygon([(cabeca_x - 12 * s, cabeca_y - 8 * s),
                   (cabeca_x + 12 * s, cabeca_y - 8 * s),
                   (cx + 15 * s + bal, ombro_y + 26 * s),
                   (cx - 15 * s + bal, ombro_y + 26 * s)], fill=cabelo)
    # pernas + botas
    for lado in (-1, 1):
        pe_x = cx + lado * 9 * s
        d.line([cx + lado * 6 * s, quadril_y, pe_x, base - 5 * s],
               fill=calca, width=max(2, int(9 * s)))
        d.rectangle([pe_x - 6 * s, base - 6 * s, pe_x + 8 * s, base],
                    fill=(16, 14, 12, 255))
    # tronco (camisa) + cinto
    d.polygon([(ombro_x - 16 * s, ombro_y), (ombro_x + 16 * s, ombro_y),
               (cx + 12 * s, quadril_y), (cx - 12 * s, quadril_y)],
              fill=camisa, outline=(8, 10, 10, 255))
    # sombra lateral do tronco (lado oposto ao palco)
    d.polygon([(ombro_x - virado * 16 * s, ombro_y),
               (ombro_x - virado * 6 * s, ombro_y),
               (cx - virado * 4 * s, quadril_y),
               (cx - virado * 12 * s, quadril_y)],
              fill=(0, 0, 0, 70))
    d.rectangle([cx - 12 * s, quadril_y - 4 * s, cx + 12 * s, quadril_y],
                fill=(14, 12, 10, 255))
    d.rectangle([cx - 3 * s, quadril_y - 4 * s, cx + 3 * s, quadril_y],
                fill=AMARELO + (255,))
    # estampa/ xadrez conforme a tribo
    if i % 6 == 0:  # caveira na camisa preta
        ex, ey = ombro_x, ombro_y + 15 * s
        d.ellipse([ex - 6 * s, ey - 7 * s, ex + 6 * s, ey + 5 * s],
                  fill=(235, 230, 220, 255))
        for lado in (-1, 1):
            d.ellipse([ex + lado * 3 * s - 1.6 * s, ey - 2 * s,
                       ex + lado * 3 * s + 1.6 * s, ey + 1.4 * s],
                      fill=(20, 20, 20, 255))
    elif i % 6 == 1:  # xadrez vermelho
        for k in range(-1, 2):
            d.line([ombro_x + k * 8 * s, ombro_y + 2 * s,
                    cx + k * 7 * s, quadril_y - 5 * s],
                   fill=(90, 20, 24, 255), width=max(1, int(2.4 * s)))
            d.line([ombro_x - 13 * s, ombro_y + (10 + k * 8) * s,
                    ombro_x + 13 * s, ombro_y + (10 + k * 8) * s],
                   fill=(90, 20, 24, 255), width=max(1, int(2.4 * s)))
    elif i % 6 == 3:  # colete jeans: abertura + botoes
        d.polygon([(ombro_x - 5 * s, ombro_y), (ombro_x + 5 * s, ombro_y),
                   (cx + 3 * s, quadril_y - 4 * s),
                   (cx - 3 * s, quadril_y - 4 * s)], fill=(24, 24, 28, 255))
    # bracos por acao
    def braco(lado, mao_x, mao_y, cotovelo_y=None):
        ox, oy = ombro_x + lado * 14 * s, ombro_y + 3 * s
        if cotovelo_y is None:
            d.line([ox, oy, mao_x, mao_y], fill=camisa,
                   width=max(2, int(8 * s)))
        else:
            ex = ox + lado * 8 * s
            d.line([ox, oy, ex, cotovelo_y], fill=camisa,
                   width=max(2, int(8 * s)))
            d.line([ex, cotovelo_y, mao_x, mao_y], fill=pele,
                   width=max(2, int(6.5 * s)))
        d.ellipse([mao_x - 4 * s, mao_y - 4 * s, mao_x + 4 * s,
                   mao_y + 4 * s], fill=pele)
        return mao_x, mao_y
    if acao == 0:  # beber: caneca na boca, outro braco no quadril
        mx, my = braco(virado, cabeca_x + virado * 10 * s,
                       cabeca_y + 6 * s, ombro_y + 22 * s)
        caneca(d, mx + virado * 4 * s, my - 2 * s, s)
        braco(-virado, cx - virado * 13 * s, quadril_y - 6 * s,
              ombro_y + 24 * s)
    elif acao == 1:  # torcer: bracos pra cima, um com caneca
        bal = math.sin(t * 6.8 + fase) * 4 * s
        mx, my = braco(1, ombro_x + 22 * s + bal, ombro_y - 30 * s)
        caneca(d, mx, my - 8 * s, s)
        braco(-1, ombro_x - 22 * s - bal, ombro_y - 30 * s)
    else:  # headbang: punhos embaixo, um chifrinho \m/
        braco(1, cx + 18 * s, quadril_y - 2 * s, ombro_y + 20 * s)
        mx, my = braco(-1, ombro_x - 20 * s, ombro_y - 16 * s,
                       ombro_y + 14 * s)
        for lado in (-1, 1):  # dedos do chifrinho
            d.line([mx + lado * 2 * s, my - 3 * s,
                    mx + lado * 4.5 * s, my - 10 * s], fill=pele,
                   width=max(1, int(2.6 * s)))
    # cabeca
    r = 10 * s
    d.ellipse([cabeca_x - r, cabeca_y - r, cabeca_x + r, cabeca_y + r],
              fill=pele)
    tipo = i % 6
    if tipo == 0:  # moicano
        for k in range(-2, 3):
            d.polygon([(cabeca_x + k * 4 * s - 2.4 * s, cabeca_y - 8 * s),
                       (cabeca_x + k * 4 * s + 2.4 * s, cabeca_y - 8 * s),
                       (cabeca_x + k * 5 * s, cabeca_y - 22 * s)],
                      fill=cabelo)
    elif tipo == 1:  # franja do cabelao
        d.pieslice([cabeca_x - r, cabeca_y - r - 2 * s, cabeca_x + r,
                    cabeca_y + r], 180, 360, fill=cabelo)
    elif tipo == 2:  # bone virado + barba
        d.pieslice([cabeca_x - r, cabeca_y - r - 2 * s, cabeca_x + r,
                    cabeca_y + r * .6], 180, 360, fill=(24, 60, 44, 255))
        d.rectangle([cabeca_x - virado * 20 * s, cabeca_y - 8 * s,
                     cabeca_x - virado * 9 * s, cabeca_y - 4 * s],
                    fill=(24, 60, 44, 255))
        d.pieslice([cabeca_x - r * .85, cabeca_y - r * .2,
                    cabeca_x + r * .85, cabeca_y + r * 1.25], 0, 180,
                   fill=cabelo)
    elif tipo == 3:  # careca + barba grande + oculos
        d.pieslice([cabeca_x - r * .9, cabeca_y - r * .1,
                    cabeca_x + r * .9, cabeca_y + r * 1.5], 0, 180,
                   fill=cabelo)
        d.rectangle([cabeca_x - 9 * s, cabeca_y - 4 * s,
                     cabeca_x + 9 * s, cabeca_y], fill=(12, 12, 14, 255))
    elif tipo == 4:  # espetado + bandana
        for k in range(-2, 3):
            d.polygon([(cabeca_x + k * 4.4 * s - 2.6 * s, cabeca_y - 7 * s),
                       (cabeca_x + k * 4.4 * s + 2.6 * s, cabeca_y - 7 * s),
                       (cabeca_x + k * 6 * s, cabeca_y - 17 * s)],
                      fill=cabelo)
        d.rectangle([cabeca_x - r, cabeca_y - 7 * s, cabeca_x + r,
                     cabeca_y - 3 * s], fill=(150, 32, 36, 255))
    else:  # chapeu + bigode
        d.ellipse([cabeca_x - 16 * s, cabeca_y - 9 * s,
                   cabeca_x + 16 * s, cabeca_y - 3 * s], fill=cabelo)
        d.rectangle([cabeca_x - 9 * s, cabeca_y - 17 * s,
                     cabeca_x + 9 * s, cabeca_y - 6 * s], fill=cabelo)
        d.rectangle([cabeca_x - 6 * s, cabeca_y + 4 * s,
                     cabeca_x + 6 * s, cabeca_y + 7 * s], fill=cabelo)
    if tipo != 3:
        for lado in (-1, 1):
            d.ellipse([cabeca_x + lado * 3.6 * s - 1.1 * s,
                       cabeca_y - 1.6 * s, cabeca_x + lado * 3.6 * s
                       + 1.1 * s, cabeca_y + .6 * s],
                      fill=(24, 18, 14, 255))
    # boca aberta torcendo / fechada no resto
    if acao == 1 and tipo not in (2, 3, 5):
        d.ellipse([cabeca_x - 3 * s, cabeca_y + 3 * s,
                   cabeca_x + 3 * s, cabeca_y + 8 * s],
                  fill=(90, 30, 30, 255))
    # luz de contorno verde do lado do palco
    d.arc([cabeca_x - r, cabeca_y - r, cabeca_x + r, cabeca_y + r],
          -60 if virado > 0 else 160, 40 if virado > 0 else 260,
          fill=VERDE + (170,), width=max(1, int(2 * s)))


def barril(d, cx, base, larg, alt, t, fase):
    x0, x1, y0 = cx - larg / 2, cx + larg / 2, base - alt
    pulso = .5 + .5 * math.sin(t * 2.6 + fase)
    d.rounded_rectangle([x0, y0, x1, base], 8, fill=(26, 52, 38, 255),
                        outline=(10, 24, 16, 255), width=3)
    d.rectangle([x0 + 5, y0 + 4, x0 + larg * .3, base - 4],
                fill=(44, 84, 56, 255))
    d.rectangle([x1 - larg * .22, y0 + 4, x1 - 5, base - 4],
                fill=(16, 36, 26, 255))
    for k in range(3):  # aros
        y = y0 + alt * (0.18 + k * 0.32)
        d.rectangle([x0 - 2, y, x1 + 2, y + 6], fill=(52, 64, 58, 255))
    d.ellipse([x0, y0 - 7, x1, y0 + 7], fill=(58, 96, 66, 255),
              outline=(10, 24, 16, 255), width=2)
    # costura brilhando radiacao + trevo amarelo
    d.rectangle([cx - 2, y0 + 8, cx + 2, base - 6],
                fill=VERDE + (int(90 + pulso * 130),))
    trevo(d, cx, y0 + alt * .52, larg * .22, AMARELO + (205,),
          (18, 18, 14, 255))
    # vapor verde subindo da tampa
    for k in range(3):
        cyc = (t * .35 + fase + k / 3) % 1
        vx = cx + math.sin((t + k) * 2.1 + fase) * 9
        vy = y0 - 8 - cyc * 42
        r = 5 + cyc * 11
        d.ellipse([vx - r, vy - r * .7, vx + r, vy + r * .7],
                  fill=VERDE + (int(46 * (1 - cyc)),))


def caixa_som(d, cx, base, t, fase):
    """Pilha de 2 caixas: cones pulsando no ritmo."""
    batida = .5 + .5 * math.sin(t * 7.2 + fase)
    for nivel in range(2):
        larg = 92 - nivel * 14
        alt = 78 - nivel * 8
        x0, x1 = cx - larg / 2, cx + larg / 2
        y1 = base - nivel * 78
        y0 = y1 - alt
        d.rounded_rectangle([x0, y0, x1, y1], 5, fill=(16, 20, 20, 255),
                            outline=(64, 78, 70, 255), width=3)
        d.rectangle([x0, y0, x1, y0 + 5], fill=AMBAR + (220,))
        for (ccx, ccy, r) in [(cx, y0 + alt * .62, larg * .3),
                              (cx, y0 + alt * .2, larg * .14)]:
            rr = r * (1 + batida * .07)
            d.ellipse([ccx - rr, ccy - rr, ccx + rr, ccy + rr],
                      fill=(34, 44, 42, 255), outline=(52, 120, 74, 220),
                      width=3)
            d.ellipse([ccx - rr * .55, ccy - rr * .55, ccx + rr * .55,
                       ccy + rr * .55], fill=(20, 28, 26, 255),
                      outline=(90, 110, 100, 255), width=2)
            cr = rr * (.2 + batida * .08)
            d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr],
                      fill=(214, 170, 40, 235))
        # onda saindo do cone maior
        for k in range(2):
            cyc = (t * 1.4 + fase + k * .5) % 1
            r = larg * .34 + cyc * 26
            d.arc([cx - r, y0 + alt * .62 - r, cx + r,
                   y0 + alt * .62 + r], -50, 50,
                  fill=VERDE + (int(90 * (1 - cyc)),), width=3)


def equalizador(d, cx, topo, t, fase):
    larg, alt = 104, 58
    x0, y0 = cx - larg / 2, topo
    d.rounded_rectangle([x0, y0, x0 + larg, y0 + alt], 5,
                        fill=(8, 16, 12, 225), outline=VERDE_FORTE + (255,),
                        width=3)
    for i in range(9):
        nivel = .25 + .75 * abs(math.sin(t * (2.2 + i * .53) +
                                         fase + i * 1.7))
        bx = x0 + 8 + i * 10.4
        bh = nivel * (alt - 14)
        for seg in range(6):
            sy = y0 + alt - 8 - (seg + 1) * 7.4
            if (seg + 1) * 7.4 <= bh:
                cor = VERDE if seg < 3 else (AMARELO if seg < 5
                                             else (239, 68, 68))
                d.rectangle([bx, sy, bx + 7, sy + 5], fill=cor + (240,))


def guindaste(d, dx, t):
    """Guindaste da usina no canto superior direito: mastro, lanca
    com faixa zebrada, carrinho andando, corrente e barril pendurado
    balancando. Parallax baixo (camada funda)."""
    mx = 918 + dx * .6
    lanca_y = 58
    ponta_x = 648 + dx * .6
    # mastro trelicado
    d.rectangle([mx - 9, 0, mx + 9, 236], fill=METAL + (255,))
    for y in range(6, 230, 26):
        d.line([mx - 9, y, mx + 9, y + 22], fill=(52, 74, 64, 255),
               width=4)
        d.line([mx + 9, y, mx - 9, y + 22], fill=(52, 74, 64, 255),
               width=4)
    # lanca + tirante
    d.rectangle([ponta_x, lanca_y - 7, mx + 16, lanca_y + 7],
                fill=METAL + (255,))
    for x in range(int(ponta_x), int(mx), 30):  # zebrado amarelo/preto
        d.polygon([(x, lanca_y + 7), (x + 15, lanca_y - 7),
                   (x + 27, lanca_y - 7), (x + 12, lanca_y + 7)],
                  fill=AMARELO + (230,))
    d.line([mx, 4, ponta_x + 8, lanca_y - 6], fill=(120, 140, 128, 255),
           width=3)
    d.ellipse([ponta_x - 6, lanca_y - 6, ponta_x + 6, lanca_y + 6],
              fill=(239, 68, 68, 255))  # luz de aviso
    pisca = (t * 1.6) % 1 < .5
    if pisca:
        d.ellipse([ponta_x - 16, lanca_y - 16, ponta_x + 16,
                   lanca_y + 16], fill=(239, 68, 68, 60))
    # carrinho + corrente + barril balancando
    carro_x = 724 + dx * .6 + math.sin(t * .45) * 44
    bal = math.sin(t * 1.15) * 13
    gancho_x, gancho_y = carro_x + bal, 158 + abs(bal) * .25
    d.rectangle([carro_x - 15, lanca_y + 6, carro_x + 15, lanca_y + 20],
                fill=(40, 56, 48, 255), outline=AMARELO + (255,), width=2)
    for k in range(7):  # elos da corrente
        cy = lanca_y + 22 + k * 11
        cx = carro_x + bal * (k / 7)
        d.ellipse([cx - 4, cy - 6, cx + 4, cy + 6],
                  outline=(170, 185, 175, 255), width=3)
    d.arc([gancho_x - 9, gancho_y - 4, gancho_x + 9, gancho_y + 16],
          300, 160, fill=(200, 210, 200, 255), width=5)
    barril(d, gancho_x, gancho_y + 66, 46, 52, t, 2.2)
    return gancho_x, gancho_y


def faiscas(d, ox, oy, t, semente, n=16):
    """Faiscas deterministicas caindo com gravidade (ciclo por i)."""
    for i in range(n):
        cyc = (t * .9 + i * .618 + semente) % 1
        vx = math.sin(i * 12.9898 + semente) * 66
        x = ox + vx * cyc
        y = oy + 26 * cyc + 150 * cyc * cyc
        if y > CHAO:
            continue
        alfa = int(255 * (1 - cyc))
        cor = (255, 240, 190) if i % 3 else AMARELO
        d.line([x - vx * .04, y - 4 - 6 * cyc, x, y],
               fill=cor + (alfa,), width=3)
        d.ellipse([x - 2.4, y - 2.4, x + 2.4, y + 2.4],
                  fill=(255, 252, 235, alfa))


def reflexo(d, cx, larg, cor, t, fase):
    """Reflexo segmentado no piso abaixo de uma fonte de luz."""
    for k in range(7):
        y = CHAO + 6 + k * 8.5
        w = larg * (1 - k * .09)
        trem = math.sin(t * 3.1 + fase + k * 1.3) * (2 + k * 1.6)
        alfa = int(150 * (1 - k / 8))
        d.rectangle([cx - w / 2 + trem, y, cx + w / 2 + trem, y + 4.5],
                    fill=cor + (alfa,))


def camada_usina(img, t, dx, agit):
    """A camada viva inteira, na ordem de profundidade do Kotlin."""
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    # feixes verde/amarelo varrendo
    for i, cor in enumerate([VERDE, AMARELO]):
        fx = 480 + dx * .7 + math.sin(t * (.9 + i * .37) + i * 2.4) * 330
        d.polygon([(fx - 24, 0), (fx + 24, 0), (fx + 144, CHAO),
                   (fx - 57, CHAO)], fill=cor + (16,))
        d.rectangle([q3(fx - 13), 0, q3(fx + 13), 9],
                    fill=(20, 30, 26, 255))
        d.rectangle([q3(fx - 8), 9, q3(fx + 8), 13],
                    fill=cor + (220,))
    # guindaste (fundo, canto direito)
    gancho = guindaste(d, dx, t)
    # equalizadores + tubos neon + placas de radiacao nas laterais
    for lado in range(2):
        cx = (80 if lado == 0 else VW - 80) + dx * 1.15
        equalizador(d, cx, 148, t, lado * 2.1)
        for i in range(3):
            cor = VERDE if (i + lado) % 2 == 0 else AMARELO
            for seg in range(4):
                falha_seg = (t * 7 + lado * 3.1 + i * 1.7 + seg * .9) % 1 > .93
                alfa = 26 if falha_seg else int(
                    130 + 60 * math.sin(t * 5 + i * 2.1 + seg + lado))
                y = 222 + i * 20 + seg * 0  # tubos horizontais sob o EQ
                xx = cx - 44 + seg * 23
                d.rectangle([xx, y + i * 13, xx + 17, y + i * 13 + 6],
                            fill=cor + (max(0, min(255, alfa)),))
        # placa de radiacao amarela pulsando (halo verde)
        px, py = cx, 306
        pulso_r = .5 + .5 * math.sin(t * 2.6 + lado * 1.7)
        d.ellipse([px - 38, py - 38, px + 38, py + 38],
                  fill=VERDE + (int(16 + pulso_r * 28),))
        d.rounded_rectangle([px - 27, py - 27, px + 27, py + 27], 5,
                            fill=(18, 26, 20, 245),
                            outline=AMARELO + (200,), width=3)
        trevo(d, px, py, 20, AMARELO + (235,), (16, 18, 12, 255))
    # caixas de som + barris nas pontas do palco
    for lado in range(2):
        cx = (66 if lado == 0 else VW - 66) + dx * 1.55
        caixa_som(d, cx, CHAO, t, lado * 1.3)
        bx = (152 if lado == 0 else VW - 152) + dx * 1.8
        barril(d, bx, CHAO, 56, 78, t, lado * 2.9)
        barril(d, bx + (44 if lado == 0 else -44), CHAO, 42, 58, t,
               lado * 1.7 + 1)
    # plateia das tribos em pe nas laterais (bebendo/torcendo)
    for lado in range(2):
        for k in range(3):
            i = lado * 3 + k
            fx = (208 + k * 50 if lado == 0 else VW - 208 - k * 50) \
                + dx * 2.0
            figura(d, fx, CHAO, 112 - (k % 2) * 8, i, t, agit,
                   1 if lado == 0 else -1)
    # faiscas do gancho do guindaste e do tubo neon esquerdo
    faiscas(d, gancho[0], gancho[1] + 8, t, .31)
    faiscas(d, 126 + dx * 1.15, 238, t, .77, 9)
    # reflexos no piso + faixa neon verde/amarela
    for lado in range(2):
        cx = (66 if lado == 0 else VW - 66) + dx * 1.55
        reflexo(d, cx, 74, VERDE, t, lado * 2.0)
        bx = (152 if lado == 0 else VW - 152) + dx * 1.8
        reflexo(d, bx, 46, AMARELO, t, lado * 3.1 + 1)
    reflexo(d, 600 + dx * 1.3, 300, VERDE, t, .6)
    fx = -60 + (dx * 4.2 % 72)
    while fx < VW + 60:
        aceso = (int(fx / 72) + int(t * 2)) % 3
        cor = VERDE if aceso == 0 else (AMARELO if aceso == 1 else AMBAR)
        d.rectangle([q3(fx), CHAO + 30, q3(fx) + 42, CHAO + 36],
                    fill=cor + (110,))
        fx += 72
    # plateia da frente em silhueta (2 fileiras, cabecas/ombros)
    for fileira in range(2):
        n = 11 if fileira == 0 else 9
        r = 19 if fileira == 0 else 25
        base = VH + 14 if fileira == 0 else VH + 34
        par = 2.6 if fileira == 0 else 3.4
        cor_sil = (12, 22, 18, 255) if fileira == 0 else (6, 12, 10, 255)
        for i in range(n):
            px = (36 + i * 90 if fileira == 0 else 74 + i * 104) + dx * par
            ritmo = 3.2 + ((i + fileira * 2) % 4) * .6
            vibra = 1 + agit * (1.6 + fileira * .7)
            pulo = q3(abs(math.sin(t * ritmo + i * 1.37 + fileira * .8))
                      * (7 if fileira == 0 else 10) * vibra)
            cy = base - pulo - r * 1.55
            # ombros
            d.ellipse([px - r * 1.7, cy + r * .7, px + r * 1.7,
                       cy + r * 3.4], fill=cor_sil)
            d.ellipse([px - r, cy - r, px + r, cy + r], fill=cor_sil)
            tipo = (i + fileira * 3) % 4
            if tipo == 0:  # moicano silhueta
                for k in range(-2, 3):
                    d.polygon([(px + k * r * .36 - 3, cy - r * .75),
                               (px + k * r * .36 + 3, cy - r * .75),
                               (px + k * r * .45, cy - r * 1.85)],
                              fill=cor_sil)
            elif tipo == 1:  # cabelao
                d.polygon([(px - r, cy - r * .6), (px + r, cy - r * .6),
                           (px + r * 1.25, cy + r * 1.7),
                           (px - r * 1.25, cy + r * 1.7)], fill=cor_sil)
            elif tipo == 2:  # bone
                d.pieslice([px - r, cy - r - 3, px + r, cy + r * .5],
                           180, 360, fill=cor_sil)
                d.rectangle([px + r * .4, cy - r * .55, px + r * 1.8,
                             cy - r * .25], fill=cor_sil)
            # braco levantado com caneca (1 em cada 4)
            if (i + fileira) % 4 == 1:
                bal = math.sin(t * 6.8 + i * 1.37) * 5 * vibra
                mao_x, mao_y = px + r * 1.5 + bal, cy - r * 1.7 - pulo * .4
                d.line([px + r * 1.1, cy + r * 1.1, mao_x, mao_y],
                       fill=cor_sil, width=int(r * .55))
                caneca(d, mao_x, mao_y - 9, .95)
            # contorno de luz verde/amarelo no topo da cabeca
            cor_luz = VERDE if i % 2 == 0 else AMARELO
            d.arc([px - r, cy - r, px + r, cy + r], 195, 345,
                  fill=cor_luz + (150,), width=3)
    img.alpha_composite(ov)


def palco(t, dx, agit, lutadores):
    img = Image.new('RGBA', (960, 540), (8, 14, 10, 255))
    fundo = Image.open(FUNDO).convert('RGBA')
    # mesmo zoom 1,12x ancorado no chao do desenharCenario
    fundo = fundo.resize((1075, 605), Image.BILINEAR)
    img.alpha_composite(fundo, (int(-58 + dx), -38))
    # veu leve do palco + pocao de luz verde/amarela
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.ellipse([90 + dx, CHAO - 26, VW - 90 + dx, CHAO + 58],
              fill=(190, 230, 90, 22))
    img.alpha_composite(ov)
    camada_usina(img, t, dx, agit)
    for nome, pose, cx, virado in lutadores:
        bmp = Image.open(SPRITES / nome / 'skin1' / f'{pose}.png') \
            .convert('RGBA')
        altura = 330
        larg = int(altura * bmp.width / bmp.height)
        bmp = bmp.resize((larg, altura), Image.NEAREST)
        if virado < 0:
            bmp = bmp.transpose(Image.FLIP_LEFT_RIGHT)
        # sombra
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse(
            [cx - 62, CHAO - 8, cx + 62, CHAO + 12], fill=(0, 0, 0, 110))
        img.alpha_composite(ov)
        img.alpha_composite(bmp, (int(cx - larg / 2), int(CHAO - altura)))
    return img


def com_titulo(img, titulo, subtitulo):
    esc = 1.5
    grande = img.resize((int(960 * esc), int(540 * esc)), Image.NEAREST)
    tela = Image.new('RGBA', (1440, 810 + 92), (10, 16, 12, 255))
    d = ImageDraw.Draw(tela)
    d.text((28, 16), titulo, font=ImageFont.truetype(FONTE, 32),
           fill=(210, 250, 215))
    d.text((28, 56), subtitulo, font=ImageFont.truetype(FONTE2, 20),
           fill=(160, 200, 170))
    tela.alpha_composite(grande, (0, 92))
    return tela.convert('RGB')


def main():
    SAIDA.mkdir(exist_ok=True)
    img = palco(t=3.1, dx=-18, agit=.25,
                lutadores=[('guigo', 'idle', 360, 1),
                           ('mushi', 'idle', 610, -1)])
    com_titulo(img, '264 · USINA DO METAL VIVA — tribos, guindaste, caixas/EQ',
               'Render-espelho 0.50.0 (não é captura): câmera só '
               'frente/trás (dx=-18), luz verde/amarelo radiação, '
               'reflexo no piso').save(
        SAIDA / '264-usina-viva-plateia-tribos.png')
    img = palco(t=7.8, dx=22, agit=1.0,
                lutadores=[('guigo', 'soco', 400, 1),
                           ('alex', 'hit', 590, -1)])
    com_titulo(img, '265 · USINA VIVA — plateia explodindo, faíscas, reflexos',
               'Render-espelho 0.50.0 (não é captura): dx=+22, '
               'agitação máxima, canecas pro alto').save(
        SAIDA / '265-usina-viva-agitacao-faiscas.png')
    # 266: tribos ampliadas (mesma funcao figura, altura maior)
    tela = Image.new('RGBA', (1440, 700), (12, 20, 15, 255))
    d = ImageDraw.Draw(tela)
    d.text((28, 20), '266 · TRIBOS DA PLATEIA — beber / torcer / headbang',
           font=ImageFont.truetype(FONTE, 30), fill=(210, 250, 215))
    d.text((28, 60), 'Render-espelho 0.50.0 (não é captura) · ciclo de 2,4s',
           font=ImageFont.truetype(FONTE2, 20), fill=(160, 200, 170))
    d.rectangle([0, 600, 1440, 700], fill=(18, 30, 22, 255))
    d.rectangle([0, 596, 1440, 602], fill=VERDE + (160,))
    rotulos = ['moicano', 'cabelão', 'boné+barba', 'careca',
               'bandana', 'chapéu']
    for i in range(6):
        # t escolhido pra mostrar as 3 acoes na fileira
        figura(d, 140 + i * 232, 600, 400, i, t=1.2 + (i % 3) * 2.4,
               agit=.4, virado=1 if i % 2 == 0 else -1)
        d.text((140 + i * 232, 632), rotulos[i], anchor='mm',
               font=ImageFont.truetype(FONTE, 24), fill=(220, 240, 225))
    tela.convert('RGB').save(SAIDA / '266-usina-tribos-ampliadas.png')
    print('renders 264-266 gerados em', SAIDA)


if __name__ == '__main__':
    main()
