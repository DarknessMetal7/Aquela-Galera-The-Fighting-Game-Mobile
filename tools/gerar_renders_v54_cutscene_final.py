#!/usr/bin/env python3
"""Renders-espelho 276-280 da cutscene do final 0.54.0 (Mobile).

Espelha em Python as 4 cenas do MainActivity.kt (960x540),
mesmas posicoes/alturas/legenda/baloes:
276 cena 1 Usina: Darkness comemorando, Assombrado caido se
    desfazendo (silhueta sumindo + brasas);
277 cena 2 praca do show: turma entrando, Piu vencedor com
    balao do quack (reacao propria dele);
278 cena 3 palco: Mushi vencedor, confete ATRAS dos sprites,
    frase final na legenda;
279 cena 4 camera na lua/logo: VOCE VENCEU! + nome + pontos;
280 painel do fluxo e das falas dos 7 vencedores.
Sprites/cenario/logo reais do jogo, proporcao do Darkness
(larguraEscala). ESPELHO: nao e captura do aparelho.
"""
import math
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
SAIDA = RAIZ / 'renders'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
OURO = (250, 204, 21); ROXO = (139, 92, 246)
LILAS = (216, 180, 254); BRANCO = (255, 255, 255)
# pasta, larguraEscala (proporcao do Darkness, igual ao .kt)
LUT = [('guigo', 1.0), ('rodolpho', 0.7336), ('nuscas', 0.8204),
       ('piu', 0.8204), ('mushi', 0.7102), ('alex', 0.6931)]


def fonte(t, bold=True):
    return ImageFont.truetype(FB if bold else FR, t)


def texto(d, s, x, y, t, cor, bold=True, ancora='ma'):
    d.text((x + 2, y + 2), s, font=fonte(t, bold),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(t, bold), fill=cor,
           anchor=ancora)


