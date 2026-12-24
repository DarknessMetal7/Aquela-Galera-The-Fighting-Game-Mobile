#!/usr/bin/env python3
"""Renders-espelho 143-145 da 0.30.2 (NAO captura de aparelho):
tamanho coerente da turma (Piu 0.88 -> 1.00; faixa 1.00-1.06,
Batuta = Mushi) e rastro do pe novo (crescente afilado
preenchido, segmentos com fade, speedlines finas, ponta no
pe) no lugar do meio circulo grosso do chute rodado/chute.
Reaproveita os helpers do gerador v34 (fundo/sombra/HUD/
expressoes) e espelha a matematica de desenharRastroPe do
MainActivity.kt. Sem bola roxa, sem raposa, logo/icone fora
da cena (intactos no jogo)."""
import math, os
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
fonte_v34 = open(os.path.join(
    AQUI, 'gerar_renders_v34_spoilers.py')).read()
exec(fonte_v34.split('# ---- 137')[0])  # helpers ate punho_sismico
ESC['piu'] = 1.0  # 0.30.2: era 0.88 (encolhia perto do Mushi)
random.seed(35)


def rastro_pe(im, cx, base, altura, cor, rodado=True,
              int_smear=1.0):
    """Espelho de desenharRastroPe (Kotlin): crescente afilado
    segmentado com fade cauda->ponta, nucleo claro, fio de luz
    na borda, speedlines tangentes e ponta fina no pe."""
    centro_y = base - altura * 0.50
    ang_ini, ang_fim = (64, -56) if rodado else (46, -44)
    raio_ini, raio_fim = (0.33, 0.48) if rodado else (0.34, 0.50)
    larg_max = 0.098 if rodado else 0.084

    def ponto(tt, recuo):
        ang = math.radians(ang_ini + (ang_fim - ang_ini) * tt)
        raio = altura * (raio_ini + (raio_fim - raio_ini) * tt
                         - recuo)
        return (cx + math.cos(ang) * raio,
                centro_y + math.sin(ang) * raio)

    def largura(tt):
        u = tt * tt * (0.55 + 0.45 * tt)
        return altura * larg_max * math.sin(math.pi * 0.92 * u)

    alfa_base = 195 * int_smear
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, 'RGBA')
    segmentos = 16
    for passada in (0, 1):
        for i in range(segmentos):
            t0, t1 = i / segmentos, (i + 1) / segmentos
            if passada == 1 and t1 < 0.30:
                continue
            tm = (t0 + t1) / 2
            fade = 0.08 + 0.92 * tm * tm
            alfa = int(alfa_base * fade *
                       (1.0 if passada == 0 else 0.38))
            if alfa <= 2:
                continue
            recuo = 0 if passada == 0 else \
                largura(tm) / altura * 0.30
            fracao = 1.0 if passada == 0 else 0.42
            pts = [ponto(t0, recuo), ponto(t1, recuo),
                   ponto(t1, recuo + largura(t1) / altura
                         * fracao),
                   ponto(t0, recuo + largura(t0) / altura
                         * fracao)]
            d.polygon(pts, fill=(cor if passada == 0
                                 else (255, 255, 255)) + (alfa,))
    # Fio de luz na borda externa (trecho do pe)
    d.line([ponto(0.55 + i * 0.05625, 0) for i in range(9)],
           fill=(255, 255, 255, int(alfa_base * 0.95)), width=2)
    # Speedlines finas tangentes por dentro
    for recuo, t_ini, gross in [(0.055, 0.38, 3),
                                (0.105, 0.50, 2),
                                (0.150, 0.62, 2)]:
        d.line([ponto(t_ini + (0.97 - t_ini) * i / 6, recuo)
                for i in range(7)],
               fill=cor + (int(alfa_base * 0.62),), width=gross)
    # Ponta fina no pe, na direcao do movimento
    px, py = ponto(1.0, 0)
    ax, ay = ponto(0.93, 0)
    tx, ty = px - ax, py - ay
    comp = max(1.0, math.hypot(tx, ty))
    tx, ty = tx / comp, ty / comp
    d.polygon([(px + tx * 15, py + ty * 15),
               (px - ty * 5, py + tx * 5),
               (px + ty * 5, py - tx * 5)],
              fill=(255, 255, 255, int(alfa_base)))
    im.alpha_composite(ov)
    return px, py


# ---- 143: Piu chute rodado no Mushi, tamanhos coerentes
im = fundo()
sombra(im, 320, round(88 * ESC['piu']))
sombra(im, 575, round(88 * ESC['mushi']))
s1, b1 = por(im, 'piu', 'chute', 320)
s2, b2 = por(im, 'mushi', 'hit', 575, flip=True)
expressao(im, 'piu', 'chute', 320, b1, s1.width, s1.height, 1)
expressao(im, 'mushi', 'hit', 575, b2, s2.width, s2.height, 3,
          flip=True)
ponta = rastro_pe(im, 320, b1, s1.height, (56, 189, 248),
                  rodado=True)
