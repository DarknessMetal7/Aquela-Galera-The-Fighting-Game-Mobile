#!/usr/bin/env python3
"""Spoilers novos 213-216 Mobile / 139-141 3DS / 94-96 R36S:
CPU ANTI-AEREO DEDICADO (le a trajetoria do pulo de aproximacao,
uma decisao por pulo, chute de longe / soco-garra de perto,
tarde demais defende em pe), em paridade nas 3 versoes.
Renders-espelho com sprites reais (nao captura de aparelho),
contato membro x corpo, sem faisca/impacto flutuante."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps
H = pathlib.Path.home()
MOB = H/'workspace/jogo-luta-3ds/mobile'
SPR = MOB/'app/src/main/assets/sprites'
CEN = MOB/'app/src/main/assets/cenarios/bar.png'
def font(s):
    try: return ImageFont.truetype(
        '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    except Exception: return ImageFont.load_default()
def spr(pasta, pose, alt):
    im = Image.open(SPR/pasta/'skin1'/f'{pose}.png').convert('RGBA')
    return im.resize((round(im.width*alt/im.height), alt),
                     Image.LANCZOS)
def hud(img, n1, n2, p1, p2):
    d = ImageDraw.Draw(img, 'RGBA'); W = img.width
    d.rectangle([24,18,W//2-46,42], fill=(40,200,90,255),
                outline=(0,0,0,255), width=3)
    d.rectangle([W//2+46,18,W-24,42], fill=(40,200,90,255),
                outline=(0,0,0,255), width=3)
    d.rectangle([W//2-38,12,W//2+38,58], fill=(15,10,25,255),
                outline=(255,200,40,255), width=3)
    d.text((W//2,35), '60', font=font(26), fill=(255,255,255,255),
           anchor='mm')
    for nome, pasta, lado in [(n1,p1,0),(n2,p2,1)]:
        x = 24 if lado == 0 else W-88
        d.rectangle([x,48,x+64,112], fill=(26,12,48,255),
                    outline=(255,200,40,255) if lado == 0
                    else (240,60,60,255), width=3)
        im = Image.open(SPR/pasta/'skin1/idle.png').convert('RGBA')
        im = im.crop(im.getbbox())
        rosto = im.crop((int(im.width*0.35),0,im.width,
                         int(im.height*0.30)))
        rosto = ImageOps.fit(rosto,(58,58))
        if lado: rosto = ImageOps.mirror(rosto)
        img.alpha_composite(rosto,(x+3,51))
        tx = 96 if lado == 0 else W-96
        d.text((tx,62), nome, font=font(24), fill=(255,255,255,255),
               anchor='lm' if lado == 0 else 'rm', stroke_width=2,
               stroke_fill=(0,0,0,255))
def legenda(img, txt):
    d = ImageDraw.Draw(img,'RGBA')
    d.rectangle([0,img.height-30,img.width,img.height],
                fill=(12,8,20,235))
    d.text((img.width//2,img.height-15), txt,
           font=font(15 if img.width>=900 else 12),
           fill=(230,210,255,255), anchor='mm')
def cena_aa(W,Hh,atacante,cpu,cap,elev=0.17,dxa=0,dxc=0):
    """Esquerda pulando de aproximacao (chute aereo), direita CPU
    anti-aereo/defesa no chao; membro encostando, sem faisca."""
    img = Image.open(CEN).convert('RGBA').resize((W,Hh),Image.LANCZOS)
    d = ImageDraw.Draw(img,'RGBA'); chao = Hh-58
    alt = int(Hh*0.63)
    ia = spr(atacante[0],'chute',alt)
    ib = ImageOps.mirror(spr(cpu[0],cpu[1],alt))
    xa = int(W*0.385)-ia.width//2+dxa
    xb = int(W*0.615)-ib.width//2+dxc
    ya = chao-alt-int(Hh*elev)
    # sombra de quem pula: menor e mais clara, pes no chao
    d.ellipse([xa+ia.width//4,chao-6,xa+3*ia.width//4,chao+6],
              fill=(0,0,0,70))
    d.ellipse([xb+ib.width//6,chao-8,xb+5*ib.width//6,chao+8],
              fill=(0,0,0,110))
    img.alpha_composite(ia,(xa,ya))
    img.alpha_composite(ib,(xb,chao-alt))
    hud(img,atacante[2],cpu[2],atacante[0],cpu[0])
    legenda(img,cap)
    return img
saidas=[
 (MOB/'renders/213-cpu-anti-aereo-piu-alex.png',
  cena_aa(960,540,('piu','chute','PIU'),('alex','chute','ALEX'),
   'ESPELHO 0.33.0 — CPU Alex lê o pulo do Piu e derruba com anti-aéreo de longe — não é captura')),
 (MOB/'renders/214-cpu-anti-aereo-nuscas-darkness.png',
  cena_aa(960,540,('nuscas','chute','NUSCAS'),('guigo','soco','DARKNESS'),
   'ESPELHO 0.33.0 — pulo perto: CPU Darkness derruba o Nuscas com a garra rápida — não é captura',
   elev=0.13,dxc=-46)),
 (MOB/'renders/215-cpu-anti-aereo-alex-batuta.png',
  cena_aa(960,540,('alex','chute','ALEX'),('rodolpho','soco','BATUTA'),
   'ESPELHO 0.33.0 — CPU Batuta não deixa o Alex entrar pulando: anti-aéreo no tempo certo — não é captura',
   elev=0.15,dxc=-16)),
 (MOB/'renders/216-cpu-defende-pulo-mushi-nuscas.png',
  cena_aa(960,540,('mushi','chute','MUSHI'),('nuscas','bloquear','NUSCAS'),
   'ESPELHO 0.33.0 — tarde demais pra anti-aéreo: CPU Nuscas defende o pulo do Mushi em pé — não é captura',
   elev=0.065,dxa=16,dxc=-6)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/139-cpu-anti-aereo-piu-batuta.png',
  cena_aa(800,480,('piu','chute','PIU'),('rodolpho','soco','BATUTA'),
   'ESPELHO 3DS 0.27.0 — CPU Batuta derruba o pulo do Piu com soco anti-aéreo — não é captura',
   elev=0.115,dxc=-36)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/140-cpu-anti-aereo-alex-darkness.png',
  cena_aa(800,480,('alex','chute','ALEX'),('guigo','soco','DARKNESS'),
   'ESPELHO 3DS 0.27.0 — garra anti-aérea da CPU Darkness no pulo do Alex — não é captura',
   elev=0.13,dxc=-22)),
 (H/'workspace/jogo-luta-3ds/3ds/renders/141-cpu-defende-pulo-nuscas-mushi.png',
  cena_aa(800,480,('nuscas','chute','NUSCAS'),('mushi','bloquear','MUSHI'),
   'ESPELHO 3DS 0.27.0 — pulo já em cima: CPU Mushi defende em pé — não é captura',
   elev=0.065,dxa=12)),
 (H/'workspace/r36s-ports/aquela-galera/renders/94-cpu-anti-aereo-mushi-piu.png',
  cena_aa(640,480,('mushi','chute','MUSHI'),('piu','chute','PIU'),
   'ESPELHO R36S v1.9.0 — CPU Piu derruba o pulo do Mushi',
   elev=0.15,dxc=6)),
 (H/'workspace/r36s-ports/aquela-galera/renders/95-cpu-anti-aereo-alex-darkness.png',
  cena_aa(640,480,('alex','chute','ALEX'),('guigo','soco','DARKNESS'),
   'ESPELHO R36S v1.9.0 — garra anti-aérea da CPU Darkness',
   elev=0.13,dxc=-18)),
 (H/'workspace/r36s-ports/aquela-galera/renders/96-cpu-anti-aereo-piu-nuscas.png',
  cena_aa(640,480,('piu','chute','PIU'),('nuscas','chute','NUSCAS'),
   'ESPELHO R36S v1.9.0 — CPU Nuscas lê a trajetória do pulo',
   elev=0.16,dxc=4)),
]
for p,im in saidas:
    im.convert('RGB').save(p); print(p)