def sprite(img, idx, pose, cx, base, altura, flip=False,
           alfa=1.0, silhueta=False):
    pasta, larg_esc = LUT[0 if idx == 6 else idx]
    im = Image.open(SPR / pasta / 'skin1'
                    / f'{pose}.png').convert('RGBA')
    larg = max(1, int(altura * im.width / im.height * larg_esc))
    im = im.resize((larg, int(altura)), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if silhueta or alfa < 1.0:
        a = im.getchannel('A').point(
            lambda v: int(v * alfa))
        if silhueta:
            # contorno roxo fino + corpo quase preto (igual .kt)
            for ox, oy in ((-2, 0), (2, 0), (0, -2), (0, 2)):
                cont = Image.new('RGBA', im.size, (92, 40, 150, 0))
                cont.putalpha(a.point(lambda v: int(v * 0.28)))
                img.alpha_composite(
                    cont, (int(cx - larg / 2) + ox,
                           int(base - altura) + oy))
            corpo = Image.new('RGBA', im.size, (14, 6, 28, 0))
            corpo.putalpha(a)
            im = corpo
        else:
            im.putalpha(a)
    img.alpha_composite(im, (int(cx - larg / 2),
                             int(base - altura)))


def sombra_chao(d, cx, base, meia, alfa=130):
    d.ellipse([cx - meia, base - 5, cx + meia, base + 9],
              fill=(0, 0, 0, alfa))


def legenda(d, cena, linha1, linha2):
    d.rounded_rectangle([18, 476, 942, 536], 12,
                        fill=(10, 6, 24, 224),
                        outline=(139, 92, 246, 220), width=3)
    texto(d, linha1, 480, 483, 20, BRANCO, bold=False)
    texto(d, linha2, 480, 507, 20, LILAS, bold=False)
    texto(d, f'CENA {cena}/4', 24, 24, 17, OURO, ancora='la')
    texto(d, 'toque avança a cena', 24, 46, 14,
          (230, 220, 250), bold=False, ancora='la')
    d.rounded_rectangle([806, 14, 946, 58], 12,
                        fill=(20, 10, 38, 224), outline=ROXO,
                        width=3)
    texto(d, 'PULAR ▶▶', 876, 25, 20, BRANCO)
    texto(d, 'ESPELHO 0.54.0 · não é captura', 480, 2, 12,
          OURO)


def praca(cam_y=0):
    """Espelho simplificado de desenharPracaNoite."""
    img = Image.new('RGBA', (960, 540), (6, 8, 34, 255))
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(18):
        f = i / 18
        d.rectangle([0, i * 30, 960, i * 30 + 31],
                    fill=(int(6 + 14 * f), int(8 + 10 * f),
                          int(34 - 16 * f)))
    for i in range(90):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 330 - cam_y * 0.25
        if sy < -4:
            continue
        r = 2.2 if i % 7 == 0 else 1.3
        d.ellipse([sx - r, sy - r, sx + r, sy + r],
                  fill=(230, 235, 255, 180))
    brilho = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
    db = ImageDraw.Draw(brilho)
    for raio, alfa in ((104, 30), (78, 46), (60, 66)):
        db.ellipse([748 - raio, 118 - raio, 748 + raio,
                    118 + raio], fill=(168, 85, 247, alfa))
    img.alpha_composite(brilho)
    d = ImageDraw.Draw(img, 'RGBA')
    d.ellipse([702, 72, 794, 164], fill=(232, 224, 252))
    for cx, cy, r in ((732, 108, 9), (762, 134, 7), (770, 98, 5)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r],
                  fill=(202, 188, 238))
    palco_y = 150 + cam_y
    if palco_y < 620:
        pts = [(278, palco_y), (702, palco_y),
               (682, palco_y + 62), (258, palco_y + 62)]
        d.polygon(pts, fill=(52, 20, 98, 235))
        d.line(pts + [pts[0]], fill=OURO, width=3)
        texto(d, 'SHOW DE METAL', 480, palco_y + 12, 38, OURO)
        for i in range(5):
            fx = 290 + i * 95
            varre = math.sin(1.3 + i * 1.7) * 90
            feixe = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
            ImageDraw.Draw(feixe).polygon(
                [(fx - 12, palco_y - 12), (fx + 12, palco_y - 12),
                 (fx + varre + 80, 468 + cam_y),
                 (fx + varre - 80, 468 + cam_y)],
                fill=(255, 220, 160, 20) if i % 2 == 0
                else (168, 85, 247, 22))
            img.alpha_composite(feixe)
            d = ImageDraw.Draw(img, 'RGBA')
            d.ellipse([fx - 8, palco_y - 22, fx + 8,
                       palco_y - 6], fill=(255, 235, 190))
        for bx in (150, 742):
            for j in range(3):
                by = palco_y + 66 + j * 62
                d.rounded_rectangle([bx, by, bx + 68, by + 56],
                                    5, fill=(18, 18, 26),
                                    outline=(70, 70, 90), width=2)
                d.ellipse([bx + 17, by + 11, bx + 51, by + 45],
                          fill=(52, 52, 68))
                d.ellipse([bx + 25, by + 19, bx + 43, by + 37],
                          fill=(28, 28, 38))
        veu = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
        ImageDraw.Draw(veu).rectangle(
            [258, palco_y + 62, 702, palco_y + 150],
            fill=(5, 3, 12, 120))
        img.alpha_composite(veu)
        d = ImageDraw.Draw(img, 'RGBA')
    for lado in (0, 1):
        tx = 898 if lado else 62
        d.rectangle([tx - 7, 300 + cam_y, tx + 7, 468 + cam_y],
                    fill=(16, 26, 20))
        for cx, cy, r in ((tx, 262, 58), (tx - 40, 292, 40),
                          (tx + 40, 292, 40)):
            d.ellipse([cx - r, cy + cam_y - r, cx + r,
                       cy + cam_y + r], fill=(16, 26, 20))
        px = 832 if lado else 128
        d.rectangle([px - 3, 252 + cam_y, px + 3, 468 + cam_y],
                    fill=(40, 42, 54))
        halo = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
        ImageDraw.Draw(halo).ellipse(
            [px - 34, 210 + cam_y, px + 34, 278 + cam_y],
            fill=(255, 220, 150, 60))
        img.alpha_composite(halo)
        d = ImageDraw.Draw(img, 'RGBA')
        d.ellipse([px - 10, 234 + cam_y, px + 10, 254 + cam_y],
                  fill=(255, 226, 160))
    d.rectangle([0, 468 + cam_y, 960, 540 + cam_y],
                fill=(30, 32, 46))
    pocao = Image.new('RGBA', (960, 540), (0, 0, 0, 0))
    ImageDraw.Draw(pocao).ellipse(
        [300, 460 + cam_y, 660, 512 + cam_y],
        fill=(220, 232, 255, 36))
    img.alpha_composite(pocao)
    return img


