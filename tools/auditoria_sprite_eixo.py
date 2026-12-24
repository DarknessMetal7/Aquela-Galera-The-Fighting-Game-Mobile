#!/usr/bin/env python3
"""Auditoria eixo/pes/paleta (MUGEN: eixo entre pes, Clsn) + renders espelho.
Nao copia asset SNK/MUGEN. Saidas rotuladas espelho, nao captura."""
import json,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
ROOT=os.path.expanduser("~/workspace/jogo-luta-3ds")
SPR=f"{ROOT}/mobile/app/src/main/assets/sprites"
CHARS=[("guigo","DARKNESS"),("rodolpho","BATUTA"),("nuscas","NUSCAS"),("piu","PIU"),("mushi","MUSHI"),("alex","ALEX")]
def font(n):
 for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
  if os.path.exists(p): return ImageFont.truetype(p,n)
 return ImageFont.load_default()
def quant(im):
 im=im.convert("RGBA"); px=[]
 for r,g,b,a in im.getdata():
  if a<96: px.append((0,0,0,0)); continue
  q=lambda v: round(v*19/255)*255//19
  px.append((q(r),q(g),q(b),255))
 im.putdata(px); return im
def load(c,pose,skin=1): return quant(Image.open(f"{SPR}/{c}/skin{skin}/{pose}.png"))
audit={}
for c,nome in CHARS:
 audit[nome]={}
 for pose in ["idle","idle2","andar","andar2","andar3","correr","correr2","correr3","soco","soco2","cair","cair2","hit","hit2"]:
  im=Image.open(f"{SPR}/{c}/skin1/{pose}.png").convert("RGBA"); bb=im.getbbox()
  cores=len(set(p[:3] for p in im.getdata() if p[3]>96))
  audit[nome][pose]={"w":im.width,"h":im.height,"bbox":bb,"cores":cores,
   "razao_largura_idle":round(im.width/Image.open(f"{SPR}/{c}/skin1/idle.png").width,2)}
os.makedirs(f"{ROOT}/docs",exist_ok=True)
json.dump(audit,open(f"{ROOT}/docs/auditoria-sprite-eixo.json","w"),indent=1,ensure_ascii=False)
# folha eixo/pes + cair2
W,H=1440,900; folha=Image.new("RGB",(W,H),(18,12,32)); d=ImageDraw.Draw(folha)
d.text((24,14),"AUDITORIA EIXO/PES + cair2 — linha = chao, cruz = eixo entre pes (espelho, nao captura)",font=font(24),fill=(255,220,120))
poses=["idle","andar2","andar3","correr2","correr3","cair2"]
for ri,(c,nome) in enumerate(CHARS):
 y0=60+ri*138; d.text((10,y0+50),nome,font=font(17),fill=(255,255,255))
 for ci,pose in enumerate(poses):
  im=load(c,pose); alvo=118 if pose!="cair2" else 86
  escala=alvo/im.height; im2=im.resize((max(1,int(im.width*escala)),alvo),Image.NEAREST)
  x=150+ci*215+(180-im2.width)//2; chao=y0+124
  folha.paste(im2,(x,chao-im2.height),im2)
  d.line([(150+ci*215,chao),(330+ci*215,chao)],fill=(90,220,140),width=2)
  cx=150+ci*215+90; d.line([(cx,chao-10),(cx,chao+8)],fill=(255,90,90),width=2)
  d.text((150+ci*215+4,y0+2),pose,font=font(14),fill=(190,170,255))
