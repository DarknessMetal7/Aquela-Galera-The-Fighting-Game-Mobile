#!/usr/bin/env python3
"""Renders-espelho 267-269 da intro/telas finais 0.51.0.

Espelha em Python as telas novas do MainActivity.kt (960x540):
267 intro na praca (baloes com largura medida, POW), 268
COMANDOS paginado legivel (pagina 1 de 4), 269 ending do
Darkness (cenario suave, filete dourado). Sprites/logo/cenario
reais do jogo. ESPELHO: nao e captura do aparelho.
"""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
SAIDA = RAIZ / 'renders'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (139, 92, 246); OURO = (250, 204, 21); LILAS = (216, 180, 254)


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
    ImageDraw.Draw(halo).ellipse([748 - 78, 118 - 78, 748 + 78, 118 + 78],
                                 fill=(168, 85, 247, 46))
    img.alpha_composite(halo)
    d.ellipse([748 - 46, 118 - 46, 748 + 46, 118 + 46],
              fill=(232, 224, 252))
    d.ellipse([723, 99, 741, 117], fill=(202, 188, 238))
    return d


def painel(d, x0, y0, x1, y1, destaque=False, corte=18):
    pts = [(x0 + corte, y0), (x1, y0), (x1 - corte, y1), (x0, y1)]
    d.polygon(pts, fill=(24, 12, 44, 235))
    d.line(pts + [pts[0]], fill=OURO if destaque else ROXO, width=3)


def sprite(img, quem, pose, cx, base, altura, flip=False):
    im = Image.open(SPR / quem / 'skin1' / f'{pose}.png').convert('RGBA')
    larg = int(altura * im.width / im.height * 0.82)
    im = im.resize((larg, altura), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(im, (int(cx - larg / 2), int(base - altura)))


def rotulo(d, s):
    d.rectangle([0, 514, 960, 540], fill=(0, 0, 0, 200))
    texto(d, s, 480, 519, 15, OURO)


def balao(d, x, y, fala):
    f = fonte(17)
    meia = min(104, max(46, f.getlength(fala) / 2 + 16))
    d.rounded_rectangle([x - meia + 3, y - 22, x + meia + 3, y + 11],
                        10, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x - meia, y - 26, x + meia, y + 8], 10,
                        fill=(245, 245, 250), outline=(30, 27, 45),
                        width=3)
    d.polygon([(x - 8, y + 8), (x + 10, y + 8), (x, y + 24)],
              fill=(245, 245, 250))
    d.text((x, y - 20), fala, font=f, fill=(30, 27, 45), anchor='ma')


# ---------- 267 intro ----------
img = Image.new('RGBA', (960, 540))
d = fundo_noite(img)
painel(d, 258, 150, 702, 212, True, 20)
texto(d, 'SHOW DE METAL', 480, 162, 36, OURO)
feixes = Image.new('RGBA', (960, 540))
df = ImageDraw.Draw(feixes)
for i in range(5):
    fx = 290 + i * 95
    df.polygon([(fx - 12, 138), (fx + 12, 138), (fx + 70, 468),
                (fx - 70, 468)],
               fill=(255, 220, 160, 22) if i % 2 == 0
               else (168, 85, 247, 26))
img.alpha_composite(feixes)
d = ImageDraw.Draw(img, 'RGBA')
for i in range(5):
    fx = 290 + i * 95
    d.ellipse([fx - 8, 128, fx + 8, 144], fill=(255, 235, 190))
d.rectangle([0, 468, 960, 540], fill=(16, 12, 30))
d.ellipse([300, 460, 660, 512], fill=(220, 232, 255, 36))
chao = 468
amigos = [('guigo', 'idle2', 118, 'Alex, calma!'),
          ('rodolpho', 'bloquear', 232, 'Eita!'),
          ('nuscas', 'taunt2', 730, 'Carregando...'),
          ('piu', 'hit2', 848, 'Qua?!')]
for quem, pose, ax, fala in amigos:
    d.ellipse([ax - 52, chao - 5, ax + 52, chao + 9],
              fill=(0, 0, 0, 130))
    sprite(img, quem, pose, ax, chao + 4, 196, ax > 480)
for quem, pose, ax, fala in amigos:
    balao(d, ax, chao - 238 - (amigos.index((quem, pose, ax, fala)) % 2) * 34, fala)
d.ellipse([356, chao - 6, 480, chao + 11], fill=(0, 0, 0, 145))
d.ellipse([550, chao - 6, 674, chao + 11], fill=(0, 0, 0, 145))
sprite(img, 'alex', 'soco', 418, chao + 4, 242)
sprite(img, 'mushi', 'hit2', 612, chao + 4, 242, True)
ix, iy = 554, chao - 218
for i in range(8):
    import math
    ang = i * 0.7854 + 0.4
    d.line([ix + math.cos(ang) * 14, iy + math.sin(ang) * 14,
            ix + math.cos(ang) * 52, iy + math.sin(ang) * 52],
           fill=(255, 236, 150), width=5)
