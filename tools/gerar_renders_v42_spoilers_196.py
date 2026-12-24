#!/usr/bin/env python3
"""Renders-espelho 196-200 (0.30.8), spoilers nunca mostrados:
opcoes salvas com boneco do treino, treino boneco Defende/CPU,
pausa pelo botao voltar e botao GARRA (Darkness e Assombrado
copiando ele). Sprites reais dos assets, geometria 960x540
espelhada do jogo (HUD retrato Opcao A, proporcao Darkness).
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
ROSTO = {'guigo': (0.32, 0.76), 'rodolpho': (0.50, 0.88),
         'nuscas': (0.42, 0.82), 'piu': (0.42, 0.90),
         'mushi': (0.44, 0.86), 'alex': (0.54, 0.96)}


def sprite(nome, pose='idle'):
    return Image.open(os.path.join(
        SPR, nome, f'skin1/{pose}.png')).convert('RGBA')


def fundo(escuro=0.68):
    bg = Image.open(CEN).convert('RGBA').resize((W, H), Image.LANCZOS)
    bg = ImageEnhance.Brightness(bg).enhance(escuro)
    bg.alpha_composite(Image.new('RGBA', (W, H), (8, 4, 18, 80)))
    return bg


def lutador(bg, nome, pose, cx, chao, altura=355, espelhar=False,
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
    d = ImageDraw.Draw(bg, 'RGBA')
    d.ellipse([cx - w * 0.34, chao - 9, cx + w * 0.34, chao + 7],
              fill=(0, 0, 0, 150))
    bg.alpha_composite(im, (cx - w // 2, chao - altura))


def retrato(nome, espelhar=False, sombra=False):
    im = sprite(nome)
    x0, x1 = ROSTO[nome]
    cx0 = int(im.width * x0)
    lado = min(int(im.width * x1) - cx0, im.height)
    corte = im.crop((cx0, 0, cx0 + lado, lado))
    if espelhar:
        corte = corte.transpose(Image.FLIP_LEFT_RIGHT)
    corte = corte.resize((74, 74), Image.LANCZOS)
    caixa = Image.new('RGBA', (80, 80), (26, 12, 48, 255))
    if sombra:
        sil = Image.new('RGBA', corte.size, (5, 3, 14, 255))
        sil.putalpha(corte.getchannel('A'))
        caixa.alpha_composite(sil, (3, 3))
        ImageDraw.Draw(caixa).ellipse([44, 24, 54, 30],
                                      fill=(255, 60, 60, 255))
    else:
        caixa.alpha_composite(corte, (3, 3))
    return caixa


def hud(bg, esq, dir_, nome_esq, nome_dir, sombra_dir=False,
        sombra_esq=False,
        rotulo=''):
    d = ImageDraw.Draw(bg, 'RGBA')
    for esquerda, frac in [(True, 0.92), (False, 0.78)]:
        x0 = 28 if esquerda else 532
        pts = [(x0, 16), (x0 + 400, 16), (x0 + 376, 56), (x0, 56)] \
            if esquerda else \
            [(x0 + 24, 16), (x0 + 400, 16), (x0 + 400, 56), (x0, 56)]
        d.polygon(pts, fill=(74, 12, 18, 255),
                  outline=(210, 216, 232), width=3)
        vw = int(400 * frac)
        vida = [(x0, 16), (x0 + vw, 16), (x0 + vw - 24, 56),
                (x0, 56)] if esquerda else \
            [(x0 + 400 - vw + 24, 16), (x0 + 400, 16),
             (x0 + 400, 56), (x0 + 400 - vw, 56)]
        d.polygon(vida, fill=(52, 220, 110, 255))
    d.rounded_rectangle([436, 8, 524, 82], 10, fill=(8, 6, 20, 235),
                        outline=(250, 204, 21), width=3)
    d.text((480, 66), '∞', font=ImageFont.truetype(FB, 50),
           fill='white', anchor='ms')
    bg.alpha_composite(retrato(esq, sombra=sombra_esq), (24, 62))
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
    if rotulo:
        d.text((480, 96), rotulo, font=ImageFont.truetype(FB, 17),
               fill=(250, 204, 21), anchor='mm', stroke_width=2,
               stroke_fill='black')
    for esquerda in (True, False):
        x0 = 28 if esquerda else 692
        d.polygon([(x0, 500), (x0 + 240, 500), (x0 + 226, 528),
                   (x0, 528)], fill=(8, 18, 34, 255),
                  outline=(190, 220, 245), width=3)
        d.text((x0 + 12 if esquerda else x0 + 228, 520),
               'ENERGIA  x2', font=ImageFont.truetype(FB, 15),
               fill=(210, 240, 255),
               anchor='lm' if esquerda else 'rm')


def controles(bg, rotulo_soco, rotulo_especial):
    d = ImageDraw.Draw(bg, 'RGBA')
    cruz = [(91, 319), (149, 319), (149, 375), (205, 375),
            (205, 433), (149, 433), (149, 489), (91, 489),
            (91, 433), (35, 433), (35, 375), (91, 375)]
    d.polygon(cruz, fill=(20, 10, 38, 88),
              outline=(168, 85, 247, 210), width=3)
    for txt, x, y in [('▲', 120, 356), ('▼', 120, 472),
                      ('◀', 63, 416), ('▶', 177, 416)]:
        d.text((x, y), txt, font=ImageFont.truetype(FB, 24),
               fill='white', anchor='mm')
    botoes = [(690, rotulo_soco, (239, 68, 68)),
              (795, 'CHUTE', (56, 189, 248)),
              (900, rotulo_especial, (168, 85, 247))]
    for cx, rotulo, cor in botoes:
        d.ellipse([cx - 40, 384, cx + 40, 464],
                  fill=(20, 10, 38, 88), outline=cor + (215,),
                  width=4)
        d.text((cx, 424), rotulo,
               font=ImageFont.truetype(FB, 14 if len(rotulo) > 5
                                       else 16),
               fill='white', anchor='mm')
    d.ellipse([446, 438, 514, 506], fill=(20, 10, 38, 88),
              outline=(250, 204, 21, 215), width=4)
    d.text((480, 472), 'TAUNT', font=ImageFont.truetype(FB, 13),
           fill='white', anchor='mm')


def rodape(bg, texto):
    d = ImageDraw.Draw(bg, 'RGBA')
    d.rectangle([0, H - 26, W, H], fill=(10, 5, 24, 255))
    d.text((W // 2, H - 13), texto, font=ImageFont.truetype(FB, 12),
           fill=(216, 180, 254), anchor='mm')


def salvar(bg, nome):
    os.makedirs(OUT, exist_ok=True)
    bg.convert('RGB').save(os.path.join(OUT, nome))
    print(nome)


# 196: Opcoes salvas, 7 linhas (geometria nova 0.30.8)
bg = fundo(0.42)
d = ImageDraw.Draw(bg, 'RGBA')
d.text((480, 52), 'OPÇÕES', font=ImageFont.truetype(FB, 40),
       fill='white', anchor='mm', stroke_width=2, stroke_fill='black')
d.text((480, 86), 'toque num valor pra trocar · fica salvo no aparelho',
       font=ImageFont.truetype(FN, 16), fill=(216, 180, 254),
       anchor='mm')
linhas = [('Tempo do round', 'Infinito'),
          ('Dificuldade da CPU', 'Normal'), ('Som', 'Ligado'),
          ('Música', 'Ligada'), ('Cenário', 'Usina do Metal'),
          ('Hitbox no treino', 'Ligada'),
          ('Boneco no treino', 'Defende')]
for i, (nome, valor) in enumerate(linhas):
    y = 118 + i * 48
    pts = [(170, y), (790, y), (774, y + 42), (186, y + 42)]
    d.polygon(pts, fill=(109, 40, 217, 220) if i == 6
              else (24, 14, 44, 210),
              outline=(250, 204, 21) if i == 6 else (109, 40, 217),
              width=2)
    d.text((214, y + 21), nome, font=ImageFont.truetype(FB, 23),
           fill='white', anchor='lm')
    d.text((690, y + 21), valor, font=ImageFont.truetype(FB, 23),
           fill=(250, 204, 21), anchor='rm')
    d.text((736, y + 21), '‹ ›', font=ImageFont.truetype(FB, 22),
           fill=(216, 180, 254), anchor='mm')
d.text((480, 468), 'hitbox e boneco valem no TREINO',
       font=ImageFont.truetype(FN, 15), fill=(200, 180, 230),
       anchor='mm')
rodape(bg, 'ESPELHO 0.30.8 · opções salvas no aparelho · boneco '
           'Parado/Defende/CPU · não é captura do aparelho')
salvar(bg, '196-opcoes-salvas-boneco-treino.png')

# 197: treino, boneco defendendo a garra do Darkness
bg = fundo()
lutador(bg, 'guigo', 'soco', 340, 474)
lutador(bg, 'rodolpho', 'bloquear', 640, 474, espelhar=True)
hud(bg, 'guigo', 'rodolpho', 'DARKNESS', 'BATUTA',
    rotulo='TREINO · BONECO DEFENDE')
controles(bg, 'GARRA', 'GARRAS')
rodape(bg, 'ESPELHO 0.30.8 · treino boneco Defende · botão GARRA, '
           'nunca SOCO · energia recarrega · não é captura')
salvar(bg, '197-treino-boneco-defende-garra.png')

# 198: treino, boneco CPU atacando (Mushi judô x Alex)
bg = fundo()
lutador(bg, 'alex', 'chute', 330, 474)
lutador(bg, 'mushi', 'soco', 650, 474, espelhar=True)
hud(bg, 'alex', 'mushi', 'ALEX', 'MUSHI',
    rotulo='TREINO · BONECO CPU')
controles(bg, 'SOCO', 'AVANÇO')
rodape(bg, 'ESPELHO 0.30.8 · treino boneco CPU lutando de volta · '
           'Alex bandana azul · Mushi camisa vermelha · não é captura')
salvar(bg, '198-treino-boneco-cpu-mushi-alex.png')

# 199: pausa pelo botao voltar (Piu x Nuscas congelados)
bg = fundo(0.55)
lutador(bg, 'piu', 'correr2', 300, 474)
lutador(bg, 'nuscas', 'idle', 680, 474, espelhar=True)
hud(bg, 'piu', 'nuscas', 'PIU', 'NUSCAS')
d = ImageDraw.Draw(bg, 'RGBA')
bg.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 150)))
d = ImageDraw.Draw(bg, 'RGBA')
d.text((480, 118), 'PAUSADO', font=ImageFont.truetype(FB, 54),
       fill='white', anchor='ms', stroke_width=2, stroke_fill='black')
itens = ['CONTINUAR', 'COMANDOS', 'REINICIAR LUTA', 'OPÇÕES',
         'SAIR PRO MENU']
for i, item in enumerate(itens):
    y = 140 + i * 62
    pts = [(320, y), (640, y), (624, y + 54), (336, y + 54)]
    d.polygon(pts, fill=(109, 40, 217, 225) if i == 0
              else (24, 14, 44, 220),
              outline=(250, 204, 21) if i == 0 else (109, 40, 217),
              width=2)
    d.text((480, y + 27), item, font=ImageFont.truetype(FB, 27),
           fill='white', anchor='mm')
rodape(bg, 'ESPELHO 0.30.8 · botão voltar do Android pausa na luta, '
           'não fecha o app · não é captura do aparelho')
salvar(bg, '199-pausa-botao-voltar-piu-nuscas.png')

# 200: Assombrado copiando Darkness, garra no Piu
bg = fundo()
lutador(bg, 'guigo', 'especial', 330, 474, sombra=True)
lutador(bg, 'piu', 'hit', 660, 474, espelhar=True)
hud(bg, 'guigo', 'piu', 'ASSOMBRADO', 'PIU', sombra_esq=True)
d = ImageDraw.Draw(bg, 'RGBA')
d.text((114, 124), 'estilo DARKNESS',
       font=ImageFont.truetype(FN, 16), fill=(216, 180, 254),
       anchor='lm')
controles(bg, 'GARRA', 'GARRAS')
rodape(bg, 'ESPELHO 0.30.8 · Assombrado copiando Darkness também '
           'luta de GARRA · sem bola roxa · não é captura')
salvar(bg, '200-assombrado-copia-garra-piu.png')
print('renders 196-200 prontos')
