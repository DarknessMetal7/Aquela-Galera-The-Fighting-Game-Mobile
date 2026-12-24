#!/usr/bin/env python3
"""Renders-espelho 273-275 do PvP robusto 0.53.0 (Mobile).

Espelha em Python as telas do MainActivity.kt (960x540):
273 luta PvP com overlay AGUARDANDO O AMIGO (silencio >1,2s,
    host pausa a simulacao), 274 selecao PvP aguardando,
275 painel do protocolo robusto (fila/heartbeat/watchdog/
    validacao). Sprites/cenario reais do jogo.
ESPELHO: nao e captura do aparelho.
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
SAIDA = RAIZ / 'renders'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (139, 92, 246); OURO = (250, 204, 21)
LILAS = (216, 180, 254); VERM = (248, 113, 113)
VERDE = (74, 222, 128); AZUL = (125, 211, 252)


def fonte(t, bold=True):
    return ImageFont.truetype(FB if bold else FR, t)


def texto(d, s, x, y, t, cor, bold=True, ancora='ma'):
    d.text((x + 2, y + 2), s, font=fonte(t, bold), fill=(0, 0, 0),
           anchor=ancora)
    d.text((x, y), s, font=fonte(t, bold), fill=cor, anchor=ancora)


def painel(d, x0, y0, x1, y1, destaque=False, corte=16):
    pts = [(x0 + corte, y0), (x1, y0), (x1 - corte, y1), (x0, y1)]
    d.polygon(pts, fill=(24, 12, 44, 235))
    d.line(pts + [pts[0]], fill=OURO if destaque else ROXO, width=3)


def sprite(img, quem, pose, cx, base, altura, flip=False):
    im = Image.open(SPR / quem / 'skin1' / f'{pose}.png').convert('RGBA')
    larg = int(altura * im.width / im.height)
    im = im.resize((larg, altura), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(im, (int(cx - larg / 2), int(base - altura)))


def rotulo(d, s):
    d.rectangle([0, 514, 960, 540], fill=(0, 0, 0, 205))
    texto(d, s, 480, 519, 15, OURO)


def aguardando(img):
    """Mesmo overlay do desenharAguardandoAmigo (coords do jogo)."""
    veu = Image.new('RGBA', (960, 540), (0, 0, 0, 150))
    img.alpha_composite(veu)
    d = ImageDraw.Draw(img, 'RGBA')
    painel(d, 190, 168, 770, 386, True, 22)
    texto(d, 'AGUARDANDO O AMIGO...', 480, 196, 36, OURO)
    texto(d, 'a conexão travou um pouco — tudo pausado',
          480, 248, 21, (255, 255, 255), bold=False)
    texto(d, 'pros dois até ele voltar',
          480, 276, 21, (255, 255, 255), bold=False)
    painel(d, 330, 316, 630, 368, True, 16)
    texto(d, 'SAIR PRO MENU', 480, 328, 25, (255, 255, 255))
    return d


def hud(d, nome1, nome2, vida1, vida2):
    for x0, nome, vida, cor, dir_ in (
            (36, nome1, vida1, OURO, 1), (924, nome2, vida2, VERM, -1)):
        larg = 360
        x1 = x0 + larg * dir_
        d.rectangle([min(x0, x1), 30, max(x0, x1), 52],
                    fill=(30, 16, 52, 230), outline=ROXO, width=2)
        cheio = int(larg * vida)
        fx1 = x0 + cheio * dir_
        d.rectangle([min(x0, fx1), 33, max(x0, fx1), 49], fill=cor)
        texto(d, nome, x0 + 4 * dir_, 56, 19, (255, 255, 255),
              ancora='la' if dir_ > 0 else 'ra')
    texto(d, '47', 480, 24, 34, (255, 255, 255))


def achatar(img):
    fundo = Image.new('RGBA', img.size, (8, 5, 20, 255))
    fundo.alpha_composite(img)
    return fundo.convert('RGB')


def luta_aguardando():
    img = Image.open(RAIZ / 'app/src/main/assets/cenarios/bar.png') \
        .convert('RGBA').resize((960, 540), Image.LANCZOS)
    sprite(img, 'guigo', 'idle', 205, 486, 330)
    sprite(img, 'alex', 'idle', 755, 486, 330, flip=True)
    d = ImageDraw.Draw(img, 'RGBA')
    hud(d, 'DARKNESS (VOCÊ)', 'ALEX (AMIGO)', 0.78, 0.62)
    d = aguardando(img)
    rotulo(d, 'ESPELHO 0.53.0 · PvP: silêncio >1,2s pausa a luta '
              'pros dois · não é captura')
    img = achatar(img)
    img.save(SAIDA / '273-pvp-aguardando-luta.png')


def selecao_aguardando():
    img = Image.new('RGBA', (960, 540), (8, 5, 20, 255))
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(27):
        f = i / 27
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(10 + 16 * f), int(6 + 8 * f),
                          int(34 - 14 * f)))
    for i in range(90):
        sx, sy = (i * 173.3) % 960, (i * 97.7) % 300
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(220, 228, 255, 180))
    texto(d, 'ESCOLHA SEU LUTADOR', 480, 30, 34, (255, 255, 255))
    texto(d, 'VS JOGADOR · 1 contra 1', 480, 74, 19, LILAS)
    sprite(img, 'guigo', 'idle', 185, 500, 360)
    sprite(img, 'mushi', 'idle', 775, 500, 360, flip=True)
    d = ImageDraw.Draw(img, 'RGBA')
    painel(d, 70, 452, 430, 500, True, 14)
    texto(d, 'DARKNESS · VOCÊ ✓', 250, 464, 22, OURO)
    painel(d, 530, 452, 890, 500, False, 14)
    texto(d, 'MUSHI · AMIGO', 710, 464, 22, VERM)
    d = aguardando(img)
    rotulo(d, 'ESPELHO 0.53.0 · PvP: aguardando também na seleção '
              '· não é captura')
    img = achatar(img)
    img.save(SAIDA / '274-pvp-aguardando-selecao.png')


def painel_protocolo():
    img = Image.new('RGBA', (960, 540), (8, 5, 20, 255))
    d = ImageDraw.Draw(img, 'RGBA')
    for i in range(27):
        f = i / 27
        d.rectangle([0, i * 20, 960, i * 20 + 21],
                    fill=(int(10 + 16 * f), int(6 + 8 * f),
                          int(34 - 14 * f)))
    texto(d, 'PvP ROBUSTO 0.53.0', 480, 26, 36, (255, 255, 255))
    texto(d, 'dois aparelhos · mesmo protocolo, sem travar',
          480, 70, 19, LILAS, bold=False)
    caixas = [
        (36, 118, 452, 252, 'ENVIO SEM TRAVAR', AZUL,
         ['fila + thread escritora separada',
          'SNAP/SEL: só o mais novo importa',
          'START/PAUSA/SAIR nunca caem']),
        (508, 118, 924, 252, 'HEARTBEAT + WATCHDOG', OURO,
         ['PING 1x/s (par antigo ignora)',
          'silêncio >1,2s: pausa pros dois',
          'silêncio >10s: aviso e fecha']),
        (36, 282, 452, 416, 'SNAPSHOT VALIDADO', VERDE,
         ['valida inteiro antes de aplicar',
          'NaN/corrompido não entra nem metade',
          'sequência: velho não volta a luta']),
        (508, 282, 924, 416, 'ANTI-FLOOD E GUARDAS', VERM,
         ['linha/filas com teto, ACT 1..10',
          'START duplicado ignorado',
          'versão diferente: aviso claro']),
    ]
    for x0, y0, x1, y1, titulo, cor, linhas in caixas:
        painel(d, x0, y0, x1, y1, False, 16)
        texto(d, titulo, (x0 + x1) // 2, y0 + 16, 23, cor)
        for i, linha in enumerate(linhas):
            texto(d, linha, (x0 + x1) // 2, y0 + 56 + i * 28,
                  18, (255, 255, 255), bold=False)
    texto(d, 'host simula · convidado manda comandos · '
             'frame data intacto', 480, 448, 19, LILAS)
    rotulo(d, 'ESPELHO 0.53.0 · painel do protocolo PvP · '
              'não é captura')
    img = achatar(img)
    img.save(SAIDA / '275-pvp-protocolo-robusto.png')


if __name__ == '__main__':
    SAIDA.mkdir(exist_ok=True)
    luta_aguardando()
    selecao_aguardando()
    painel_protocolo()
    print('renders 273-275 gerados')
