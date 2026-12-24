#!/usr/bin/env python3
"""Renders-espelho 542-544 (0.143.0): desenho
novo do Nuscas, opcao D. Espelho conferido com
os sprites reais do jogo na escala/ancora do
motor (altura 348 x alturaEscala 1,02 x
fatorPose, largura x larguraEscala 0,8204 do
Nuscas, centro nos pes), nao e captura do
aparelho. Guardados, nao mostrar ainda (Regra
das 3 imagens/3h)."""
import io
import pathlib
import zipfile

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FATOR = {'n_chama': 0.98, 'n_giro_baixo': 0.90,
         'n_giro_alto': 0.96, 'bloquear2': 0.97,
         'chute': 0.96}
LARGURA_ESCALA = {'nuscas': 0.8204, 'guigo': 1.0}


def fonte(tam):
    return ImageFont.truetype(FB, tam)


def fundo():
    im = Image.new('RGB', (960, 540), (13, 6, 28))
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(540):
        c = (13 + y // 28, 6, 28 + y // 18)
        d.line([(0, y), (960, y)], fill=c)
    d.ellipse([790, 36, 884, 130], fill=(226, 232, 240))
    d.ellipse([762, 24, 856, 118], fill=(16, 7, 32))
    for i in range(70):
        x = (i * 137) % 950 + 5
        y = (i * 89) % 300 + 8
        d.ellipse([x, y, x + 2, y + 2],
                  fill=(216, 180, 254, 150))
    for x, h in [(0, 190), (110, 250), (640, 220),
                 (790, 280), (900, 180)]:
        d.rectangle([x, 470 - h, x + 105, 470],
                    fill=(24, 14, 44))
        for j in range(14):
            wx = x + 12 + (j % 3) * 30
            wy = 470 - h + 18 + (j // 3) * 38
            d.rectangle([wx, wy, wx + 13, wy + 17],
                        fill=(250, 204, 21, 90))
    d.rectangle([0, 468, 960, 540], fill=(18, 9, 36))
    d.line([(0, 468), (960, 468)],
           fill=(139, 92, 246), width=3)
    return im, d


def desenha(im, sprite, cx, base, altura, pasta='nuscas'):
    larg = int(sprite.width * altura / sprite.height *
               LARGURA_ESCALA.get(pasta, 1.0))
    s = sprite.resize((max(1, larg), altura), Image.LANCZOS)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 70, base - 10, cx + 70, base + 8],
              fill=(0, 0, 0, 130))
    im.paste(s, (cx - larg // 2, base - altura), s)


def pose(pasta, nome, espelhar=False):
    s = Image.open(
        SPR / pasta / 'skin1' / f'{nome}.png'
    ).convert('RGBA')
    if espelhar:
        s = s.transpose(Image.FLIP_LEFT_RIGHT)
    return s


def texto(d, s, x, y, tam, cor, ancora='mm'):
    d.text((x + 2, y + 2), s, font=fonte(tam),
           fill=(0, 0, 0), anchor=ancora)
    d.text((x, y), s, font=fonte(tam), fill=cor,
           anchor=ancora)


def retrato(im, d, pasta, fx0, fx1, x, y, lado, moldura,
            espelhar=False):
    """Recorte quadrado do rosto do idle (HUD
    retrato Opcao A), igual ao motor."""
    bmp = pose(pasta, 'idle')
    src_x0 = int(bmp.width * fx0)
    src_lado = min(int(bmp.width * fx1) - src_x0,
                   bmp.height)
    recorte = bmp.crop((src_x0, 0, src_x0 + src_lado,
                        src_lado)).resize(
                            (lado, lado), Image.LANCZOS)
    if espelhar:  # lado direito olha pro centro
        recorte = recorte.transpose(
            Image.FLIP_LEFT_RIGHT)
    d.rectangle([x - 3, y - 3, x + lado + 3, y + lado + 3],
                fill=(26, 12, 48), outline=moldura, width=4)
    im.paste(recorte, (x, y), recorte)


def hud(im, d):
    retrato(im, d, 'nuscas', 0.34, 0.90, 36, 24, 72,
            (250, 204, 21))
    retrato(im, d, 'guigo', 0.38, 1.0, 852, 24, 72,
            (239, 68, 68), espelhar=True)
    for x0, nome, virado in [(118, 'NUSCAS', False),
                             (842, 'DARKNESS', True)]:
        largura = 300
        ini = x0 if not virado else x0 - largura
        d.rectangle([ini, 30, ini + largura, 52],
                    fill=(30, 16, 52),
                    outline=(216, 180, 254), width=2)
        d.rectangle([ini + 3, 33,
                     ini + largura - 40, 49],
                    fill=(74, 222, 128))
        texto(d, nome, ini + (largura if virado else 0),
              66, 17, (255, 255, 255),
              'rm' if virado else 'lm')
    texto(d, '99', 480, 44, 34, (250, 204, 21))


# 542: tira da assinatura D (sequencia da folha)
im, d = fundo()
quadros = [('n_chama', 'CHAMA'), ('idle2', 'PREPARA'),
           ('n_giro_baixo', 'GIRO BAIXO'),
           ('n_giro_alto', 'GIRO ALTO!'),
           ('idle3', 'RETORNO'),
           ('idle', 'GUARDA')]
for i, (nome, rotulo) in enumerate(quadros):
    cx = [80, 215, 350, 510, 690, 875][i]
    altura = int(348 * 1.02 * FATOR.get(nome, 1.0) * 0.78)
    desenha(im, pose('nuscas', nome), cx, 470, altura)
    texto(d, rotulo, cx, 500, 15, (216, 180, 254))
texto(d, 'NUSCAS — DESENHO NOVO D (GIRO SAMAMBAIA)',
      480, 44, 26, (255, 255, 255))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 76, 15, (196, 181, 253))
im.save(RAIZ / 'renders/542-nuscas-d-assinatura-tira.png')

# 543: luta, giro alto D na guarda do Darkness
im, d = fundo()
hud(im, d)
desenha(im, pose('nuscas', 'n_giro_alto'), 330, 470,
        int(348 * 1.02 * 0.96))
desenha(im, pose('guigo', 'bloquear2', espelhar=True),
        600, 470, int(348 * 1.02 * 0.97), pasta='guigo')
# faisca de contato na frente da hitbox (+120 do centro)
for dx, dy, comp in [(0, 0, 46), (-14, -30, 34),
                     (-14, 30, 34), (16, -18, 28)]:
    d.line([(450 + dx, 262 + dy),
            (450 + dx + comp, 262 + dy)],
           fill=(250, 204, 21), width=5)
texto(d, 'GIRO SAMAMBAIA TOTAL!', 480, 140, 30,
      (252, 211, 77))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 170, 15, (196, 181, 253))
