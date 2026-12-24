#!/usr/bin/env python3
"""Renders-espelho 175-183 (0.30.6): uma roupa so por
personagem -- elenco, Alex mafioso de chapeu, Mushi tatuador
vermelho/preto, Nuscas casaco+touca, Piu azul detalhado,
lutas com HUD retrato Opcao A e selecao sem botao ROUPA.
Sprites reais dos assets, geometria 960x540 espelhada do jogo.
NAO e captura do aparelho."""
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFont

BASE = os.path.join(os.path.dirname(__file__), '..')
SPR = os.path.join(BASE, 'app/src/main/assets/sprites')
CEN = os.path.join(BASE, 'app/src/main/assets/cenarios/bar.png')
OUT = os.path.join(BASE, 'renders')
W, H = 960, 540
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FN = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
LARG = {'guigo': 1.0, 'rodolpho': 0.7336, 'nuscas': 0.8204,
        'piu': 0.8204, 'mushi': 0.7102, 'alex': 0.6931}
NOMES = {'guigo': 'DARKNESS', 'rodolpho': 'BATUTA',
         'nuscas': 'NUSCAS', 'piu': 'PIU', 'mushi': 'MUSHI',
         'alex': 'ALEX'}
ROUPAS = {'guigo': 'Trevas Profundas', 'rodolpho': 'Clássico',
          'nuscas': 'Casaco e Touca', 'piu': 'Azul Detalhado',
          'mushi': 'Tatuador Vermelho e Preto',
          'alex': 'Paletó e Chapéu de Máfia'}
CORES = {'guigo': (192, 132, 252), 'rodolpho': (248, 113, 113),
         'nuscas': (74, 222, 128), 'piu': (56, 189, 248),
         'mushi': (248, 113, 113), 'alex': (251, 146, 60)}


def sprite(nome, pose='idle'):
    return Image.open(os.path.join(
        SPR, nome, f'skin1/{pose}.png')).convert('RGBA')


def fundo(escuro=0.62):
    bg = Image.open(CEN).convert('RGBA').resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(escuro)
    veu = Image.new('RGBA', (W, H), (8, 4, 18, 90))
    bg.alpha_composite(veu)
    return bg