def elenco(vencedor):
    amigos = [i for i in range(6) if i != vencedor]
    if vencedor == 6:
        return amigos[:3] + [6] + amigos[3:]
    return amigos[:2] + [vencedor] + amigos[2:]


def posicoes(n):
    return ([80, 205, 330, 480, 630, 755, 880] if n >= 7
            else [95, 245, 395, 565, 715, 865])


def balao(d, cx, centro_y, linhas):
    maior = max(d.textlength(l, font=fonte(18)) for l in linhas)
    meia = min(168, max(52, maior / 2 + 18))
    x = min(max(cx, meia + 8), 960 - meia - 8)
    meia_alt = 34 if len(linhas) > 1 else 23
    d.rounded_rectangle([x - meia + 3, centro_y - meia_alt + 3,
                         x + meia + 3, centro_y + meia_alt + 3],
                        12, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x - meia, centro_y - meia_alt,
                         x + meia, centro_y + meia_alt], 12,
                        fill=(245, 245, 250, 238),
                        outline=(30, 27, 45), width=3)
    rabo_x = min(max(cx, x - meia + 18), x + meia - 18)
    d.polygon([(rabo_x - 9, centro_y + meia_alt - 2),
               (rabo_x + 11, centro_y + meia_alt - 2),
               (cx, centro_y + meia_alt + 22)],
              fill=(245, 245, 250, 238))
    y0 = centro_y - (len(linhas) - 1) * 12 - 8
    for i, linha in enumerate(linhas):
        texto(d, linha, x, y0 + i * 24, 18, (30, 27, 45))


def achatar(img):
    fundo = Image.new('RGBA', img.size, (8, 5, 20, 255))
    fundo.alpha_composite(img)
    return fundo.convert('RGB')


def cena1_usina():
    img = Image.open(RAIZ / 'app/src/main/assets/cenarios'
                     / 'bar.png').convert('RGBA') \
        .resize((960, 540), Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA')
    # sombra se desfazendo: aura + brasas + silhueta sumindo
    d.ellipse([520, 428, 800, 486], fill=(120, 20, 40, 55))
    for i in range(26):
        ex = 545 + (i * 83) % 230
        subida = (2.6 * (26 + (i % 4) * 9) + i * 37) % 150
        ey = 472 - subida
        alfa = int(0.78 * 255 * (1 - subida / 150))
        cor = (255, 70, 70, alfa) if i % 3 == 0 \
            else (168, 85, 247, alfa)
        r = 2.5 + (i % 3) * 1.2
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=cor)
    sombra_chao(d, 660, 474, 105, 72)
    sprite(img, 6, 'cair', 660, 480, 72, flip=True, alfa=0.78,
           silhueta=True)
    d = ImageDraw.Draw(img, 'RGBA')
    sombra_chao(d, 340, 474, 72)
    sprite(img, 0, 'vitoria', 340, 474, 302)
    d = ImageDraw.Draw(img, 'RGBA')
    legenda(d, 1, 'O Assombrado caiu na Usina do Metal',
            'e a sombra se desfez no ar...')
    achatar(img).save(SAIDA / '276-cutscene-cena1-usina.png')