folha.save(f"{ROOT}/mobile/renders/71-auditoria-eixo-pes-cair2.png")
# luta espelho com/sem hitbox
def cena(hitbox=False,dx=0,poseA="soco",poseB="hit",impacto=True):
 bg=Image.open(f"{ROOT}/mobile/app/src/main/assets/cenarios/bar.png").convert("RGB").resize((960,540))
 bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(3))).enhance(0.55)
 d=ImageDraw.Draw(bg); chao=474
 d.rectangle([0,chao,960,540],fill=(28,24,34)); d.line([(0,chao),(960,chao)],fill=(120,100,150),width=2)
 a=load("alex",poseA); a=a.resize((int(a.width*348/a.height),348),Image.NEAREST)
 b=load("mushi",poseB); b=b.resize((int(b.width*348/b.height),348),Image.NEAREST).transpose(Image.FLIP_LEFT_RIGHT)
 ax, bx = 370+dx-a.width//2, 605-b.width//2
 for im,x in [(a,ax),(b,bx)]:
  d.ellipse([x+im.width//2-70,chao-8,x+im.width//2+70,chao+8],fill=(0,0,0))
  bg.paste(im,(x,chao-im.height),im)
 if impacto:
  cx,cy=ax+a.width-6,chao-288
  for ang in range(0,360,45):
   import math; L=26 if ang%90==0 else 16
   d.line([(cx,cy),(cx+L*math.cos(math.radians(ang)),cy+L*math.sin(math.radians(ang)))],fill=(255,230,150),width=3)
  d.ellipse([cx-7,cy-7,cx+7,cy+7],fill=(255,255,255))
 if hitbox:
  d.rectangle([ax+a.width-58,chao-312,ax+a.width+4,chao-262],outline=(255,60,60),width=3)
  d.rectangle([bx+30,chao-340,bx+b.width-30,chao],outline=(80,140,255),width=3)
  d.text((24,482),"TREINO: vermelho=Clsn1 hitbox (so ativo)  azul=Clsn2 hurtbox",font=font(18),fill=(255,255,255))
 # HUD
 d.rectangle([24,18,420,44],fill=(40,10,16),outline=(255,255,255)); d.rectangle([24,18,340,44],fill=(40,200,90))
 d.rectangle([540,18,936,44],fill=(40,10,16),outline=(255,255,255)); d.rectangle([620,18,936,44],fill=(40,200,90))
 d.rectangle([448,12,512,58],fill=(10,10,16),outline=(255,200,60),width=3)
 d.text((462,18),"87",font=font(30),fill=(255,255,255))
 d.text((24,50),"ALEX",font=font(22),fill=(255,255,255)); d.text((850,50),"MUSHI",font=font(22),fill=(255,255,255))
 d.text((24,510),"ESPELHO DO MOTOR — nao e captura | Mobile 0.22 / 3DS 0.16",font=font(15),fill=(220,210,255))
 return bg
cena().save(f"{ROOT}/mobile/renders/72-luta-espelho-impacto-menor.png")
cena(hitbox=True).save(f"{ROOT}/mobile/renders/73-luta-espelho-hitbox-treino.png")
# video espelho 5s 30fps
frames=[]
for i in range(150):
 if i<45: fr=cena(poseA=["andar","andar2","andar3"][(i//6)%3],poseB="idle",impacto=False,dx=-90+i*2)
 elif i<75: fr=cena(poseA=["correr","correr2","correr3"][(i//4)%3],poseB="idle",impacto=False,dx=-10+(i-45))
 elif i<90: fr=cena(poseA="soco2",poseB="idle",impacto=False,dx=20)
 elif i<105: fr=cena(poseA="soco",poseB="hit",impacto=True,dx=20)  # hitstop segurado
 else: fr=cena(poseA="idle",poseB="cair2" if i>120 else "hit2",impacto=False,dx=0)
 d=ImageDraw.Draw(fr); d.text((24,84),"andar/correr/soco — conferir deslize e contato",font=font(18),fill=(255,230,160))
 frames.append(fr)
os.makedirs("/tmp/agframes",exist_ok=True)
for i,fr in enumerate(frames): fr.save(f"/tmp/agframes/{i:03d}.png")
print(json.dumps({k:{p:v["razao_largura_idle"] for p,v in audit[k].items() if p in("cair2","andar2","andar3","correr2","correr3")} for k in audit},indent=1))
