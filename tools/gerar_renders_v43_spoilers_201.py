#!/usr/bin/env python3
"""Spoilers novos 201-204 Mobile / 130-132 3DS / 85-87 R36S.
Renders-espelho com sprites reais (nao captura de aparelho):
mesma altura pra todos, impacto so no ponto de contato,
sem meio-circulo no chute do Piu, bocas originais nitidas."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H/'workspace/jogo-luta-3ds/mobile'
SPR = MOB/'app/src/main/assets/sprites'
CEN = MOB/'app/src/main/assets/cenarios/bar.png'
def font(s):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        try: return ImageFont.truetype(p, s)
        except Exception: pass
    return ImageFont.load_default()
def spr(pasta, pose, alt):
    im = Image.open(SPR/pasta/'skin1'/f'{pose}.png').convert('RGBA')
    w = round(im.width*alt/im.height)
    return im.resize((w, alt), Image.LANCZOS)
def sombra(d, cx, y, w):
    d.ellipse([cx-w//2, y-8, cx+w//2, y+8], fill=(0,0,0,110))
def faisca(d, x, y, r=16):
    for dx, dy in [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]:
        d.line([x, y, x+dx*r, y+dy*r], fill=(255,220,90,255), width=3)
    d.ellipse([x-5, y-5, x+5, y+5], fill=(255,255,220,255))
def hud(img, n1, n2, p1, p2, tempo='60'):
    d = ImageDraw.Draw(img, 'RGBA'); W = img.width
    d.rectangle([24, 18, W//2-46, 42], fill=(40,200,90,255), outline=(0,0,0,255), width=3)
    d.rectangle([W//2+46, 18, W-24, 42], fill=(40,200,90,255), outline=(0,0,0,255), width=3)
    d.rectangle([W//2-38, 12, W//2+38, 58], fill=(15,10,25,255), outline=(255,200,40,255), width=3)
    d.text((W//2, 35), tempo, font=font(26), fill=(255,255,255,255), anchor='mm')
    for nome, pasta, lado in [(n1, p1, 0), (n2, p2, 1)]:
        x = 24 if lado == 0 else W-88
        d.rectangle([x, 48, x+64, 112], fill=(26,12,48,255),
                    outline=(255,200,40,255) if lado == 0 else (240,60,60,255), width=3)
        if pasta:
            im = Image.open(SPR/pasta/'skin1/idle.png').convert('RGBA')
            bb = im.getbbox(); im = im.crop(bb)
            rosto = im.crop((int(im.width*0.35), 0, im.width, int(im.height*0.30)))
            rosto = ImageOps.fit(rosto, (58, 58))
            if lado: rosto = ImageOps.mirror(rosto)
            img.alpha_composite(rosto, (x+3, 51))
        tx = 96 if lado == 0 else W-96
        d.text((tx, 62), nome, font=font(24), fill=(255,255,255,255),
               anchor='lm' if lado == 0 else 'rm', stroke_width=2, stroke_fill=(0,0,0,255))
def legenda(img, txt):
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle([0, img.height-30, img.width, img.height], fill=(12,8,20,235))
    d.text((img.width//2, img.height-15), txt, font=font(15),
           fill=(230,210,255,255), anchor='mm')
def cena(W, Hh, a, b, cap, contato=None, tempo='60'):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh), Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA'); chao = Hh-58; alt = int(Hh*0.63)
    ia = spr(a[0], a[1], alt); ib = ImageOps.mirror(spr(b[0], b[1], alt))
    xa = int(W*0.36)-ia.width//2; xb = int(W*0.64)-ib.width//2
    sombra(d, xa+ia.width//2, chao, ia.width); sombra(d, xb+ib.width//2, chao, ib.width)
    img.alpha_composite(ia, (xa, chao-alt)); img.alpha_composite(ib, (xb, chao-alt))
    if contato: faisca(ImageDraw.Draw(img, 'RGBA'), int(W*contato[0]), int(Hh*contato[1]))
    hud(img, a[2], b[2], a[0], b[0], tempo); legenda(img, cap)
    return img
def elenco(W, Hh, cap):
    img = Image.open(CEN).convert('RGBA').resize((W, Hh), Image.LANCZOS)
    d = ImageDraw.Draw(img, 'RGBA'); chao = Hh-58; alt = int(Hh*0.60)
    nomes = [('guigo','DARKNESS'),('rodolpho','BATUTA'),('nuscas','NUSCAS'),
             ('piu','PIU'),('mushi','MUSHI'),('alex','ALEX')]
    for i, (p, n) in enumerate(nomes):
        im = spr(p, 'idle', alt); cx = int(W*(i+0.5)/6)
        sombra(d, cx, chao, im.width)
        img.alpha_composite(im, (cx-im.width//2, chao-alt))
        d.text((cx, chao+14), n, font=font(16), fill=(255,255,255,255),
               anchor='mm', stroke_width=2, stroke_fill=(0,0,0,255))
    legenda(img, cap); return img
saidas = [
 (MOB/'renders/201-piu-chute-calca-azul-nuscas.png',
  cena(960,540,('piu','chute','PIU'),('nuscas','hit','NUSCAS'),
       'ESPELHO 0.30.9 - Piu de chute, calca jeans azul igual as outras poses - nao e captura')),
 (MOB/'renders/202-darkness-garra-alex-contato.png',
  cena(960,540,('guigo','especial','DARKNESS'),('alex','hit','ALEX'),
       'ESPELHO 0.30.9 - Darkness de garra, Alex voando, sem bola roxa - nao e captura')),
 (MOB/'renders/203-elenco-seis-mesma-altura.png',
  elenco(960,540,'ESPELHO 0.30.9 - elenco inteiro na mesma altura/proporcao do Darkness - nao e captura')),
 (MOB/'renders/204-mushi-judo-batuta-chao.png',
  cena(960,540,('mushi','soco','MUSHI'),('rodolpho','hit','BATUTA'),
       'ESPELHO 0.30.9 - Mushi avancando no Batuta, mesma altura - nao e captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/130-piu-chute-calca-azul.png',
  cena(800,480,('piu','chute','PIU'),('nuscas','bloquear','NUSCAS'),
       'ESPELHO 3DS 0.24.8 - chute do Piu com calca azul, guarda do Nuscas - nao e captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/131-darkness-garra-alex.png',
  cena(800,480,('guigo','soco','DARKNESS'),('alex','bloquear','ALEX'),
       'ESPELHO 3DS 0.24.8 - garra do Darkness na guarda do Alex bandana azul - nao e captura')),
 (H/'workspace/jogo-luta-3ds/3ds/renders/132-elenco-visual-original.png',
  elenco(800,480,'ESPELHO 3DS 0.24.8 - elenco no visual original, mesma altura - nao e captura')),
 (H/'workspace/r36s-ports/aquela-galera/renders/85-darkness-limpo-piu-chute.png',
  cena(640,480,('guigo','idle','DARKNESS'),('piu','chute','PIU'),
       'ESPELHO R36S v1.7.4 - Darkness limpo, Piu calca azul')),
 (H/'workspace/r36s-ports/aquela-galera/renders/86-elenco-mesma-altura.png',
  elenco(640,480,'ESPELHO R36S v1.7.4 - elenco na mesma altura - nao e captura')),
 (H/'workspace/r36s-ports/aquela-galera/renders/87-batuta-punho-sismico-contato.png',
  cena(640,480,('rodolpho','especial','BATUTA'),('mushi','hit','MUSHI'),
       'ESPELHO R36S v1.7.4 - Punho Sismico no contato')),
]
for p, im in saidas:
    im.convert('RGB').save(p); print(p)
