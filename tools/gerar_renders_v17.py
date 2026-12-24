#!/usr/bin/env python3
"""Renders 0.17.0 formatos: menu, escolha de formato Arcade/VS,
conexoes VS Jogador, selecao 2v2, HUD e vitoria de time.
Espelho do motor com sprites/logo reais, nao captura."""
import math,os
from PIL import Image,ImageDraw,ImageFont
BASE=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
SPR=os.path.join(BASE,"app/src/main/assets/sprites");REN=os.path.join(BASE,"renders")
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PASTAS=["guigo","rodolpho","nuscas","piu","mushi","alex"]
def F(t):return ImageFont.truetype(FB,t)
def spr(i,pose,h,flip=False,skin=1):
 im=Image.open(f"{SPR}/{PASTAS[i]}/skin{skin}/{pose}.png").convert("RGBA")
 bb=im.getbbox();im=im.crop(bb);w=int(im.width*h/im.height);im=im.resize((w,h))
 if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
 return im
def paste(im,sp,cx,base):im.alpha_composite(sp,(int(cx-sp.width/2),int(base-sp.height)))
def fundo():
 im=Image.new("RGBA",(960,540));d=ImageDraw.Draw(im,"RGBA")
 for i in range(18):
  f=i/18;d.rectangle([0,i*30,960,i*30+31],fill=(int(24-16*f),int(10-6*f),int(44-26*f),255))
 for x in range(0,961,60):d.line([x,0,x,468],fill=(139,92,246,60),width=2)
 for y in range(0,469,60):d.line([0,y,960,y],fill=(139,92,246,60),width=2)
 d.line([0,468,960,468],fill=(168,85,247,160),width=3)
 for i in range(26):
  cx=i*38.4;h=52+30*(0.5+0.5*math.sin(i*1.7))
  d.polygon([(cx-26,540),(cx,540-h),(cx+26,540)],fill=(220,38,38,105))
  d.polygon([(cx-15,540),(cx,540-h*0.62),(cx+15,540)],fill=(249,115,22,130))
 return im
