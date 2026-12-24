#!/usr/bin/env python3
"""Renders-espelho 320-322 (Mobile 0.68.0).

GUARDADOS (Regra: 3 imagens oficiais a cada 3 horas --
quem decide mostrar e o agente principal). Espelho
desenhado dos sprites aprovados + poses/rotacoes
reais dos clips novos lidos do MainActivity.kt
(rolamento 24 subquadros/0,40s, recuperacao aerea
18/0,30s, ativacao do MAX 22/0,367s); nao e captura
do aparelho. Giro em torno do centro do corpo,
rosto limpo, sem arte nova.
"""
import pathlib, re
from PIL import Image, ImageDraw, ImageFont, ImageOps

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
REND = RAIZ / 'renders'
KT = (RAIZ / 'app/src/main/java/br/com/darknessmetal7/'
      'guigofighters/MainActivity.kt').read_text()
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F2 = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
ROXO = (168, 85, 247); BRANCO = (245, 240, 255)
AMARELO = (250, 204, 21); VERDE = (74, 222, 128)
FUNDO = (22, 16, 36, 255)
FATOR = {'cair': 0.34, 'cair2': 0.55, 'agachar2': 0.80,
         'levantar': 0.64, 'hit2': 0.94, 'pular': 0.82,
         'pular2': 0.82, 'taunt': 0.98, 'taunt2': 0.98,
         'idle2': 1.0}

def fonte(s, negrito=True):
    return ImageFont.truetype(F if negrito else F2, s)

def clip(nome, fim):
    ini = KT.index(f'val {nome} = ClipAnim')
    trecho = KT[ini:KT.index(fim, ini)]
    quadros = []
    for m in re.finditer(
            r'QuadroAnim\("(\w+)", 1([^)]*)\)', trecho):
        rot = re.search(r'rot = (-?[\d.]+)f', m.group(2))
        quadros.append((m.group(1),
                        float(rot.group(1)) if rot else 0.0))
    return quadros

ROL = clip('CLIP_ROLAMENTO', '// Recuperacao aerea (0.68.0)')
REC = clip('CLIP_REC_AEREA', '// Ativacao do MODO MAX (0.68.0)')
MAXC = clip('CLIP_MAX', '/** Todos os clips')
assert (len(ROL), len(REC), len(MAXC)) == (24, 18, 22)

def base(titulo, sub):
    im = Image.new('RGBA', (1280, 720), FUNDO)
    d = ImageDraw.Draw(im)
    for y in range(720):
        d.line([(0, y), (1280, y)],
               fill=(22 + y // 40, 16, 36 + y // 30, 255))
    d.text((40, 26), titulo, font=fonte(36), fill=BRANCO)
    d.text((40, 74), sub, font=fonte(21, False),
           fill=(200, 190, 230))
    d.text((40, 678), 'ESPELHO (não é captura do aparelho) · '
           'GUARDADO — não mostrar ainda', font=fonte(19),
           fill=AMARELO)
    return im, d

def chao(d, y=600):
    d.rectangle([0, y, 1280, 720], fill=(38, 30, 54, 255))
    d.line([(0, y), (1280, y)], fill=ROXO, width=3)

def sprite(pers, pose, altura_base, espelhar=False):
    im = Image.open(SPR / pers / 'skin1' /
                    f'{pose}.png').convert('RGBA')
    altura = max(8, int(altura_base * FATOR.get(pose, 1.0)))
    w = max(1, int(altura * im.width / im.height))
    im = im.resize((w, altura), Image.LANCZOS)
    if espelhar:
        im = ImageOps.mirror(im)
    return im

def por_girando(im, pers, pose, rot, cx, chao_y,
                altura_base=340):
    """Sprite girando em torno do centro (clip nasce
    pra tras: rot negativa = giro pra longe)."""
    sp = sprite(pers, pose, altura_base)
    centro_y = chao_y - sp.height / 2
    if rot:
        sp = sp.rotate(-rot, expand=True,
                       resample=Image.BICUBIC)
    im.alpha_composite(sp, (int(cx - sp.width / 2),
                            int(centro_y - sp.height / 2)))

def por(im, sp, cx, chao_y):
    im.alpha_composite(sp, (int(cx - sp.width / 2),
                            int(chao_y - sp.height)))

# 320: rolamento — sequencia da volta inteira
im, d = base('ROLAMENTO QUADRO A QUADRO — 0.68.0',
             '24 subquadros nos mesmos 0,40s: deitado, '
             'encolhe, gira pra longe e assenta levantando')
chao(d)
for cx, idx in zip((200, 395, 590, 785, 980, 1150),
                   (0, 4, 8, 12, 17, 23)):
    pose, rot = ROL[idx]
    por_girando(im, 'guigo', pose, rot, cx, 600, 315)
    d.text((cx, 618), f'quadro {idx + 1}/24',
           font=fonte(17), fill=BRANCO, anchor='ma')
d.text((640, 150), 'DARKNESS ROLANDO PRA LONGE',
       font=fonte(24), fill=VERDE, anchor='ma')
im.convert('RGB').save(REND / '320-rolamento-quadro-a-quadro.png')

# 321: recuperacao aerea — cambalhota pra longe
im, d = base('RECUPERAÇÃO AÉREA QUADRO A QUADRO — 0.68.0',
             '18 subquadros em 0,30s: escapada em SNAP, '
             'cambalhota pra longe e guarda aérea')
chao(d)
for cx, cy, idx in zip((170, 400, 630, 860),
                       (430, 360, 360, 430), (0, 5, 10, 17)):
    pose, rot = REC[idx]
    por_girando(im, 'mushi', pose, rot, cx, cy + 170)
    d.text((cx, 618), f'quadro {idx + 1}/18',
           font=fonte(17), fill=BRANCO, anchor='ma')
por(im, sprite('alex', 'idle2', 340, espelhar=True), 1130, 600)
d.text((1130, 618), 'oponente', font=fonte(17),
       fill=BRANCO, anchor='ma')
d.text((515, 150), 'MUSHI RECUPERANDO NO AR',
       font=fonte(24), fill=VERDE, anchor='ma')
im.convert('RGB').save(
    REND / '321-recuperacao-aerea-quadro-a-quadro.png')

# 322: ativacao do MAX — carrega, assinatura, guarda
im, d = base('ATIVAÇÃO DO MODO MAX QUADRO A QUADRO — 0.68.0',
             '22 subquadros nos primeiros 0,367s: agacha '
             'carregando, pose assinatura e guarda, aura atrás')
chao(d)
for cx, idx in zip((220, 520, 820, 1120), (0, 8, 15, 21)):
    pose, rot = MAXC[idx]
    # aura dourada/vermelha limpa atras do sprite
    aura = Image.new('RGBA', (300, 430), (0, 0, 0, 0))
    da = ImageDraw.Draw(aura)
    da.ellipse([45, 35, 255, 420], fill=(250, 204, 21, 34))
    da.ellipse([75, 65, 225, 410], fill=(239, 68, 68, 38))
    im.alpha_composite(aura, (cx - 150, 600 - 430))
    por(im, sprite('piu', pose, 340), cx, 600)
    d.text((cx, 618), f'quadro {idx + 1}/22',
           font=fonte(17), fill=BRANCO, anchor='ma')
d.text((640, 150), 'PIU ATIVANDO O MODO MAX!',
       font=fonte(24), fill=AMARELO, anchor='ma')
im.convert('RGB').save(
    REND / '322-ativacao-max-quadro-a-quadro.png')
print('renders 320-322 gerados')
