#!/usr/bin/env python3
"""Spoilers novos 205-208 Mobile / 133-135 3DS / 88-90 R36S:
CONTRA-ATAQUE KOF em paridade nas 3 versoes + escala de combo
100/90/80/68/56/45% + contador ACERTOS! em pt-BR.
Renders-espelho com sprites reais (nao captura de aparelho),
impacto so no ponto de contato, sem faisca flutuante."""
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
    d.text((img.width//2, img.height-15), txt, font=font(15 if img.width>=900 else 12),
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

def cena_contra(W,Hh,a,b,cap,acertos):
    # lutadores perto, membro encostando no defensor; SEM faisca
    # desenhada (nada flutuando - impacto limpo no contato real)
    img=Image.open(CEN).convert('RGBA').resize((W,Hh),Image.LANCZOS)
    d=ImageDraw.Draw(img,'RGBA'); chao=Hh-58; alt=int(Hh*0.63)
    ia=spr(a[0],a[1],alt); ib=ImageOps.mirror(spr(b[0],b[1],alt))
    xa=int(W*0.40)-ia.width//2; xb=int(W*0.605)-ib.width//2
    sombra(d,xa+ia.width//2,chao,ia.width)
    sombra(d,xb+ib.width//2,chao,ib.width)
    img.alpha_composite(ia,(xa,chao-alt))
    img.alpha_composite(ib,(xb,chao-alt))
    hud(img,a[2],b[2],a[0],b[0]); legenda(img,cap)
    d=ImageDraw.Draw(img,'RGBA')
    d.text((int(W*0.135),int(Hh*0.255)),f'{acertos} ACERTOS!',
           font=font(int(Hh*0.052)),fill=(250,204,21,255),anchor='mm',
           stroke_width=3,stroke_fill=(90,40,0,255))
    d.text((W//2,int(Hh*0.315)),'CONTRA-ATAQUE!',
           font=font(int(Hh*0.068)),fill=(255,120,60,255),anchor='mm',
           stroke_width=3,stroke_fill=(80,20,0,255))
    return img
saidas=[
 (MOB/'renders/205-contra-ataque-darkness-alex.png',
  cena_contra(960,540,('guigo','soco','DARKNESS'),('alex','hit','ALEX'),
   'ESPELHO 0.31.0 - garra do Darkness pune a preparacao do Alex: CONTRA-ATAQUE +20% - nao e captura',3)),
 (MOB/'renders/206-contra-ataque-nuscas-mushi.png',
  cena_contra(960,540,('nuscas','chute','NUSCAS'),('mushi','hit','MUSHI'),
   'ESPELHO 0.31.0 - chute do Nuscas interrompe o Mushi preparando golpe - nao e captura',4)),
 (MOB/'renders/207-contra-ataque-batuta-piu.png',
  cena_contra(960,540,('rodolpho','soco','BATUTA'),('piu','hit','PIU'),
   'ESPELHO 0.31.0 - Batuta pune a preparacao do Piu, combo perde dano a cada acerto - nao e captura',2)),
 (MOB/'renders/208-contra-ataque-alex-darkness.png',
  cena_contra(960,540,('alex','soco','ALEX'),('guigo','hit','DARKNESS'),
   'ESPELHO 0.31.0 - Alex tambem pune: contra-ataque vale pros dois lados - nao e captura',5)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/133-contra-ataque-mushi-alex.png',
  cena_contra(800,480,('mushi','soco','MUSHI'),('alex','hit','ALEX'),
   'ESPELHO 3DS 0.25.0 - Mushi pune a preparacao do Alex: CONTRA-ATAQUE +20% - nao e captura',3)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/134-contra-ataque-nuscas-piu.png',
  cena_contra(800,480,('nuscas','chute','NUSCAS'),('piu','hit','PIU'),
   'ESPELHO 3DS 0.25.0 - chute do Nuscas interrompe o Piu preparando - nao e captura',4)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/135-combo-acertos-batuta-nuscas.png',
  cena_contra(800,480,('rodolpho','chute','BATUTA'),('nuscas','hit','NUSCAS'),
   'ESPELHO 3DS 0.25.0 - combo 100/90/80/68/56/45% igual ao Mobile - nao e captura',5)),
 (H/'workspace/r36s-ports/aquela-galera/renders/88-contra-ataque-darkness-mushi.png',
  cena_contra(640,480,('guigo','especial','DARKNESS'),('mushi','hit','MUSHI'),
   'ESPELHO R36S v1.7.5 - garras punem a preparacao do Mushi +20%',3)),
 (H/'workspace/r36s-ports/aquela-galera/renders/89-contra-ataque-piu-alex.png',
  cena_contra(640,480,('piu','soco','PIU'),('alex','hit','ALEX'),
   'ESPELHO R36S v1.7.5 - Piu interrompe o Alex preparando golpe',2)),
 (H/'workspace/r36s-ports/aquela-galera/renders/90-combo-acertos-alex-batuta.png',
  cena_contra(640,480,('alex','chute','ALEX'),('rodolpho','hit','BATUTA'),
   'ESPELHO R36S v1.7.5 - escala de combo igual Mobile/3DS',4)),
]
for p,im in saidas:
    im.convert('RGB').save(p); print(p)