def logo(im,cy,h):
 lg=Image.open(os.path.join(BASE,"app/src/main/assets/logo.png")).convert("RGBA")
 w=int(lg.width*h/lg.height);lg=lg.resize((w,h));im.alpha_composite(lg,(480-w//2,int(cy-h/2)))
def caixa(d,r,fill,outline,w=3,rad=14):d.rounded_rectangle(r,rad,fill=fill,outline=outline,width=w)
def txt(d,x,y,s,tam,cor,anchor="mm"):d.text((x,y),s,font=F(tam),fill=cor,anchor=anchor,stroke_width=2,stroke_fill=(0,0,0,160))
# 43 menu
im=fundo();d=ImageDraw.Draw(im,"RGBA");logo(im,72,150)
txt(d,480,162,"By DarknessMetal7",15,(216,180,254,255))
itens=[("ARCADE","1v1 · 2v2 · 3v3 + chefao"),("VS","CPU ou jogador · 1v1 · 2v2 · 3v3"),("TREINO","aprenda os golpes"),("PONTUACOES","recordes"),("OPCOES","tempo, som e cenario"),("CREDITOS","quem fez o jogo")]
for i,(nome,desc) in enumerate(itens):
 y=176+i*52;r=[202,y,758,y+46]
 d.polygon([(228,y),(758,y),(732,y+46),(202,y+46)],fill=(20,10,38,225),outline=(139,92,246,255),width=3)
 d.rectangle([218,y+7,229,y+39],fill=(109,40,217,255))
 txt(d,260,y+23,">",24,(250,204,21,255));txt(d,330,y+23,nome,29,(255,255,255,255),"lm")
 txt(d,724,y+23,desc,15,(200,180,230,255),"rm")
txt(d,480,524,"versao 0.17.0 - toque numa opcao",16,(180,160,210,255))
im.convert("RGB").save(f"{REN}/43-menu-formatos.png")
# 44/45 formato
for nome_arq,titulo,sub,vsjog in [("44-formato-arcade.png","ARCADE","escolha o formato da escada ate o chefao",None),("45-formato-vs-jogador.png","VS","escolha o formato da luta",True)]:
 im=fundo();d=ImageDraw.Draw(im,"RGBA");logo(im,62,128)
 txt(d,480,168,titulo,44,(255,255,255,255));txt(d,480,194,sub,18,(200,180,230,255))
 for i,(n,nm,desc) in enumerate([(1,"SOLO","voce sozinho contra um"),(2,"DUPLA","dois de cada lado, na ordem"),(3,"TEAM","time de tres, estilo KOF")]):
  x0=52+i*296;r=[x0,212,x0+272,392];dest=(n==2)
  caixa(d,r,(52,16,96,240) if dest else (20,10,38,225),(250,204,21,255) if dest else (139,92,246,255),4,16)
  txt(d,x0+136,248,f"{n} VS {n}",40,(255,255,255,255));txt(d,x0+136,286,nm,24,(250,204,21,255))
  for k in range(n):
   ax=x0+136+(k-(n-1)/2)*72;paste(im,spr((i*2+k)%6,"idle",79),ax,372)
  d=ImageDraw.Draw(im,"RGBA");txt(d,x0+136,384,desc,13,(200,180,230,255))
 if vsjog is None:
  txt(d,480,440,"eliminacao estilo KOF: quem vence fica em campo +15%",17,(200,180,230,255))
 else:
  caixa(d,[202,408,758,466],(20,10,38,240),(250,204,21,255),3,14)
  d.rectangle([202,408,286,466],fill=(109,40,217,255));d.rectangle([674,408,758,466],fill=(109,40,217,255))
  txt(d,244,437,"<",30,(255,255,255,255));txt(d,716,437,">",30,(255,255,255,255))
  txt(d,480,434,"VS JOGADOR",32,(255,255,255,255));txt(d,480,458,"contra um amigo, cada um no seu aparelho",14,(200,180,230,255))
 caixa(d,[380,478,580,526],(20,10,38,225),(139,92,246,255),3,12);txt(d,480,502,"< VOLTAR",24,(255,255,255,255))
 im.convert("RGB").save(f"{REN}/{nome_arq}")
# 46 conexoes
im=fundo();d=ImageDraw.Draw(im,"RGBA");logo(im,72,150)
txt(d,480,176,"VS JOGADOR · 2 VS 2 · DUPLA",36,(255,255,255,255))
txt(d,480,206,"jogue contra um amigo, cada um no seu celular",18,(200,180,230,255))
for i,(t,desc,dest) in enumerate([("BLUETOOTH (LOCAL)","lado a lado pelo Bluetooth, sem internet",False),("WIRELESS / WI-FI DIRECT","sem internet, lado a lado, sem roteador",True),("WI-FI COM INTERNET","online pelo IP do amigo (porta 7777)",False),("VOLTAR","",False)]):
 y=214+i*70;caixa(d,[212,y,748,y+62],(109,40,217,255) if dest else (20,10,38,230),(250,204,21,255) if dest else (139,92,246,255),3,14)
 txt(d,480,y+24,t,28,(255,255,255,255))
 if desc:txt(d,480,y+49,desc,15,(216,180,254,255))
im.convert("RGB").save(f"{REN}/46-vs-jogador-conexoes.png")
# 47 selecao 2v2 fase CPU (simplificada fiel: lados grandes + grade + selos)
im=Image.new("RGBA",(960,540),(12,8,34,255));d=ImageDraw.Draw(im,"RGBA")
d.ellipse([16,66,260,524],fill=(168,85,247,60));d.ellipse([700,66,944,524],fill=(239,68,68,55))
paste(im,spr(0,"idle",470),138,542);paste(im,spr(5,"idle",470,True),822,542);d=ImageDraw.Draw(im,"RGBA")
caixa(d,[424,8,536,38],(12,6,28,230),(139,92,246,255),2,6);txt(d,480,23,"= VOLTAR",17,(255,255,255,255))
txt(d,480,102,"VS CPU 2 VS 2 · DUPLA · ESCOLHA O 1o DA CPU",15,(216,180,254,255))
txt(d,138,442,"DARKNESS",36,(255,255,255,255));txt(d,822,442,"ALEX",36,(255,255,255,255))
for i in range(7):
 x0=330+i*44;r=[x0,216,x0+38,280]
 if i<6:
  sp=spr(i,"idle",64);im.alpha_composite(sp,(x0+1,217));d=ImageDraw.Draw(im,"RGBA")
 else:caixa(d,r,(5,2,2,255),(220,38,38,255),3,6);txt(d,x0+19,252,"?",36,(250,204,21,255))
 d.rectangle(r,outline=(220,228,255,220),width=2)
 if i in (0,4):
  d.rectangle([x0,216,x0+22,233],fill=(250,204,21,255));txt(d,x0+11,224,f"{1 if i==0 else 2}o",12,(30,16,8,255))
 if i==5:d.rectangle([x0+16,263,x0+38,280],fill=(220,38,38,255));txt(d,x0+27,271,"1o",12,(255,255,255,255))
txt(d,480,442,"VS",36,(250,204,21,255))
txt(d,480,460,"CPU: ALEX → ? · seu time: DARKNESS → MUSHI",15,(200,180,230,255))
caixa(d,[350,468,610,520],(109,40,217,255),(250,204,21,255),3,10);txt(d,480,494,"CONFIRMAR CPU 2o >",21,(255,255,255,255))
im.convert("RGB").save(f"{REN}/47-selecao-2-contra-2.png")
# 48 vitoria time
im=fundo();d=ImageDraw.Draw(im,"RGBA")
d.rectangle([0,0,960,540],fill=(0,0,0,120))
txt(d,480,84,"SEU TIME VENCEU!",40,(250,204,21,255))
txt(d,480,118,"2 VS 2 · DUPLA · DARKNESS → MUSHI",21,(255,255,255,255))
for i,idx in enumerate([0,4]):
 x=480+(i-0.5)*260;paste(im,spr(idx,"idle",218),x,438);d=ImageDraw.Draw(im,"RGBA")
 txt(d,x,464,["DARKNESS","MUSHI"][i],19,(250,204,21,255))
caixa(d,[280,478,680,528],(109,40,217,255),(250,204,21,255),3,16);txt(d,480,503,"REVANCHE",29,(255,255,255,255))
caixa(d,[32,478,244,528],(20,10,38,230),(139,92,246,255),3,12);txt(d,138,503,"TROCAR TIMES",22,(255,255,255,255))
caixa(d,[716,478,928,528],(20,10,38,230),(139,92,246,255),3,12);txt(d,822,503,"MENU",28,(255,255,255,255))
im.convert("RGB").save(f"{REN}/48-vitoria-dupla.png")
print("renders 43-48")