def cena2_praca():
    vencedor = 3  # Piu: balao do quack
    img = praca(0)
    el, pos = elenco(vencedor), posicoes(6)
    x_venc = pos[el.index(vencedor)]
    d = ImageDraw.Draw(img, 'RGBA')
    for k, idx in enumerate(el):
        eh_venc = idx == vencedor
        # turma ja entrou (t=3s): poses de comemoracao/idle
        pose = 'vitoria2' if eh_venc else (
            'taunt2' if k % 3 == 0 else 'idle2')
        altura = 262 if eh_venc else 228
        base = 474 if eh_venc else 470
        sombra_chao(d, pos[k], base, 52)
        sprite(img, idx, pose, pos[k], base, altura,
               flip=pos[k] > x_venc)
    d = ImageDraw.Draw(img, 'RGBA')
    balao(d, x_venc, 474 - 262 - 62,
          ['Rimei, rodei e venci...', 'qua-qua!'])
    legenda(d, 2, 'Na praça do show, a turma chegou',
            'pra comemorar com PIU.')
    achatar(img).save(SAIDA / '277-cutscene-cena2-praca-piu.png')


def cena3_palco():
    vencedor = 4  # Mushi
    img = praca(0)
    d = ImageDraw.Draw(img, 'RGBA')
    # confete ATRAS dos sprites
    cores = [OURO, (168, 85, 247), (239, 68, 68),
             (74, 222, 128), (56, 189, 248)]
    for i in range(80):
        cx = (i * 137.5) % 960 + math.sin(2.4 + i * 1.7) * 14
        cy = -16 + (3.0 * (55 + (i % 5) * 16) + i * 89) % 500
        ang = math.radians((3.0 * 160 + i * 47) % 360)
        pts = []
        for dx, dy in ((-5, -2.5), (5, -2.5), (5, 2.5),
                       (-5, 2.5)):
            pts.append((cx + dx * math.cos(ang)
                        - dy * math.sin(ang),
                        cy + dx * math.sin(ang)
                        + dy * math.cos(ang)))
        d.polygon(pts, fill=cores[i % len(cores)])
    el, pos = elenco(vencedor), posicoes(6)
    x_venc = pos[el.index(vencedor)]
    for k, idx in enumerate(el):
        eh_venc = idx == vencedor
        pula = abs(math.sin(3.0 * 4.6 + k * 1.1)) \
            * (10 if eh_venc else 7)
        altura = 278 if eh_venc else 232
        base = (476 if eh_venc else 472) - pula
        pose = 'vitoria2' if eh_venc else (
            'taunt2' if k % 2 == 0 else 'idle2')
        sombra_chao(d, pos[k], 476 if eh_venc else 472, 52)
        sprite(img, idx, pose, pos[k], base, altura,
               flip=pos[k] > x_venc)
    d = ImageDraw.Draw(img, 'RGBA')
    legenda(d, 3, 'Mushi falou, dramatizou e projetou:',
            'o drama passa, o talento fica, amigo!')
    achatar(img).save(SAIDA / '278-cutscene-cena3-palco-mushi.png')


