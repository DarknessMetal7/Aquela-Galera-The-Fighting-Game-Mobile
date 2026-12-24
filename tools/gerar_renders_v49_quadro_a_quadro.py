#!/usr/bin/env python3
"""Renders-espelho 261-263 da animacao quadro a quadro 0.49.0.

Tiras de subquadros (idle 10, andar 12, soco 9) desenhadas a
partir dos clips REAIS do MainActivity.kt e dos sprites
aprovados do Darkness, simulando o inbetween de pose em
frac=0,85 (proxima pose atras com alpha baixo; no soco, o
quadro 2 mostra o SNAP com alpha zero antes do ativo).
ESPELHO: nao e captura do aparelho.
"""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
SPRITES = RAIZ / 'app/src/main/assets/sprites/guigo/skin1'
FATOR_POSE = {'andar': .99, 'soco': .92, 'chute': .96,
              'especial': .97, 'taunt': .98, 'agachar': .72,
              'pular': .82, 'hit': .94, 'correr': .94,
              'bloquear': .97, 'cair': .34, 'levantar': .64,
              'andar2': .99, 'andar3': .99, 'correr2': .94,
              'correr3': .94, 'pular2': .82, 'soco2': .92,
              'chute2': .96, 'especial2': .97, 'hit2': .94,
              'bloquear2': .97, 'agachar2': .80, 'cair2': .55,
              'taunt2': .98}
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

def quadros(nome_var):
    ini = KT.index(f'val {nome_var} = ClipAnim')
    fim = KT.find('\nval CLIP_', ini + 10)
    if fim < 0:
        fim = KT.index('/** Todos os clips', ini)
    trecho = KT[ini:fim]
    out = []
    for m in re.finditer(r'QuadroAnim\("(\w+)",\s*(\d+)', trecho):
        i = trecho.index('(', m.start())
        prof, j = 0, i
        while True:
            if trecho[j] == '(':
                prof += 1
            elif trecho[j] == ')':
                prof -= 1
                if prof == 0:
                    break
            j += 1
        corpo = trecho[i:j + 1]
        def campo(nome, padrao):
            mm = re.search(rf'\b{nome} = (-?[\d.]+)f', corpo)
            return float(mm.group(1)) if mm else padrao
        out.append({'pose': m.group(1), 'ticks': int(m.group(2)),
                    'dx': campo('dx', 0.0), 'dy': campo('dy', 0.0),
                    'escX': campo('escX', 1.0),
                    'escY': campo('escY', 1.0),
                    'hit': 'hit = HIT_' in corpo})
    return out

def ease(nome, frac):
    hold = {'idle': 0.0, 'andar': 0.30, 'soco': 0.18}[nome]
    u = min(1.0, max(0.0, (frac - hold) / (1 - hold)))
    return u * u * (3 - 2 * u)

def desenhar_pose(img, pose, cx, base, altura_ref, escx, escy,
                  dx, dy, alfa=1.0):
    bmp = Image.open(SPRITES / f'{pose}.png').convert('RGBA')
    altura = int(altura_ref * FATOR_POSE.get(pose, 1.0) * escy)
    largura = max(1, int(altura * bmp.width / bmp.height * escx))
    bmp = bmp.resize((largura, altura), Image.NEAREST)
    if alfa < 1.0:
        a = bmp.getchannel('A').point(lambda v: int(v * alfa))
        bmp.putalpha(a)
    img.alpha_composite(bmp, (int(cx - largura / 2 + dx),
                              int(base - altura + dy)))