d.ellipse([ix - 14, iy - 14, ix + 14, iy + 14], fill=(255, 236, 150))
texto(d, 'POW!', ix - 66, iy - 44, 32, OURO)
rotulo(d, 'ESPELHO 0.51.0 · INTRO — balões medidos no texto · não é captura')
img.convert('RGB').save(SAIDA / '267-intro-baloes-medidos.png')

# ---------- 268 comandos paginado ----------
kt = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
ini = kt.index('private fun desenharComandos')
reg = kt[ini:kt.index('Magia do Darkness', ini)]
linhas = [l for l in re.findall(r'^\s+"((?:[^"\\]|\\.)*)",?$', reg, re.M)
          if len(l) > 12]
visuais = []
for i, linha in enumerate(linhas):
    f = fonte(18) if i in (22, 32) else fonte(17, False)
    atual = ''
    for palavra in linha.split(' '):
        teste = palavra if not atual else atual + ' ' + palavra
        if f.getlength(teste) > 790 and atual:
            visuais.append((atual, i)); atual = palavra
        else:
            atual = teste
    if atual:
        visuais.append((atual, i))
paginas = [visuais[i:i + 16] for i in range(0, len(visuais), 16)]
img = Image.new('RGBA', (960, 540))
d = fundo_noite(img)
d.rectangle([0, 0, 960, 540], fill=(5, 3, 14, 150))
painel(d, 60, 36, 900, 512, False, 24)
texto(d, 'COMANDOS', 480, 44, 38, OURO)
texto(d, f'página 1 de {len(paginas)}', 480, 86, 15, (200, 180, 230),
      bold=False)
for j, (linha, i) in enumerate(paginas[0]):
    cab = i in (22, 32)
    cor = OURO if cab else (LILAS if i >= 23 else (255, 255, 255))
    texto(d, linha, 480, 112 + j * 21, 17 if cab else 16, cor,
          bold=cab)
painel(d, 380, 462, 580, 510, True, 16)
texto(d, 'VOLTAR', 480, 472, 25, (255, 255, 255))
painel(d, 630, 462, 840, 510, False, 16)
texto(d, 'PRÓXIMA ▶', 735, 474, 22, (255, 255, 255))
for i in range(len(paginas)):
    cx = 480 + (i - (len(paginas) - 1) / 2) * 22
    r = 5 if i == 0 else 3.5
    d.ellipse([cx - r, 528 - r, cx + r, 528 + r],
              fill=OURO if i == 0 else (216, 180, 254, 110))
img.convert('RGB').save(SAIDA / '268-comandos-paginado-legivel.png')

# ---------- 269 ending ----------
img = Image.open(RAIZ / 'app/src/main/assets/cenarios/bar.png') \
    .convert('RGBA').resize((960, 540), Image.LANCZOS)
veu = Image.new('RGBA', (960, 540), (5, 3, 12, 150))
img.alpha_composite(veu)
d = ImageDraw.Draw(img, 'RGBA')
d.ellipse([150, 470, 326, 488], fill=(0, 0, 0, 140))
sprite(img, 'guigo', 'vitoria', 238, 480, 340)
painel(d, 416, 44, 932, 438, False, 22)
texto(d, 'FINAL', 674, 58, 40, OURO)
d.rectangle([594, 106, 754, 109], fill=OURO)
texto(d, 'DARKNESS OF THE MOON', 674, 116, 25, (255, 255, 255))
texto(d, 'Garras das Trevas', 674, 148, 17, LILAS, bold=False)
linhas_end = ['Darkness Of The Moon, garras das trevas,',
              'cabelão cacheado roxo ao vento da arena.',
              'Estalou os dedos, ansioso até o fim,',
              'e venceu pelo sonho de dez anos atrás:',
              'os amigos todos juntos, no mesmo jogo.']
for i, linha in enumerate(linhas_end):
    d.text((452, 196 + i * 36), linha, font=fonte(20, False),
           fill=(255, 255, 255), anchor='la')
texto(d, 'PONTOS DO ARCADE: 012340', 674, 398, 19, OURO)
texto(d, 'OBRIGADO POR JOGAR!', 480, 462, 28, (255, 255, 255))
painel(d, 352, 502, 608, 536, True, 16)
texto(d, 'CONTINUAR ▶', 480, 508, 20, (255, 255, 255))
d.rectangle([0, 0, 430, 26], fill=(0, 0, 0, 200))
texto(d, 'ESPELHO 0.51.0 · FINAL — não é captura', 215, 4, 14, OURO)
img.convert('RGB').save(SAIDA / '269-ending-darkness-final.png')
print('renders 267-269 gerados; paginas comandos =', len(paginas))
