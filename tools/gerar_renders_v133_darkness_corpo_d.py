#!/usr/bin/env python3
"""Renders-espelho 512-514 (0.133.0): corpo do
Darkness harmonizado pra paleta D. Espelho com
os sprites reais na escala/ancora do motor
(altura 348 x fatorPose, centro nos pes,
nearest como o lutador), nao e captura do
aparelho. Guardados, nao mostrar ainda (Regra
das 3 imagens a cada 3 horas)."""
import io
import pathlib
import zipfile

from PIL import Image, ImageDraw, ImageFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SPR = RAIZ / 'app/src/main/assets/sprites'
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FATOR = {'idle': 1.0, 'andar2': 0.99, 'correr2': 0.94,
         'pular2': 0.82, 'hit2': 0.94, 'bloquear2': 0.97,
         'cair2': 0.55, 'agachar2': 0.80, 'levantar': 0.64,
         'idle2': 1.0}
ZIP = zipfile.ZipFile(
    RAIZ / 'tools/sprites-guigo-antes-v133-darkness-corpo-d.zip')


def fonte(tam):
    return ImageFont.truetype(FB, tam)


def fundo():
    im = Image.new('RGB', (960, 540), (16, 10, 30))
    d = ImageDraw.Draw(im, 'RGBA')
    for y in range(540):
        d.line([(0, y), (960, y)],
               fill=(16 + y // 36, 10, 30 + y // 22))
    d.ellipse([796, 30, 886, 120], fill=(226, 232, 240))
    d.ellipse([768, 20, 858, 110], fill=(18, 10, 34))
    for i in range(60):
        x = (i * 149) % 950 + 5
        y = (i * 83) % 280 + 8
        d.ellipse([x, y, x + 2, y + 2],
                  fill=(216, 180, 254, 140))
    d.rectangle([0, 468, 960, 540], fill=(20, 12, 38))
    d.line([(0, 468), (960, 468)],
           fill=(139, 92, 246), width=3)
    return im, d


def desenha(im, sprite, cx, base, altura):
    larg = max(1, int(sprite.width * altura / sprite.height))
    s = sprite.resize((larg, altura), Image.NEAREST)
    d = ImageDraw.Draw(im, 'RGBA')
    d.ellipse([cx - 66, base - 9, cx + 66, base + 7],
              fill=(0, 0, 0, 130))
    im.paste(s, (cx - larg // 2, base - altura), s)


def guigo(pose):
    return Image.open(
        SPR / f'guigo/skin1/{pose}.png').convert('RGBA')


def guigo_antes(pose):
    return Image.open(
        io.BytesIO(ZIP.read(f'{pose}.png'))).convert('RGBA')


def rotulo(d, x, y, texto):
    d.text((x, y), texto, font=fonte(17),
           fill=(240, 234, 255), stroke_width=2,
           stroke_fill=(10, 6, 20))


# 512: tira do corpo na paleta D
im, d = fundo()
rotulo(d, 24, 18, 'DARKNESS - CORPO NA PALETA D (0.133.0)')
for pose, cx in [('idle', 110), ('andar2', 290),
                 ('pular2', 470), ('hit2', 640),
                 ('cair2', 820)]:
    desenha(im, guigo(pose), cx, 470,
            int(348 * FATOR[pose]))
    rotulo(d, cx - 42, 498, pose.upper())
im.save(RAIZ / 'renders/512-darkness-corpo-d-tira.png')

# 513: antes x agora (andar/apanhar) com idle D de referencia
im, d = fundo()
rotulo(d, 24, 18, 'ANTES x AGORA - MESMA POSE, PALETA D')
desenha(im, guigo('idle'), 105, 470, 348)
rotulo(d, 63, 498, 'IDLE D')
for pose, cx in [('andar2', 385), ('hit2', 725)]:
    desenha(im, guigo_antes(pose), cx - 95, 470,
            int(348 * FATOR[pose]))
    desenha(im, guigo(pose), cx + 95, 470,
            int(348 * FATOR[pose]))
    rotulo(d, cx - 130, 498, 'ANTES')
    rotulo(d, cx + 55, 498, 'AGORA')
im.save(RAIZ / 'renders/513-darkness-corpo-d-antes-agora.png')

# 514: leitura em luta (bloquear/agachar/levantar/correr)
im, d = fundo()
rotulo(d, 24, 18, 'DARKNESS - BLOQUEAR/AGACHAR/LEVANTAR/CORRER')
for pose, cx in [('bloquear2', 130), ('agachar2', 360),
                 ('levantar', 570), ('correr2', 800)]:
    desenha(im, guigo(pose), cx, 470,
            int(348 * FATOR[pose]))
    rotulo(d, cx - 52, 498, pose.upper())
im.save(RAIZ / 'renders/514-darkness-corpo-d-luta.png')
print('renders 512-514 gerados')
