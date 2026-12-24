#!/usr/bin/env python3
"""Renders-espelho 293-295 do REPLAY 0.59.0.

Espelho (nao e captura do aparelho): sprites reais dos
assets + geometria da implementacao no MainActivity.kt
(barra 110,448-850,534 com 5 botoes; menu de 7 itens com
passo 45; botao REPLAY do fim em 736,28-928,72; gravacao
30 quadros/s com decimacao ate 6000 quadros).
293: reproducao na luta (Darkness garra x Alex) + barra.
294: onde assiste (menu com REPLAY + fim de luta).
295: fluxo gravar -> salvar -> reproduzir + tetos.
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PASTAS = {'DARKNESS': 'guigo', 'BATUTA': 'rodolpho',
          'NUSCAS': 'nuscas', 'PIU': 'piu', 'MUSHI': 'mushi',
          'ALEX': 'alex'}
W, H = 960, 540
FUNDO = (16, 10, 28)
AMARELO = (250, 204, 21)
VERMELHO = (239, 68, 68)
VERDE = (52, 220, 110)
ROXO = (168, 85, 247)
ROXO_CLARO = (216, 180, 254)
BRANCO = (255, 255, 255)
PAINEL = (26, 16, 44)


def fonte(tam, negrito=True):
    nome = 'DejaVuSans-Bold.ttf' if negrito else 'DejaVuSans.ttf'
    for base in ('/usr/share/fonts/truetype/dejavu/', ''):
        try:
            return ImageFont.truetype(base + nome, tam)
        except OSError:
            continue
    return ImageFont.load_default()


def base(titulo, sub):
    img = Image.new('RGB', (W, H), FUNDO)
    d = ImageDraw.Draw(img, 'RGBA')
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(16 + y // 18, 10, 28 + y // 12))
    d.text((W // 2, 30), titulo, font=fonte(28), fill=BRANCO,
           anchor='mm', stroke_width=2, stroke_fill=(60, 20, 90))
    d.text((W // 2, 60), sub, font=fonte(15, False),
           fill=ROXO_CLARO, anchor='mm')
    d.text((W - 12, H - 14), 'espelho · não é captura do aparelho',
           font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
    return img, d


def sprite(nome, altura, pose='idle', espelhar=False):
    caminho = (RAIZ / 'app/src/main/assets/sprites' /
               PASTAS[nome] / 'skin1' / f'{pose}.png')
    im = Image.open(caminho).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    largura = max(1, int(im.width * altura / im.height))
    im = im.resize((largura, altura), Image.LANCZOS)
    if espelhar:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def colar(img, nome, cx, base_y, altura, pose='idle',
          espelhar=False):
    sp = sprite(nome, altura, pose, espelhar)
    img.paste(sp, (int(cx - sp.width / 2),
                   int(base_y - altura)), sp)


def painel(d, r, destaque=False):
    d.rounded_rectangle(r, radius=12, fill=PAINEL,
                        outline=AMARELO if destaque else ROXO,
                        width=3 if destaque else 2)


def barra_replay(d, frac=0.62, rotulo='DARKNESS × ALEX · ARCADE 1 VS 1',
                 tempo='0:37 / 1:00', pausa='❚❚ PAUSA'):
    # geometria real: caixa 110,448-850,534 (deslocada p/ render)
    painel(d, [110, 448, 850, 534], destaque=True)
    d.text((132, 466), '● REPLAY', font=fonte(17),
           fill=VERMELHO, anchor='lm')
    d.text((238, 466), rotulo, font=fonte(15, False),
           fill=ROXO_CLARO, anchor='lm')
    d.text((828, 466), tempo, font=fonte(15, False),
           fill=BRANCO, anchor='rm')
    d.rounded_rectangle([132, 480, 828, 486], radius=3,
                        fill=(90, 80, 110))
    d.rounded_rectangle([132, 480, 132 + 696 * frac, 486],
                        radius=3, fill=AMARELO)
    rotulos = ['◀◀ 5s', pausa, '5s ▶▶', '1×', 'SAIR']
    for i, rot in enumerate(rotulos):
        x0 = 132 + i * 141
        painel(d, [x0, 492, x0 + 132, 528], destaque=(i == 1))
        d.text((x0 + 66, 510), rot, font=fonte(19),
               fill=BRANCO, anchor='mm')


# ---------------- 293: reproducao na luta ----------------
img, d = base('REPLAY DA ÚLTIMA LUTA',
              'quadro gravado pelo snapshot do PvP · pausa, ±5s e velocidade')
# HUD simplificado (retrato A nao muda; aqui so as barras)
d.rounded_rectangle([40, 84, 400, 104], radius=6,
                    fill=(40, 20, 60), outline=ROXO, width=2)
d.rounded_rectangle([44, 88, 320, 100], radius=4, fill=VERDE)
d.rounded_rectangle([560, 84, 920, 104], radius=6,
                    fill=(40, 20, 60), outline=ROXO, width=2)
d.rounded_rectangle([700, 88, 916, 100], radius=4, fill=VERDE)
d.text((480, 94), '37', font=fonte(30), fill=AMARELO, anchor='mm')
d.text((40, 122), 'DARKNESS', font=fonte(16), fill=BRANCO, anchor='lm')
d.text((920, 122), 'ALEX', font=fonte(16), fill=BRANCO, anchor='rm')
d.rectangle([0, 448, W, 448], fill=ROXO)
d.line([(0, 448), (W, 448)], fill=ROXO, width=3)
colar(img, 'DARKNESS', 330, 448, 310, pose='especial')
colar(img, 'ALEX', 650, 448, 310, pose='hit', espelhar=True)
d.text((480, 200), 'CONTRA-ATAQUE!', font=fonte(30),
       fill=(248, 113, 113), anchor='mm', stroke_width=2,
       stroke_fill=(60, 0, 0))
barra_replay(d)
d.rectangle([760, 520, 960, 540], fill=(31, 17, 46))
d.text((948, 436), 'espelho · não é captura do aparelho',
       font=fonte(12, False), fill=(150, 140, 170), anchor='rm')
img.save(RAIZ / 'renders/293-replay-luta-barra.png')

# ---------------- 294: onde assiste ----------------
img, d = base('ONDE ASSISTE O REPLAY',
              'menu ganha REPLAY só se houver luta salva · fim de luta tem botão')
# menu esquerdo (7 itens, passo 45 a partir de 206, escala 0.72)
itens = ['ARCADE', 'VS', 'TREINO', 'PONTUAÇÕES', 'OPÇÕES',
         'CRÉDITOS', 'REPLAY']
d.text((250, 96), 'MENU', font=fonte(20), fill=AMARELO, anchor='mm')
for i, nome in enumerate(itens):
    y = 118 + i * 46
    painel(d, [60, y, 440, y + 40],
           destaque=(nome == 'REPLAY'))
    d.text((92, y + 20), nome, font=fonte(19), fill=BRANCO,
           anchor='lm')
    if nome == 'REPLAY':
        d.text((424, y + 20), 'última luta', font=fonte(13, False),
               fill=ROXO_CLARO, anchor='rm')
d.text((250, 452), 'sem replay salvo, menu igual a antes (6 itens)',
       font=fonte(13, False), fill=ROXO_CLARO, anchor='mm')
# fim de luta direito
d.text((720, 96), 'FIM DE LUTA (Arcade/VS)', font=fonte(20),
       fill=AMARELO, anchor='mm')
painel(d, [520, 118, 920, 430])
d.text((648, 196), 'SEU TIME\nVENCEU!', font=fonte(24),
       fill=AMARELO, anchor='mm')
colar(img, 'DARKNESS', 790, 400, 200, pose='vitoria')
# botao no canto superior direito, como no jogo (736,28-928,72)
d.rounded_rectangle([782, 118, 920, 162], radius=10,
                    fill=PAINEL, outline=AMARELO, width=3)
d.text((851, 140), '▶ REPLAY', font=fonte(19), fill=BRANCO,
       anchor='mm')
for x0, rot in [(520, 'TROCAR TIMES'), (660, 'PRÓXIMO TIME ▶'),
                (830, 'MENU')]:
    painel(d, [x0, 446, x0 + (130 if rot != 'PRÓXIMO TIME ▶'
                              else 160), 492],
           destaque=('PRÓXIMO' in rot))
    d.text((x0 + (65 if rot != 'PRÓXIMO TIME ▶' else 80), 469),
           rot, font=fonte(14), fill=BRANCO, anchor='mm')
d.text((590, 516), 'sair volta pra esta tela, sem perder nada',
       font=fonte(13, False), fill=ROXO_CLARO, anchor='mm')
img.save(RAIZ / 'renders/294-replay-menu-fim.png')

# ---------------- 295: fluxo e tetos ----------------
img, d = base('COMO GRAVA SEM PESAR',
              'snapshot do PvP a 30 quadros/s · teto com decimação · arquivo validado')
etapas = [
    ('1 · LUTANDO', 'Arcade/VS/PvP gravam\n30 quadros/s\n(treino/attract fora)', 'DARKNESS', 'soco'),
    ('2 · FECHOU', 'fase 3 promove:\nsalva gzip atômico\nem 2º plano', 'BATUTA', 'vitoria'),
    ('3 · REVER', 'pausa · ±5s · 0,5×/1×/2×\nprogresso e tempos\nSAIR restaura o estado', 'ALEX', 'idle'),
]
for i, (titulo, texto, quem, pose) in enumerate(etapas):
    x0 = 40 + i * 310
    painel(d, [x0, 110, x0 + 280, 400], destaque=(i == 2))
    d.text((x0 + 140, 140), titulo, font=fonte(21),
           fill=AMARELO, anchor='mm')
    colar(img, quem, x0 + 140, 300, 130, pose=pose,
          espelhar=(i == 2))
    for j, linha in enumerate(texto.split('\n')):
        d.text((x0 + 140, 322 + j * 24), linha,
               font=fonte(15, False), fill=BRANCO, anchor='mm')
    if i < 2:
        d.text((x0 + 295, 255), '▶', font=fonte(30),
               fill=AMARELO, anchor='mm')
linhas = [
    'teto 6000 quadros: luta longa decima (metade dos quadros, intervalo dobra) sem cortar o fim',
    'arquivo validado quadro a quadro ao carregar · corrompido não toca · OPÇÕES > Gravar replay desliga',
    'partículas são locais e não gravam (igual à visão do convidado PvP) · frame data/dano intactos',
]
for j, linha in enumerate(linhas):
    d.text((480, 438 + j * 30), linha, font=fonte(15, False),
           fill=ROXO_CLARO, anchor='mm')
img.save(RAIZ / 'renders/295-replay-fluxo-tetos.png')
print('renders 293-295 ok')