def tira(numero, arquivo, var, nome, titulo, subtitulo,
         fases=None):
    qs = quadros(var)
    n = len(qs)
    W, H = 1600, 660
    img = Image.new('RGBA', (W, H), (16, 10, 26, 255))
    d = ImageDraw.Draw(img)
    d.text((28, 22), titulo, font=ImageFont.truetype(FONTE, 34),
           fill=(240, 230, 255))
    d.text((28, 66), subtitulo,
           font=ImageFont.truetype(FONTE2, 21),
           fill=(190, 170, 220))
    margem, topo, base = 24, 150, 540
    cel = (W - 2 * margem) / n
    alfa_max = {'soco': 0.30, 'andar': 0.22}.get(nome, 0.35)
    altura_ref = {'idle': 330, 'andar': 300,
                  'soco': 265}[nome]
    for i, q in enumerate(qs):
        x0 = margem + i * cel
        cx = x0 + cel / 2
        d.rectangle([x0 + 3, topo, x0 + cel - 3, base + 58],
                    outline=(90, 60, 140), width=2)
        if fases:
            cor, rotulo = fases(i)
            d.rectangle([x0 + 3, topo, x0 + cel - 3, topo + 30],
                        fill=cor)
            d.text((cx, topo + 15), rotulo, anchor='mm',
                   font=ImageFont.truetype(FONTE, 17),
                   fill=(255, 255, 255))
        d.line([x0 + 6, base, x0 + cel - 6, base],
               fill=(150, 120, 200), width=3)
        # inbetween de pose em frac=0,85: proxima pose atras
        prox = qs[(i + 1) % n] if nome != 'soco' else (
            qs[i + 1] if i + 1 < n else None)
        snap = nome == 'soco' and i == 2
        if prox and prox['pose'] != q['pose'] and not snap:
            alfa = alfa_max * ease(nome, 0.85) ** 2
            desenhar_pose(img, prox['pose'], cx, base, altura_ref,
                          prox['escX'], prox['escY'],
                          prox['dx'] * 1.1, prox['dy'] * 1.1, alfa)
        desenhar_pose(img, q['pose'], cx, base, altura_ref,
                      q['escX'], q['escY'], q['dx'] * 1.1,
                      q['dy'] * 1.1)
        d.text((cx, base + 18), f'{i} · {q["pose"]}',
               anchor='mm', font=ImageFont.truetype(FONTE, 19),
               fill=(240, 230, 255))
        d.text((cx, base + 42), f'{q["ticks"]}t' +
               (' · HITBOX' if q['hit'] else ''),
               anchor='mm', font=ImageFont.truetype(FONTE2, 18),
               fill=(255, 120, 120) if q['hit']
               else (190, 170, 220))
        if snap:
            d.text((x0 + cel, topo - 16), 'SNAP alpha 0',
                   anchor='mm', font=ImageFont.truetype(FONTE, 18),
                   fill=(255, 210, 90))
    d.text((28, H - 38),
           'ESPELHO 0.49.0 — desenho a partir dos clips e '
           'sprites reais; NÃO é captura do aparelho.',
           font=ImageFont.truetype(FONTE2, 20),
           fill=(255, 210, 90))
    destino = RAIZ / 'renders' / arquivo
    img.convert('RGB').save(destino)
    print(destino.name, img.size, f'{n} quadros')

tira(261, '261-quadro-a-quadro-idle-10.png', 'CLIP_IDLE', 'idle',
     'IDLE — 10 subquadros (antes 6), 40 ticks iguais',
     'Respiração em degraus pequenos; a próxima pose entra '
     'atrás com alpha baixo (frac 0,85), rosto opaco na frente.')
tira(262, '262-quadro-a-quadro-andar-12.png', 'CLIP_ANDAR',
     'andar',
     'ANDAR — 12 subquadros (antes 8), 30 ticks iguais',
     'Dois passos x 6 subquadros, dx=0 em todos: o pé de apoio '
     'não desliza; contato e passagem segurados (ticks KOF).')
tira(263, '263-quadro-a-quadro-soco-9.png', 'CLIP_SOCO', 'soco',
     'SOCO/GARRA — 9 subquadros (antes 6), fases 6/5/5 ticks',
     '3 startup + 3 ativo (hitbox só neles) + 3 recuperação; '
     'startup→ativo é SNAP com alpha zero, sem vazar o golpe.',
     fases=lambda i: ((60, 90, 180), 'STARTUP') if i < 3 else
     ((190, 40, 50), 'ATIVO') if i < 6 else
     ((40, 140, 80), 'RECUPERAÇÃO'))