faisca(im, 452, 196, (56, 189, 248))
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 320); poeira(d, 575)
hud(d, 'PIU · 348px', 'MUSHI · 369px')
rotulo(d, 'CHUTE RODADO ESFORÇADO', 320, 96, (125, 211, 252))
rotulo(d, 'QUA-QUA!', 320, 128, (255, 255, 255))
rodape(d, 'ESPELHO 0.30.2 - Piu no tamanho certo (1,00) e '
          'rastro do pé novo, sem meio círculo')
im.convert('RGB').save(os.path.join(
    out, '143-piu-tamanho-certo-rastro-pe-mushi.png'))
print('143 piu chute h', s1.height, 'mushi hit h', s2.height,
      'ponta', tuple(round(v) for v in ponta))

# ---- 144: elenco lado a lado, mesma linha de chao, medido
# Altura desenhada proporcional (290 x escala) pra caber os 7;
# o rotulo traz a altura real na luta (348 x escala, idle).
im = fundo()
elenco = [('guigo', 'DARKNESS', 1.02), ('rodolpho', 'BATUTA', 1.06),
          ('nuscas', 'NUSCAS', 1.00), ('piu', 'PIU', 1.00),
          ('mushi', 'MUSHI', 1.06), ('alex', 'ALEX', 1.04),
          ('guigo', 'ASSOMBRADO', 1.05)]
d = ImageDraw.Draw(im, 'RGBA')
d.line([0, CHAO, 960, CHAO], fill=(250, 204, 21, 220), width=2)
for i, (ch, nome, esc) in enumerate(elenco):
    cx = 82 + i * 133
    h = round(290 * esc)
    sombra(im, cx, round(62 * esc))
    s1, b1 = por(im, ch, 'idle', cx, altura_alvo=h)
    if nome == 'ASSOMBRADO':
        # Silhueta: mesmo sprite escurecido, olhos vermelhos
        sil = Image.open(f'{A}/sprites/guigo/skin1/idle.png') \
            .convert('RGBA')
        sil = sil.resize((s1.width, s1.height), Image.LANCZOS)
        preto = Image.new('RGBA', sil.size, (6, 3, 14, 255))
        preto.putalpha(sil.getchannel('A'))
        im.alpha_composite(preto, (int(cx - s1.width / 2),
                                   int(CHAO - s1.height)))
        d = ImageDraw.Draw(im, 'RGBA')
        olho_y = CHAO - h + h * 0.115
        for dx in (-7, 7):
            d.ellipse([cx + dx - 3, olho_y - 2, cx + dx + 3,
                       olho_y + 2], fill=(255, 60, 60, 255))
    else:
        expressao(im, ch, 'idle', cx, b1, s1.width, s1.height, 0)
    d = ImageDraw.Draw(im, 'RGBA')
    topo = CHAO - h
    # Regua: linha do topo da cabeca + altura real na luta
    for x in range(cx - 34, cx + 35, 9):
        d.line([x, topo, x + 5, topo],
               fill=(125, 211, 252, 200), width=2)
    d.text((cx, topo - 14), f'{round(348 * esc)}px',
           font=fonte(17), fill=(125, 211, 252), anchor='mm',
           stroke_width=3, stroke_fill=(10, 5, 20))
    d.text((cx, CHAO + 15), nome, font=fonte(16),
           fill=(255, 255, 255), anchor='mm')
    d.text((cx, CHAO + 34), f'x{esc:.2f}'.replace('.', ','),
           font=fonte(15), fill=(250, 204, 21), anchor='mm')
    print('144', nome, 'esc', esc, 'desenhado', h,
          'real idle', round(348 * esc))
d.text((24, 519), 'ESPELHO 0.30.2 - elenco na mesma linha de '
       'chão (desenho proporcional; px = altura real na luta)',
       font=fonte(15), fill=(220, 200, 255))
im.convert('RGB').save(os.path.join(
    out, '144-elenco-mesma-linha-chao-medido.png'))

# ---- 145: chute generico (Alex) com o mesmo rastro do pe
im = fundo()
sombra(im, 330, round(88 * ESC['alex']))
sombra(im, 580, round(88 * ESC['nuscas']))
s1, b1 = por(im, 'alex', 'chute', 330)
s2, b2 = por(im, 'nuscas', 'bloquear', 580, flip=True)
expressao(im, 'alex', 'chute', 330, b1, s1.width, s1.height, 1)
expressao(im, 'nuscas', 'bloquear', 580, b2, s2.width,
          s2.height, 6, flip=True)
ponta = rastro_pe(im, 330, b1, s1.height, (249, 115, 22),
                  rodado=False)
faisca(im, 468, 218, (125, 211, 252))
d = ImageDraw.Draw(im, 'RGBA')
poeira(d, 330); poeira(d, 580)
hud(d, 'ALEX · 362px', 'NUSCAS · 348px')
rotulo(d, 'CHUTE NA GUARDA', 330, 96, (254, 215, 170))
rodape(d, 'ESPELHO 0.30.2 - chute comum com o mesmo rastro '
          'do pé afilado, sem arco grosso')
im.convert('RGB').save(os.path.join(
    out, '145-alex-chute-rastro-pe-nuscas-guarda.png'))
print('145 alex chute h', s1.height, 'ponta',
      tuple(round(v) for v in ponta))
