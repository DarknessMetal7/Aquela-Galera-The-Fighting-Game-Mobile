#!/usr/bin/env python3
"""Renders 0.16.0 intro praca/show metal + titulo luar + plateia
mesmo estilo. Espelho do motor com sprites/logo reais do jogo,
nao captura do aparelho."""
import math,os
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
SPR=os.path.join(BASE,"app/src/main/assets/sprites");REN=os.path.join(BASE,"renders")
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PASTAS=["guigo","rodolpho","nuscas","piu","mushi","alex"]
def F(t):return ImageFont.truetype(FB,t)
def spr(i,pose,h,flip=False,skin=1,dark=1.0):
 im=Image.open(f"{SPR}/{PASTAS[i]}/skin{skin}/{pose}.png").convert("RGBA")
 bb=im.getbbox();im=im.crop(bb);w=int(im.width*h/im.height);im=im.resize((w,h))
 if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
 if dark<1:
  r,g,b,a=im.split();im=Image.merge("RGBA",[c.point(lambda v:int(v*dark)) for c in (r,g,b)]+[a])
 return im
def paste(im,sp,cx,base):im.alpha_composite(sp,(int(cx-sp.width/2),int(base-sp.height)))
def praca(camY=0):
 im=Image.new("RGBA",(960,540));d=ImageDraw.Draw(im,"RGBA")
 for i in range(18):
  f=i/18;d.rectangle([0,i*30,960,i*30+31],fill=(int(6+14*f),int(8+10*f),int(34-16*f),255))
 for i in range(90):
  x=(i*173.3)%960;y=(i*97.7)%330-camY*.25
  if y>-4:d.ellipse([x-1.5,y-1.5,x+1.5,y+1.5],fill=(230,235,255,180))
 d.ellipse([656,26,840,210],fill=(220,230,255,46));d.ellipse([702,72,794,164],fill=(238,242,250,255))
 d.ellipse([723,99,741,117],fill=(205,214,230,255));d.ellipse([755,127,769,141],fill=(205,214,230,255))
 oy=camY;py=150+oy
 if py<620:
  d.rounded_rectangle([258,py,702,py+62],8,fill=(16,8,34,235),outline=(239,68,68,255),width=3)
  d.text((480,py+31),"SHOW DE METAL",font=F(40),fill=(250,204,21,255),anchor="mm")
  ov=Image.new("RGBA",(960,540),(0,0,0,0));od=ImageDraw.Draw(ov)
  for i in range(5):
   fx=290+i*95;od.polygon([(fx-12,py-12),(fx+12,py-12),(fx+80,468+oy),(fx-80,468+oy)],fill=(255,220,160,28))
  im.alpha_composite(ov);d=ImageDraw.Draw(im,"RGBA")
  for i in range(5):
   fx=290+i*95;d.ellipse([fx-8,py-22,fx+8,py-6],fill=(255,235,190,255))
  for bx in (150,742):
   for j in range(3):
    by=py+66+j*62;d.rounded_rectangle([bx,by,bx+68,by+56],5,fill=(18,18,26,255),outline=(70,70,90,255),width=2)
    d.ellipse([bx+17,by+11,bx+51,by+45],fill=(52,52,68,255))
  d.rectangle([258,py+62,702,py+150],fill=(5,3,12,120))
 for tx in (62,898):
  d.rectangle([tx-7,300+oy,tx+7,468+oy],fill=(16,26,20,255))
  for dx,dy,r in [(0,262,58),(-40,292,40),(40,292,40)]:d.ellipse([tx+dx-r,dy+oy-r,tx+dx+r,dy+oy+r],fill=(16,26,20,255))
 for px in (128,832):
  d.rectangle([px-3,252+oy,px+3,468+oy],fill=(40,42,54,255));d.ellipse([px-34,210+oy,px+34,278+oy],fill=(255,220,150,60));d.ellipse([px-10,234+oy,px+10,254+oy],fill=(255,226,160,255))
 d.rectangle([0,468+oy,960,540+oy],fill=(30,32,46,255))
 for gx in range(-7,8):d.line([480+gx*64,468+oy,480+gx*160,540+oy],fill=(170,185,220,70),width=2)
 d.ellipse([300,460+oy,660,512+oy],fill=(220,232,255,36))
 return im