def cena4_logo():
    img = praca(400)
    logo = Image.open(RAIZ / 'app/src/main/assets/logo.png') \
        .convert('RGBA')
    larg = int(196 * logo.width / logo.height)
    logo = logo.resize((larg, 196), Image.LANCZOS)
    img.alpha_composite(logo, (480 - larg // 2, 138 - 98))
    d = ImageDraw.Draw(img, 'RGBA')
    texto(d, 'By DarknessMetal7', 480, 238, 19, LILAS,
          bold=False)
    texto(d, 'VOCÊ VENCEU!', 480, 278, 56, OURO)
    texto(d, 'DARKNESS OF THE MOON', 480, 342, 30, BRANCO)
    texto(d, 'PONTOS DO ARCADE: 012340', 480, 378, 22, OURO)
    legenda(d, 4, 'Obrigado por jogar!',
            'A turma continua junta, no mesmo jogo.')
    achatar(img).save(SAIDA / '279-cutscene-cena4-logo.png')


def painel_fluxo():
    img = Image.new('RGBA', (960, 540), (10, 6, 26, 255))
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(27):
        f = i / 27
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(12 + 14 * f), int(7 + 6 * f),
                          int(36 - 14 * f)))
    texto(d, 'CUTSCENE DO FINAL DO ARCADE · 0.54.0', 480, 18,
          30, BRANCO)
    texto(d, 'venceu o chefão Assombrado → 4 cenas (~20,5s) → '
             'ending → pontuações/recorde', 480, 58, 17, LILAS,
          bold=False)
    cenas = [('1 · USINA (5s)', 'sombra caindo e se '
              'desfazendo, vencedor comemorando'),
             ('2 · PRAÇA (6s)', 'turma entrando + 2 balões de '
              'reação do vencedor'),
             ('3 · PALCO (5s)', 'confete atrás dos sprites + '
              'frase final'),
             ('4 · LUA/LOGO (4,5s)', 'VOCÊ VENCEU! + nome + '
              'pontos')]
    for i, (titulo, desc) in enumerate(cenas):
        x0 = 36 + i * 228
        d.rounded_rectangle([x0, 96, x0 + 212, 196], 12,
                            fill=(24, 12, 44, 235),
                            outline=OURO if i == 0 else ROXO,
                            width=3)
        texto(d, titulo, x0 + 106, 106, 18, OURO)
        palavras, linhas, atual = desc.split(), [], ''
        for p in palavras:
            if len(atual) + len(p) > 24:
                linhas.append(atual)
                atual = p
            else:
                atual = (atual + ' ' + p).strip()
        linhas.append(atual)
        for j, linha in enumerate(linhas):
            texto(d, linha, x0 + 106, 134 + j * 20, 14,
                  BRANCO, bold=False)
        if i < 3:
            texto(d, '▶', x0 + 220, 132, 22, OURO)
    texto(d, 'toque avança a cena · PULAR/voltar → ending '
             'direto · sem farm de pontos',
          480, 204, 15, (134, 239, 172), bold=False)
    texto(d, 'campeão/ending/recorde íntegros em 1v1/2v2/3v3 '
             'e jogando de Assombrado',
          480, 222, 15, (134, 239, 172), bold=False)
    falas = [('DARKNESS', '“A gente conseguiu, parceiro!”'),
             ('BATUTA', '“Death metal, punk e vitória, turma!”'),
             ('NUSCAS', '“Processei tudo... e venci, no meu '
              'tempo.”'),
             ('PIU', '“Rimei, rodei e venci... qua-qua!”'),
             ('MUSHI', '“Falei, dramatizei e projetei todo '
              'mundo!”'),
             ('ALEX', '“Foi fácil, juro! Podem concordar!”'),
             ('ASSOMBRADO', '“...” (Darkness: “Ele copiou a '
              'gente... e venceu.”)')]
    d.rounded_rectangle([96, 246, 864, 482], 14,
                        fill=(16, 10, 34, 235), outline=ROXO,
                        width=3)
    texto(d, 'BALÃO DO VENCEDOR NA CENA 2 (o 2º é a reação '
             'de um amigo)', 480, 254, 16, OURO)
    for i, (nome, fala) in enumerate(falas):
        y = 286 + i * 27
        texto(d, nome, 250, y, 16, LILAS, ancora='ra')
        texto(d, fala, 268, y, 16, BRANCO, bold=False,
              ancora='la')
    texto(d, 'ESPELHO 0.54.0 · não é captura do aparelho',
          480, 496, 15, OURO)
    achatar(img).save(SAIDA / '280-cutscene-fluxo-falas.png')


if __name__ == '__main__':
    cena1_usina()
    cena2_praca()
    cena3_palco()
    cena4_logo()
    painel_fluxo()
    print('renders 276-280 gerados')