def lutador(bg, nome, pose, cx, chao, altura, espelhar=False,
            sombra=False):
    im = sprite(nome, pose)
    w = round(im.width * altura / im.height * LARG[nome])
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if sombra:
        alfa = im.getchannel('A')
        sil = Image.new('RGBA', im.size, (5, 3, 14, 255))
        sil.putalpha(alfa)
        d = ImageDraw.Draw(sil)
        ex = round(w * (0.38 if espelhar else 0.62))
        ey = round(altura * 0.10)
        d.ellipse([ex - 7, ey - 3, ex + 7, ey + 3],
                  fill=(255, 60, 60, 255))
        im = sil
    # sombra no chao
    d = ImageDraw.Draw(bg, 'RGBA')
    d.ellipse([cx - w * 0.34, chao - 9, cx + w * 0.34, chao + 7],
              fill=(0, 0, 0, 150))
    bg.alpha_composite(im, (cx - w // 2, chao - altura))
    return w


def titulo(bg, texto, sub):
    d = ImageDraw.Draw(bg, 'RGBA')
    d.rectangle([0, 0, W, 86], fill=(10, 5, 24, 225))
    d.text((W // 2, 34), texto, font=ImageFont.truetype(FB, 31),
           fill=(250, 204, 21), anchor='mm',
           stroke_width=2, stroke_fill='black')
    d.text((W // 2, 66), sub, font=ImageFont.truetype(FN, 16),
           fill=(230, 220, 255), anchor='mm')


def rodape(bg, texto):
    d = ImageDraw.Draw(bg, 'RGBA')
    d.rectangle([0, H - 26, W, H], fill=(10, 5, 24, 255))
    d.text((W // 2, H - 13), texto,
           font=ImageFont.truetype(FB, 12),
           fill=(216, 180, 254), anchor='mm')


def salvar(bg, nome):
    os.makedirs(OUT, exist_ok=True)
    bg.convert('RGB').save(os.path.join(OUT, nome))
    print(nome)


# 175: elenco, uma roupa so
bg = fundo(0.55)
titulo(bg, 'UMA ROUPA SÓ POR PERSONAGEM',
       'Darkness e Batuta mantidos · Alex mafioso · Mushi tatuador · '
       'Nuscas casaco e touca · Piu detalhado')
ordem = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi', 'alex']
for i, nome in enumerate(ordem):
    cx = 82 + i * 136
    lutador(bg, nome, 'idle', cx, 452, 330)
    d = ImageDraw.Draw(bg, 'RGBA')
    d.text((cx, 470), NOMES[nome], font=ImageFont.truetype(FB, 15),
           fill='white', anchor='mm')
    d.text((cx, 490), ROUPAS[nome].split(' e ')[0],
           font=ImageFont.truetype(FN, 11), fill=CORES[nome],
           anchor='mm')
lutador(bg, 'guigo', 'idle', 905, 452, 330, sombra=True)
d = ImageDraw.Draw(bg, 'RGBA')
d.text((905, 470), 'ASSOMBRADO', font=ImageFont.truetype(FB, 13),
       fill='white', anchor='mm')
d.text((905, 490), 'Olhos Vermelhos', font=ImageFont.truetype(FN, 11),
       fill=(255, 60, 60), anchor='mm')
rodape(bg, 'ESPELHO 0.30.6 · elenco na proporção do Darkness · '
           'não é captura do aparelho')
salvar(bg, '175-elenco-roupa-unica.png')

# 176-179: poses de cada roupa nova
fichas = [
    ('alex', '176-alex-mafioso-chapeu.png',
     'ALEX · MAFIOSO DE PALETÓ E CHAPÉU',
     'Paletó normal estilo Poderoso Chefão · fedora · sem camisa metal',
     [('idle', 'Guarda'), ('soco', 'Soco preciso'),
      ('taunt2', 'Aponta dramático'), ('vitoria2', 'Vitória')]),
    ('mushi', '177-mushi-tatuador.png',
     'MUSHI · TATUADOR VERMELHO E PRETO',
     '@mush.tattooist · avental discreto · flash · fios grisalhos',
     [('idle', 'Guarda'), ('soco', 'Soco'), ('taunt', 'Falando'),
      ('vitoria2', 'Vitória')]),
    ('nuscas', '178-nuscas-casaco-touca.png',
     'NUSCAS · CASACO E TOUCA',
     'Casaco grafite sobre a camiseta verde · touca canelada',
     [('idle', 'Guarda'), ('soco', 'Soco'), ('correr2', 'Corrida'),
      ('vitoria2', 'Vitória')]),
    ('piu', '179-piu-azul-detalhado.png',
     'PIU · AZUL DETALHADO',
     'Mesmo azul e boné · sombreamento, contorno e costuras',
     [('idle', 'Guarda'), ('soco', 'Soco'), ('especial2', 'Freestyle'),
      ('vitoria2', 'Vitória')]),
]
for nome, arquivo, tit, sub, poses in fichas:
    bg = fundo(0.55)
    titulo(bg, tit, sub)
    for i, (pose, rotulo) in enumerate(poses):
        cx = 128 + i * 235
        lutador(bg, nome, pose, cx, 462, 348)
        d = ImageDraw.Draw(bg, 'RGBA')
        d.text((cx, 480), NOMES[nome],
               font=ImageFont.truetype(FB, 16), fill='white',
               anchor='mm')
        d.text((cx, 500), rotulo, font=ImageFont.truetype(FN, 13),
               fill=CORES[nome], anchor='mm')
    rodape(bg, f'ESPELHO 0.30.6 · {ROUPAS[nome]} nas 30 poses · '
               'não é captura do aparelho')
    salvar(bg, arquivo)

# lutas com HUD retrato Opcao A (geometria 0.30.4)
ROSTO = {'guigo': (0.32, 0.76), 'rodolpho': (0.50, 0.88),
         'nuscas': (0.42, 0.82), 'piu': (0.42, 0.90),
         'mushi': (0.44, 0.86), 'alex': (0.54, 0.96)}


def retrato(nome, espelhar=False, sombra=False):
    im = sprite(nome)
    x0, x1 = ROSTO[nome]
    cx0 = int(im.width * x0)
    lado_src = min(int(im.width * x1) - cx0, im.height)
    corte = im.crop((cx0, 0, cx0 + lado_src, lado_src))
    if espelhar:
        corte = corte.transpose(Image.FLIP_LEFT_RIGHT)
    corte = corte.resize((74, 74), Image.LANCZOS)
    caixa = Image.new('RGBA', (80, 80), (26, 12, 48, 255))
    if sombra:
        alfa = corte.getchannel('A')
        sil = Image.new('RGBA', corte.size, (5, 3, 14, 255))
        sil.putalpha(alfa)
        caixa.alpha_composite(sil, (3, 3))
        d = ImageDraw.Draw(caixa)
        d.ellipse([44, 24, 54, 30], fill=(255, 60, 60, 255))
    else:
        caixa.alpha_composite(corte, (3, 3))
    return caixa


def hud(bg, esq, dir_, nome_esq, nome_dir, sombra_dir=False):
    d = ImageDraw.Draw(bg, 'RGBA')
    for esquerda, frac in [(True, 0.82), (False, 0.64)]:
        x0 = 28 if esquerda else 532
        pts = [(x0, 16), (x0 + 400, 16), (x0 + 376, 56), (x0, 56)] \
            if esquerda else \
            [(x0 + 24, 16), (x0 + 400, 16), (x0 + 400, 56), (x0, 56)]
        d.polygon(pts, fill=(74, 12, 18, 255),
                  outline=(210, 216, 232), width=3)
        vw = int(400 * frac)
        vida = [(x0, 16), (x0 + vw, 16), (x0 + vw - 24, 56), (x0, 56)] \
            if esquerda else \
            [(x0 + 400 - vw + 24, 16), (x0 + 400, 16),
             (x0 + 400, 56), (x0 + 400 - vw, 56)]
        d.polygon(vida, fill=(52, 220, 110, 255))
    d.rounded_rectangle([436, 8, 524, 82], 10, fill=(8, 6, 20, 235),
                        outline=(250, 204, 21), width=3)
    d.text((480, 66), '∞', font=ImageFont.truetype(FB, 50),
           fill='white', anchor='ms')
    bg.alpha_composite(retrato(esq), (24, 62))
    bg.alpha_composite(retrato(dir_, espelhar=True,
                               sombra=sombra_dir), (856, 62))
    d.rectangle([26, 64, 102, 140], outline=(250, 204, 21), width=4)
    d.rectangle([858, 64, 934, 140], outline=(248, 113, 113), width=4)
    d.text((114, 100), nome_esq, font=ImageFont.truetype(FB, 30),
           fill='white', anchor='ls', stroke_width=2,
           stroke_fill='black')
    d.text((846, 100), nome_dir, font=ImageFont.truetype(FB, 30),
           fill='white', anchor='rs', stroke_width=2,
           stroke_fill='black')
    for esquerda, rotulo in [(True, 'ENERGIA  x2'),
                             (False, 'ENERGIA  x1')]:
        x0 = 28 if esquerda else 692
        d.polygon([(x0, 500), (x0 + 240, 500), (x0 + 226, 528),
                   (x0, 528)], fill=(8, 18, 34, 255),
                  outline=(190, 220, 245), width=3)
        d.text((x0 + 12 if esquerda else x0 + 228, 520), rotulo,
               font=ImageFont.truetype(FB, 15), fill=(210, 240, 255),
               anchor='lm' if esquerda else 'rm')


# 180: Darkness garra x Alex de chapeu
bg = fundo(0.72)
lutador(bg, 'guigo', 'soco', 330, 474, 355)
lutador(bg, 'alex', 'idle', 650, 474, 355, espelhar=True)
hud(bg, 'guigo', 'alex', 'DARKNESS', 'ALEX')
rodape(bg, 'ESPELHO 0.30.6 · Darkness de garra aberta x Alex mafioso '
           '· não é captura do aparelho')
salvar(bg, '180-luta-darkness-alex-mafioso.png')

# 181: Mushi tatuador x Nuscas casaco e touca
bg = fundo(0.72)
lutador(bg, 'mushi', 'soco', 320, 474, 355)
lutador(bg, 'nuscas', 'bloquear', 660, 474, 355, espelhar=True)
hud(bg, 'mushi', 'nuscas', 'MUSHI', 'NUSCAS')
rodape(bg, 'ESPELHO 0.30.6 · Mushi tatuador x Nuscas de casaco e '
           'touca · não é captura do aparelho')
salvar(bg, '181-luta-mushi-tatuador-nuscas.png')

# 182: Piu detalhado x Assombrado olhos vermelhos
bg = fundo(0.72)
lutador(bg, 'piu', 'especial2', 320, 474, 355)
lutador(bg, 'piu', 'idle', 660, 474, 355, espelhar=True, sombra=True)
hud(bg, 'piu', 'piu', 'PIU', 'ASSOMBRADO', sombra_dir=True)
rodape(bg, 'ESPELHO 0.30.6 · Piu detalhado x Assombrado de olhos '
           'vermelhos fixos · não é captura do aparelho')
salvar(bg, '182-luta-piu-assombrado.png')

# 183: selecao sem botao ROUPA (placas com a roupa unica)
bg = fundo(0.5)
d = ImageDraw.Draw(bg, 'RGBA')
lutador(bg, 'alex', 'idle', 138, 542, 470)
lutador(bg, 'mushi', 'idle', 822, 542, 470, espelhar=True)
# placas do topo (sem setas, sem ROUPA)
d.text((14, 24), '1P', font=ImageFont.truetype(FB, 15),
       fill=(250, 204, 21), anchor='lm')
d.text((250, 24), ROUPAS['alex'], font=ImageFont.truetype(FN, 13),
       fill=(216, 180, 254), anchor='rm')
d.rectangle([14, 30, 250, 52], fill=(250, 204, 21))
d.text((132, 47), 'ALEX', font=ImageFont.truetype(FB, 16),
       fill=(30, 16, 8), anchor='mm')
d.text((710, 24), ROUPAS['mushi'], font=ImageFont.truetype(FN, 13),
       fill=(216, 180, 254), anchor='lm')
d.text((946, 24), '2P', font=ImageFont.truetype(FB, 15),
       fill=(248, 113, 113), anchor='rm')
d.rectangle([710, 30, 946, 52], fill=(220, 38, 38))
d.text((828, 47), 'MUSHI', font=ImageFont.truetype(FB, 16),
       fill='white', anchor='mm')
d.rounded_rectangle([424, 8, 536, 38], 8, fill=(30, 18, 54, 230),
                    outline=(139, 92, 246), width=2)
d.text((480, 29), '≡ VOLTAR', font=ImageFont.truetype(FB, 17),
       fill='white', anchor='mm')
d.text((480, 102), 'VS CPU 1 VS 1 · ESCOLHA O 1º DO SEU TIME',
       font=ImageFont.truetype(FN, 15), fill=(216, 180, 254),
       anchor='mm')
# grade central com retratos
celulas = ['guigo', 'rodolpho', 'nuscas', 'piu', 'mushi', 'alex']
for linha, colunas in enumerate([6, 10, 10, 6]):
    largura = colunas * 38 + (colunas - 1) * 2
    x0 = 480 - largura // 2
    y0 = 150 + linha * 66
    for coluna in range(colunas):
        idx = linha * 10 + coluna if linha in (1, 2) else coluna
        r = [x0 + coluna * 40, y0, x0 + coluna * 40 + 38, y0 + 64]
        d.rectangle(r, fill=(24, 14, 44, 220),
                    outline=(109, 40, 217), width=2)
        if linha == 0 and coluna < 6:
            nome = celulas[coluna]
            im = sprite(nome)
            im.thumbnail((36, 62))
            bg.alpha_composite(im, (r[0] + 1, r[1] + 1))
            if nome == 'alex':
                d.rectangle([r[0] - 3, r[1] - 3, r[2] + 3, r[3] + 3],
                            outline=(250, 204, 21), width=3)
            if nome == 'mushi':
                d.rectangle([r[0] - 3, r[1] - 3, r[2] + 3, r[3] + 3],
                            outline=(248, 113, 113), width=3)
        else:
            d.text(((r[0] + r[2]) // 2, (r[1] + r[3]) // 2), '?',
                   font=ImageFont.truetype(FB, 22),
                   fill=(120, 100, 160), anchor='mm')
d.polygon([(6, 408), (270, 408), (254, 452), (6, 452)],
          fill=(109, 40, 217, 235))
d.polygon([(690, 408), (954, 408), (954, 452), (706, 452)],
          fill=(153, 27, 27, 235))
d.text((138, 442), 'ALEX', font=ImageFont.truetype(FB, 36),
       fill='white', anchor='mm')
d.text((822, 442), 'MUSHI', font=ImageFont.truetype(FB, 36),
       fill='white', anchor='mm')
d.text((138, 470), 'Freire · Preciso · Dramático',
       font=ImageFont.truetype(FN, 14), fill=(216, 180, 254),
       anchor='mm')
d.text((822, 470), 'Sales Mushimba · Judô · Talento e Drama',
       font=ImageFont.truetype(FN, 14), fill=(216, 180, 254),
       anchor='mm')
rodape(bg, 'ESPELHO 0.30.6 · seleção sem botão ROUPA · uma roupa '
           'só · não é captura do aparelho')
salvar(bg, '183-selecao-sem-roupa.png')
print('renders 175-183 prontos')
