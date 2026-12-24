#!/usr/bin/env python3
"""Renders-espelho 296-298 da animacao 0.60.0 (transicoes).

Desenhados a partir dos clips REAIS do MainActivity.kt e dos
sprites aprovados, simulando o blend entre estados (pose
anterior atras apagando, alpha max 0,28), o SNAP do impacto
e o squash de virada. ESPELHO: nao e captura do aparelho.
"""
import math, pathlib, re
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
SPR = RAIZ / 'app/src/main/assets/sprites'
CEN = RAIZ / 'app/src/main/assets/cenarios/bar.png'
FATOR = {'andar': .99, 'soco': .92, 'chute': .96, 'especial': .97,
         'taunt': .98, 'agachar': .72, 'pular': .82, 'hit': .94,
         'correr': .94, 'bloquear': .97, 'cair': .34,
         'levantar': .64, 'andar2': .99, 'andar3': .99,
         'correr2': .94, 'correr3': .94, 'pular2': .82,
         'soco2': .92, 'chute2': .96, 'especial2': .97,
         'hit2': .94, 'bloquear2': .97, 'agachar2': .80,
         'cair2': .55, 'taunt2': .98}
FONTE = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONTE2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247)
BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21)
VERDE = (74, 222, 128)
VERMELHO = (248, 113, 113)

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
                    'escY': campo('escY', 1.0),
                    'hit': 'hit = HIT_' in corpo})
    return out

def sprite(pers, pose, altura):
    im = Image.open(SPR / pers / 'skin1' / f'{pose}.png')
    im = im.convert('RGBA')
    h = int(altura * FATOR.get(pose, 1.0))
    w = max(1, int(h * im.width / im.height))
    return im.resize((w, h), Image.NEAREST)

def cola(base, pers, pose, cx, chao, altura, alfa=1.0,
         espelhar=False, dx=0.0, dy=0.0, esc_x=1.0):
    im = sprite(pers, pose, altura)
    if esc_x != 1.0:
        im = im.resize((max(1, int(im.width * esc_x)), im.height),
                       Image.NEAREST)
    if espelhar:
        im = ImageOps.mirror(im)
    if alfa < 1.0:
        a = im.getchannel('A').point(lambda v: int(v * alfa))
        im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2 + dx),
                              int(chao - im.height + dy)))

def fundo(w, h):
    cen = Image.open(CEN).convert('RGBA').resize((w, h))
    veu = Image.new('RGBA', (w, h), (10, 6, 24, 120))
    cen.alpha_composite(veu)
    return cen

def texto(d, x, y, s, tam=22, cor=BRANCO, fonte=FONTE, centro=False):
    f = ImageFont.truetype(fonte, tam)
    if centro:
        x -= d.textlength(s, font=f) / 2
    d.text((x + 2, y + 2), s, font=f, fill=(0, 0, 0, 200))
    d.text((x, y), s, font=f, fill=cor)

def cabecalho(d, titulo, sub, w):
    texto(d, w / 2, 18, titulo, 34, BRANCO, centro=True)
    texto(d, w / 2, 60, sub, 19, (216, 180, 254), FONTE2,
          centro=True)
    rot = 'ESPELHO — não é captura'
    f = ImageFont.truetype(FONTE2, 15)
    d.text((w - 16 - d.textlength(rot, font=f), 14), rot,
           font=f, fill=AMARELO)

# ---------- 296: tiras dos clips novos ----------
def render296():
    W, H = 1600, 900
    im = fundo(W, H)
    d = ImageDraw.Draw(im)
    cabecalho(d, 'ANIMAÇÃO QUADRO A QUADRO 0.60.0 — 155 SUBQUADROS',
              'mesmas 30 poses aprovadas, ticks por fase iguais '
              '(frame data intacto)', W)
    # soco/garra 12
    qs = quadros('CLIP_SOCO')
    texto(d, 40, 108, 'GARRA DO DARKNESS — 12 quadros '
          '(4 preparação + 4 ativos + 4 recuperação)', 24, ROXO)
    chao = 470
    for i, q in enumerate(qs):
        cx = 95 + i * 128
        cor = VERMELHO if q['hit'] else (
            AMARELO if i < 4 else VERDE)
        d.rounded_rectangle([cx - 60, 150, cx + 60, chao + 8],
                            10, outline=cor, width=3)
        cola(im, 'guigo', q['pose'], cx, chao, 300,
             dx=q['dx'] * 1.2, dy=q['dy'] * 1.2)
        texto(d, cx, chao + 16, f"{i} · {q['ticks']}t", 17,
              cor, centro=True)
    texto(d, 95 + 3 * 128, 118, '', 17)
    texto(d, 95 + 3.5 * 128, chao + 44,
          'SNAP ↑ alpha zero', 18, AMARELO, centro=True)
    texto(d, 95 + 5.5 * 128, chao + 44, 'hitbox só aqui',
          18, VERMELHO, centro=True)
    # levantar 10
    qs = quadros('CLIP_LEVANTAR')
    texto(d, 40, 560, 'LEVANTAR — 10 quadros do chão até a guarda',
          24, ROXO)
    chao = 850
    for i, q in enumerate(qs):
        cx = 105 + i * 152
        d.rounded_rectangle([cx - 70, 600, cx + 70, chao + 8],
                            10, outline=(120, 90, 180), width=2)
        cola(im, 'guigo', q['pose'], cx, chao, 240,
             dx=q['dx'], dy=q['dy'])
        texto(d, cx, chao + 16, f"{i} · {q['ticks']}t", 16,
              BRANCO, centro=True)
    im.convert('RGB').save(
        RAIZ / 'renders/296-animacao-155-subquadros.png')

