#!/usr/bin/env python3
"""Spoilers novos 234-236 Mobile / 158-160 3DS / 113-115 R36S:
PUNICAO em paridade nas 3 versoes. Renders-espelho com sprites
reais (nao captura): quem pune com o membro estendido tocando
o corpo de quem esta na recuperacao do proprio golpe (pose
hit, recuando), faisca dura no ponto de contato, aviso
PUNIU!, HUD retrato Opcao A. Sem borrao; Darkness so garra;
rosto do Alex limpo; sprites aprovados intocados."""
import pathlib, math
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H/'workspace/jogo-luta-3ds/mobile'
SPR = MOB/'app/src/main/assets/sprites'
CEN = MOB/'app/src/main/assets/cenarios/bar.png'

def font(s):
    try:
        return ImageFont.truetype(
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception:
        return ImageFont.load_default()

def spr(pasta, pose, alt):
    im = Image.open(SPR/pasta/'skin1'/f'{pose}.png').convert('RGBA')
    return im.resize((round(im.width*alt/im.height), alt),
                     Image.LANCZOS)

def hud(img, n1, n2, p1, p2):
    d = ImageDraw.Draw(img, 'RGBA'); W = img.width
    d.rectangle([24, 18, W//2-46, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W//2+46, 18, W-24, 42], fill=(40, 200, 90, 255),
                outline=(0, 0, 0, 255), width=3)
    d.rectangle([W//2-38, 12, W//2+38, 58], fill=(15, 10, 25, 255),
                outline=(255, 200, 40, 255), width=3)
    d.text((W//2, 35), '60', font=font(26), fill=(255, 255, 255, 255),
           anchor='mm')
    for nome, pasta, lado in [(n1, p1, 0), (n2, p2, 1)]:
        x = 24 if lado == 0 else W-88
        d.rectangle([x, 48, x+64, 112], fill=(26, 12, 48, 255),
                    outline=(255, 200, 40, 255) if lado == 0
                    else (240, 60, 60, 255), width=3)
        im = Image.open(SPR/pasta/'skin1/idle.png').convert('RGBA')
        im = im.crop(im.getbbox())
        rosto = im.crop((int(im.width*0.35), 0, im.width,
                         int(im.height*0.30)))
        rosto = ImageOps.fit(rosto, (58, 58))
        if lado:
            rosto = ImageOps.mirror(rosto)
        img.alpha_composite(rosto, (x+3, 51))
        tx = 96 if lado == 0 else W-96
        d.text((tx, 62), nome, font=font(24),
               fill=(255, 255, 255, 255),
               anchor='lm' if lado == 0 else 'rm', stroke_width=2,
               stroke_fill=(0, 0, 0, 255))

def cena(W, Hh, atk, dfn, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh),
                                                 Image.LANCZOS)
    chao = Hh - 58
    alt = int(Hh * 0.52)
    ia = spr(atk[0], 'soco', alt)          # punho/garra estendido
    ib = ImageOps.mirror(spr(dfn[0], 'hit', alt))  # recuando
    ba, bb = ia.getbbox(), ib.getbbox()
    # defensor a direita; ponta do membro encosta no tronco dele
    xb = int(W*0.60) - bb[0]
    # altura da ponta do membro e borda real do corpo do
    # defensor nessa altura (scan de alfa): contato de verdade
    alfa_a = ia.getchannel('A'); col = ba[2]-3
    linhas_a = [y for y in range(ia.height)
                if alfa_a.getpixel((col, y)) > 128]
    punho_y = linhas_a[len(linhas_a)//2] if linhas_a else ba[1]+40
    alfa_b = ib.getchannel('A')
    esquerda = bb[2]
    for y in range(max(0, punho_y-12), min(ib.height, punho_y+13)):
        for x in range(bb[0], bb[2]):
            if alfa_b.getpixel((x, y)) > 128:
                esquerda = min(esquerda, x); break
    xa = xb + esquerda - ba[2] + int(alt*0.05)
    d = ImageDraw.Draw(img, 'RGBA')
    for x, b in [(xa, ba), (xb, bb)]:
        d.ellipse([x+b[0]+6, chao-6, x+b[2]-6, chao+7],
                  fill=(0, 0, 0, 110))
    img.alpha_composite(ib, (xb, chao-ib.height))
    img.alpha_composite(ia, (xa, chao-ia.height))
    # faisca dura no contato: ponta real do membro (coluna
    # mais a direita do sprite) x tronco, sem borrao
    cy = chao - ia.height + punho_y
    cx = xa + ba[2] - 4
    d = ImageDraw.Draw(img, 'RGBA')
    for ang in range(0, 360, 45):
        r1, r2 = alt*0.045, alt*0.11
        d.line([cx+math.cos(math.radians(ang))*r1,
                cy+math.sin(math.radians(ang))*r1,
                cx+math.cos(math.radians(ang))*r2,
                cy+math.sin(math.radians(ang))*r2],
               fill=(251, 146, 60, 255), width=max(3, W//240))
    d.ellipse([cx-7, cy-7, cx+7, cy+7], fill=(255, 237, 213, 255),
              outline=(67, 20, 7, 255), width=2)
    hud(img, atk[1], dfn[1], atk[0], dfn[0])
    d = ImageDraw.Draw(img, 'RGBA')
    d.text((W//2, 140 if Hh >= 500 else 130), 'PUNIU!',
           font=font(42 if W >= 800 else 30),
           fill=(251, 146, 60, 255), anchor='mm',
           stroke_width=3, stroke_fill=(67, 20, 7, 255))
    d.rectangle([0, Hh-30, W, Hh], fill=(12, 8, 20, 235))
    fs = 15 if W >= 900 else 12
    while fs > 9 and d.textlength(cap, font=font(fs)) > W-16:
        fs -= 1
    d.text((W//2, Hh-15), cap, font=font(fs),
           fill=(230, 210, 255, 255), anchor='mm')
    return img

M = MOB/'renders'
D = H/'workspace/jogo-luta-3ds/3ds/renders'
R = H/'workspace/r36s-ports/aquela-galera/renders'
saidas = [
 (M/'234-punicao-darkness-alex.png',
  cena(960, 540, ('guigo', 'DARKNESS'), ('alex', 'ALEX'),
       'ESPELHO 0.39.0 — Alex teve o golpe defendido e o Darkness cobra na recuperação: PUNIU! +10% — não é captura')),
 (M/'235-punicao-mushi-batuta.png',
  cena(960, 540, ('mushi', 'MUSHI'), ('rodolpho', 'BATUTA'),
       'ESPELHO 0.39.0 — Batuta errou o chute no vazio e o Mushi pune a recuperação — não é captura')),
 (M/'236-punicao-cpu-piu-nuscas.png',
  cena(960, 540, ('piu', 'PIU'), ('nuscas', 'NUSCAS'),
       'ESPELHO 0.39.0 — CPU (Piu) defendeu o especial e pune ao sair do blockstun — não é captura')),
 (D/'158-punicao-alex-mushi.png',
  cena(800, 480, ('alex', 'ALEX'), ('mushi', 'MUSHI'),
       'ESPELHO 3DS 0.33.0 — Alex defende e cobra na recuperação do Mushi: PUNIU! — não é captura')),
 (D/'159-punicao-nuscas-piu.png',
  cena(800, 480, ('nuscas', 'NUSCAS'), ('piu', 'PIU'),
       'ESPELHO 3DS 0.33.0 — Piu errou e o Nuscas pune a recuperação — não é captura')),
 (D/'160-punicao-cpu-batuta-darkness.png',
  cena(800, 480, ('rodolpho', 'BATUTA'), ('guigo', 'DARKNESS'),
       'ESPELHO 3DS 0.33.0 — CPU (Batuta) defendeu e pune a recuperação do Darkness — não é captura')),
 (R/'113-punicao-piu-alex.png',
  cena(640, 480, ('piu', 'PIU'), ('alex', 'ALEX'),
       'ESPELHO R36S v1.15.0 — Piu cobra na recuperação do Alex: PUNIU!')),
 (R/'114-punicao-darkness-mushi.png',
  cena(640, 480, ('guigo', 'DARKNESS'), ('mushi', 'MUSHI'),
       'ESPELHO R36S v1.15.0 — garra do Darkness pune o golpe defendido do Mushi')),
 (R/'115-punicao-cpu-batuta-nuscas.png',
  cena(640, 480, ('rodolpho', 'BATUTA'), ('nuscas', 'NUSCAS'),
       'ESPELHO R36S v1.15.0 — CPU (Batuta) defendeu e pune a recuperação do Nuscas')),
]
for p, im in saidas:
    im.convert('RGB').save(p)
    print(p)