im.save(RAIZ / 'renders/543-nuscas-d-giro-luta.png')

# 544: antes/agora (idle e golpe) + retrato HUD
antes_zip = zipfile.ZipFile(
    RAIZ / 'tools/sprites-nuscas-antes-v143-nuscas-d.zip')


def pose_antes(nome):
    dados = antes_zip.read(f'{nome}.png')
    return Image.open(io.BytesIO(dados)).convert('RGBA')


im, d = fundo()
d.line([(480, 90), (480, 470)], fill=(139, 92, 246),
       width=3)
desenha(im, pose_antes('idle'), 150, 470, int(348 * 1.02))
desenha(im, pose_antes('chute'), 370, 470,
        int(348 * 1.02 * 0.96))
desenha(im, pose('nuscas', 'idle'), 600, 470,
        int(348 * 1.02))
desenha(im, pose('nuscas', 'n_giro_alto'), 820, 470,
        int(348 * 1.02 * 0.96))
retrato(im, d, 'nuscas', 0.34, 0.90, 880, 96, 64,
        (250, 204, 21))
texto(d, 'ANTES', 240, 44, 22, (252, 165, 165))
texto(d, 'AGORA — OPÇÃO D (rosto limpo)', 720, 44, 22,
      (134, 239, 172))
texto(d, 'render-espelho, não é captura do aparelho',
      480, 512, 15, (196, 181, 253))
im.save(RAIZ / 'renders/544-nuscas-d-antes-agora.png')
print('renders 542-544 gerados')
