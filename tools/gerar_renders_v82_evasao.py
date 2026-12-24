#!/usr/bin/env python3
"""Renders-espelho 362-364 (Mobile 0.82.0 esquiva).
Luta com sprites reais + paineis de regras/fluxo.
NAO sao capturas do aparelho. Guardados, nao mostrar
ainda (regra 3 imagens/3h)."""
import pathlib
from PIL import Image, ImageDraw

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OUT = RAIZ / 'renders'
SPR = RAIZ / 'app/src/main/assets/sprites'
VW, VH, CHAO = 960, 540, 468

fonte_v80 = (RAIZ / 'tools/gerar_renders_v80_praca.py') \
    .read_text().split('# 356 luta na praca')[0]
ns = {'__file__': str(RAIZ / 'tools/gerar_renders_v80_praca.py')}
exec(fonte_v80, ns)
praca, lutador, hud = ns['praca'], ns['lutador'], ns['hud']
texto, fonte = ns['texto'], ns['fonte']

AMARELO = (250, 204, 21)
ROXO = (216, 180, 254)
VERDE = (74, 222, 128)
AZUL = (125, 211, 252)
BRANCO = (255, 255, 255)


def painel(im, titulo):
    d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle([0, 0, VW, VH], fill=(5, 3, 14, 165))
    d.rounded_rectangle([60, 46, 900, 494], 18,
                        fill=(18, 14, 36, 240),
                        outline=AMARELO, width=3)
    texto(d, titulo, 480, 86, 30, AMARELO)
    return d


def linha(d, y, rotulo, valor, cor=VERDE):
    d.text((110, y), rotulo, font=fonte(21),
           fill=BRANCO, anchor='lm')
    d.text((850, y), valor, font=fonte(21),
           fill=cor, anchor='rm')


def rolando(im, quem, cx, angulo, alfa=255):
    """Sprite aprovado caido girado = clip do rolamento."""
    sp = Image.open(SPR / quem / 'skin1' / 'cair.png') \
        .convert('RGBA')
    sp = sp.resize((225, 225), Image.LANCZOS)
    sp = sp.rotate(angulo, resample=Image.BICUBIC,
                   expand=True)
    if alfa < 255:
        a = sp.split()[3].point(lambda v: v * alfa // 255)
        sp.putalpha(a)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 95, CHAO - 6, cx + 95, CHAO + 12],
              fill=(0, 0, 0, 140))
    im.paste(sp, (cx - sp.width // 2,
                  CHAO - sp.height + 26), sp)


# 362 luta: Darkness rola atravessando o soco do Alex
im = praca(dx=10)
lutador(im, 'alex', 'soco', 610, flip=True)
rolando(im, 'guigo', 405, -24, alfa=80)   # rastro
rolando(im, 'guigo', 505, -58)            # atravessando
hud(im, '▲ DARKNESS 86%', '■ ALEX 64%')
d = ImageDraw.Draw(im, 'RGBA')
texto(d, 'ESQUIVA!', 480, 150, 42, AZUL)
d.rounded_rectangle([150, 492, 810, 530], 10,
                    fill=(10, 6, 24, 220),
                    outline=AMARELO, width=2)
texto(d, 'ESPECIAL+TAUNT: rola atravessando o oponente',
      480, 511, 20, AMARELO)
im.save(OUT / '362-esquiva-atravessa-alex.png')

# 363 regras / frame data da esquiva
im = praca(dx=-12, t=2.8)
d = painel(im, 'ESQUIVA — ROLAMENTO EVASIVO (0.82.0)')
linha(d, 150, 'Comando', 'ESPECIAL+TAUNT (sem BAIXO/CIMA)')
linha(d, 196, 'Direção', 'frente (neutro) ou trás', AMARELO)
linha(d, 242, 'Duração / distância', '27 frames · ~261px')
linha(d, 288, 'Invulnerável', 'primeiros 19 frames', AZUL)
linha(d, 334, 'Fim do rolamento', '8 frames puníveis', AMARELO)
linha(d, 380, 'Custo / recarga', 'grátis · 0,35s depois')
texto(d, 'Atravessa corpo e projétil no meio — a parede segura',
      480, 452, 19, ROXO)
im.save(OUT / '363-esquiva-regras-frames.png')

# 364 CPU, PvP, boneco e o que nao muda
im = praca(dx=18, t=3.6)
d = painel(im, 'CPU, PVP E BONECO NA ESQUIVA')
linha(d, 150, 'CPU encurralada no canto',
      'rola pra frente (chance)')
linha(d, 196, 'CPU com projétil vindo',
      'pode rolar atravessando', AMARELO)
linha(d, 242, 'PvP (amigo no outro aparelho)',
      'ACT 12/13, host decide')
linha(d, 288, 'Amigo em versão antiga',
      'ignora, luta não quebra')
linha(d, 334, 'Boneco que grava/reproduz',
      'converte igual a você')
linha(d, 380, 'Blockstun / caído',
      'cancela defesa / rolamento', AMARELO)
texto(d, 'Frame data, dano e caixas dos golpes: intocados',
      480, 452, 19, ROXO)
im.save(OUT / '364-esquiva-cpu-pvp-boneco.png')
print('renders 362-364 gerados (espelho, nao captura)')