# ---------- 297: transicoes entre estados ----------
def painel_transicao(im, d, x0, y0, titulo, pers, pose_ant,
                     pose_atual, dx_ant=0.0, espelhar=False):
    texto(d, x0 + 180, y0, titulo, 20, ROXO, centro=True)
    chao = y0 + 330
    for k, prog in enumerate((0.0, 0.5, 1.0)):
        cx = x0 + 62 + k * 118
        d.rounded_rectangle([cx - 62, y0 + 34, cx + 62, chao + 6],
                            10, outline=(120, 90, 180), width=2)
        alfa = 0.28 * (1 - prog) ** 2
        if alfa > 0.01:
            cola(im, pers, pose_ant, cx, chao, 285, alfa=alfa,
                 espelhar=espelhar, dx=dx_ant)
        cola(im, pers, pose_atual, cx, chao, 285,
             espelhar=espelhar)
        rot = ('troca', 'meio do blend', 'assentado')[k]
        texto(d, cx, chao + 14, rot, 15, BRANCO, FONTE2,
              centro=True)

def render297():
    W, H = 1600, 950
    im = fundo(W, H)
    d = ImageDraw.Draw(im)
    cabecalho(d, 'TRANSIÇÃO ENTRE ESTADOS — SEM TELEPORTE',
              'pose anterior sai atrás apagando (alpha máx. 0,28) '
              '· rosto atual opaco na frente', W)
    painel_transicao(im, d, 30, 110, 'LEVANTAR → GUARDA',
                     'guigo', 'levantar', 'idle2')
    painel_transicao(im, d, 420, 110, 'POUSO (pulo → agachar)',
                     'mushi', 'pular', 'agachar')
    painel_transicao(im, d, 820, 110, 'HIT → GUARDA',
                     'alex', 'hit', 'idle2', dx_ant=-8)
    painel_transicao(im, d, 1180, 110, 'DASH (guarda → correr)',
                     'piu', 'idle', 'correr')
    painel_transicao(im, d, 30, 540, 'BLOQUEIO → GUARDA',
                     'rodolpho', 'bloquear', 'idle2', dx_ant=-6)
    painel_transicao(im, d, 420, 540, 'AGACHAR → EM PÉ',
                     'nuscas', 'agachar', 'idle')
    painel_transicao(im, d, 820, 540, 'TAUNT → GUARDA',
                     'piu', 'taunt', 'idle2')
    # snap do impacto: sem blend
    texto(d, 1180 + 180, 540, 'IMPACTO = SNAP (sem blend)', 21,
          VERMELHO, centro=True)
    chao = 540 + 330
    cx = 1180 + 180
    d.rounded_rectangle([cx - 90, 574, cx + 90, chao + 6], 10,
                        outline=VERMELHO, width=3)
    cola(im, 'alex', 'hit2', cx, chao, 285, espelhar=True)
    texto(d, cx, chao + 14, 'apanhar/cair entram seco, '
          'igual KOF', 15, BRANCO, FONTE2, centro=True)
    im.convert('RGB').save(
        RAIZ / 'renders/297-transicoes-entre-estados.png')

# ---------- 298: luta + virada ----------
def render298():
    W, H = 1600, 950
    im = fundo(W, H)
    d = ImageDraw.Draw(im)
    cabecalho(d, 'GARRA ATIVA + VIRADA COM SQUASH',
              'smear mais leve no membro, sem cobrir o rosto do '
              'defensor · virar no chão em 0,09s', W)
    chao = 560
    # smear leve atras da garra (cunha translucida)
    smear = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(smear)
    for dy in (-26, 0, 26):
        ds.line([(640, 292 + dy), (880, 300 + dy)],
                fill=(168, 85, 247, 95), width=7)
    im.alpha_composite(smear)
    cola(im, 'alex', 'bloquear', 1010, chao, 348, espelhar=True)
    cola(im, 'guigo', 'soco', 520, chao, 348, dx=16)
    texto(d, 520, chao + 18, 'DARKNESS — garra ativa (hitbox)',
          20, ROXO, centro=True)
    texto(d, 1010, chao + 18, 'ALEX — guarda, rosto limpo',
          20, BRANCO, centro=True)
    # virada: 5 quadros de squash
    texto(d, 40, 640, 'VIRAR NO CHÃO NEUTRO — squash curto '
          '(no ar/atacando continua snap)', 24, ROXO)
    chao2 = 920
    for k in range(5):
        prog = k / 4
        esc = 1 - 0.14 * math.sin(prog * math.pi)
        cx = 220 + k * 290
        d.rounded_rectangle([cx - 110, 690, cx + 110, chao2 + 6],
                            10, outline=(120, 90, 180), width=2)
        cola(im, 'guigo', 'idle2', cx, chao2, 220,
             espelhar=(k >= 3), esc_x=esc)
        texto(d, cx, chao2 + 14, f'{esc:.2f}×', 16, BRANCO,
              centro=True)
    im.convert('RGB').save(
        RAIZ / 'renders/298-garra-virada-squash.png')

if __name__ == '__main__':
    render296(); render297(); render298()
    print('renders 296-298 gerados')