def balao(d,x,y,fala):
 d.rounded_rectangle([x-62,y-26,x+62,y+8],10,fill=(245,245,250,232),outline=(30,27,45,255),width=2)
 d.polygon([(x-8,y+8),(x+10,y+8),(x,y+24)],fill=(245,245,250,232))
 d.text((x,y-9),fala,font=F(17),fill=(30,27,45,255),anchor="mm")
# 39 intro soco
im=praca();d=ImageDraw.Draw(im,"RGBA")
for idx,ax,fala in [(0,118,"Alex, calma!"),(1,232,"Eita!"),(2,730,"Carregando..."),(3,848,"Qua?!")]:
 d.ellipse([ax-52,463,ax+52,477],fill=(0,0,0,130));paste(im,spr(idx,"bloquear",196,ax>480),ax,472);balao(d,ax,230,fala)
paste(im,spr(5,"soco",242),418,472);paste(im,spr(4,"hit",242,True),612,472)
ix,iy=554,250
for i in range(8):
 a=i*.7854+.4;d.line([ix+math.cos(a)*14,iy+math.sin(a)*14,ix+math.cos(a)*58,iy+math.sin(a)*58],fill=(255,236,150,255),width=5)
d.ellipse([ix-17,iy-17,ix+17,iy+17],fill=(255,236,150,255))
d.text((548,198),"POW!",font=F(34),fill=(250,204,21,255),anchor="mm",stroke_width=2,stroke_fill=(90,40,0,255))
d.text((480,40),"ALEX x MUSHI",font=F(30),fill=(255,255,255,255),anchor="mm")
d.text((480,72),"na praca, no show de metal",font=F(17),fill=(216,180,254,255),anchor="mm")
im.convert("RGB").save(f"{REN}/39-intro-praca-soco.png")
# 40 camera sobe / titulo luar
for nome,cam,press in [("40-intro-camera-lua.png",360,"TOQUE PARA COMECAR"),("41-titulo-aquela-galera-luar.png",360,"TOQUE PARA COMECAR")]:
 im=praca(cam);d=ImageDraw.Draw(im,"RGBA")
 logo=Image.open(os.path.join(BASE,"app/src/main/assets/logo.png")).convert("RGBA")
 lh=392;lw=int(logo.width*lh/logo.height);logo=logo.resize((lw,lh));im.alpha_composite(logo,(480-lw//2,196-lh//2))
 d.text((480,414),"By DarknessMetal7",font=F(21),fill=(216,180,254,255),anchor="mm")
 ov=Image.new("RGBA",(960,540),(0,0,0,0));ImageDraw.Draw(ov).rectangle([0,430,960,540],fill=(4,2,12,90));im.alpha_composite(ov);d=ImageDraw.Draw(im,"RGBA")
 for i in range(6):
  ax=118+i*145;paste(im,spr(i,"idle",118,ax>480),ax,566)
 d.polygon([(252,438),(730,438),(708,486),(230,486)],fill=(76,18,120,225),outline=(250,204,21,255))
 d.text((480,462),press,font=F(38),fill=(250,204,21,255),anchor="mm")
 im.convert("RGB").save(f"{REN}/{nome}")
# 42 plateia mesmo estilo (Usina)
bar=Image.open(os.path.join(BASE,"app/src/main/assets/cenarios/bar.png")).convert("RGBA").resize((960,540))
d=ImageDraw.Draw(bar,"RGBA")
for i in range(13):
 px=58+i*72;pulo=abs(math.sin(i*1.37))*9
 paste(bar,spr(i%6,"taunt" if i%5==1 else "idle",118,px>480,1+i%5,.75),px,574-pulo)
ov=Image.new("RGBA",(960,540),(0,0,0,0));ImageDraw.Draw(ov).rectangle([0,392,960,540],fill=(6,4,16,105));bar.alpha_composite(ov)
paste(bar,spr(4,"idle",260),330,472);paste(bar,spr(5,"idle",260,True),630,472)
bar.convert("RGB").save(f"{REN}/42-plateia-mesmo-estilo.png")
print("renders 39-42")
