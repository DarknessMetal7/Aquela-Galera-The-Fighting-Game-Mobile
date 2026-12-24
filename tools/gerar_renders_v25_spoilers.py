#!/usr/bin/env python3
"""Spoilers NOVOS 0.24.0 (espelho do motor, assets reais, nao captura):
cenas nunca mostradas - menu, selecao Mushi x Alex, Piu x Nuscas,
Darkness x Alex impacto, elenco dos seis, treino Mushi x Batuta."""
from PIL import Image, ImageDraw
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gerar_renders_v24 import fonte, fundo, sombra, hud, chama, A, CHAO, ALTURA, RAIZ

ESC = {'guigo':1.02,'rodolpho':1.20,'nuscas':1.0,'piu':0.88,'mushi':1.06,'alex':1.04}
NOME = {'guigo':'DARKNESS','rodolpho':'BATUTA','nuscas':'NUSCAS','piu':'PIU','mushi':'MUSHI','alex':'ALEX'}

def spr(ch, pose, skin=1, fator=1.0, flip=False):
    im = Image.open(f'{A}/sprites/{ch}/skin{skin}/{pose}.png').convert('RGBA')
    h = round(ALTURA * ESC[ch] * fator)
    im = im.resize((round(im.width*h/im.height), h), Image.LANCZOS)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def por(im, ch, pose, cx, skin=1, fator=1.0, flip=False, dy=0):
    s = spr(ch, pose, skin, fator, flip)
    im.alpha_composite(s, (cx - s.width//2, CHAO - s.height + dy))
    return s

def fundo_cen(nome, veil=0.30):
    im = Image.open(f'{A}/cenarios/{nome}.png').convert('RGB').resize((960,540), Image.LANCZOS)
    im = Image.blend(im, Image.new('RGB',(960,540),(8,4,18)), veil).convert('RGBA')
    d = ImageDraw.Draw(im,'RGBA')
    d.rectangle([0,CHAO,960,540], fill=(18,10,30,235))
    d.line([0,CHAO,960,CHAO], fill=(168,85,247), width=3)
    return im

def faisca(d, x, y, r=46):
    for a in range(0,360,30):
        rad = math.radians(a); r2 = r if a%60==0 else r*0.55
        d.line([x,y,x+r2*math.cos(rad),y+r2*math.sin(rad)], fill=(250,204,21,255), width=5)
    d.ellipse([x-16,y-16,x+16,y+16], fill=(255,255,255,255))
    d.ellipse([x-26,y-26,x+26,y+26], outline=(248,113,113,255), width=4)

def rodape(d, txt):
    d.text((24,512), txt, font=fonte(16), fill=(220,200,255))

out = os.path.join(RAIZ,'renders')

# 78 menu principal novo: logo opcao 1 + opcoes + Piu/Nuscas nas laterais
im = fundo_cen('bar',0.45); d = ImageDraw.Draw(im,'RGBA')
sombra(d,150); sombra(d,815)
por(im,'piu','taunt',150,fator=0.82); por(im,'nuscas','idle',815,fator=0.82,flip=True)
logo = Image.open(f'{A}/logo.png').convert('RGBA')
logo = logo.resize((560, round(560*logo.height/logo.width)), Image.LANCZOS)
im.alpha_composite(logo,(200,8))
ops = ['ARCADE','VS','TREINO','PONTUAÇÕES','OPÇÕES','CRÉDITOS']
for i,op in enumerate(ops):
    y = 258 + i*42; sel = i==0
    d.polygon([(330,y),(640,y),(620,y+34),(310,y+34)],
              fill=(124,58,237,235) if sel else (16,8,32,220),
              outline=(250,204,21) if sel else (168,85,247), width=2)
    d.text((475,y+17), op, font=fonte(24), fill=(255,255,255), anchor='mm')
rodape(d,'ESPELHO 0.24.0 - menu principal (logo opcao 1)')
im.convert('RGB').save(f'{out}/78-menu-principal-novo.png')

# 79 selecao nova: Mushi skin2 x Alex skin3 frente a frente
im = fundo_cen('bar',0.55); d = ImageDraw.Draw(im,'RGBA')
d.text((480,36),'ESCOLHA SEU LUTADOR',font=fonte(34),fill=(255,255,255),anchor='mm')
sombra(d,265); sombra(d,700)
por(im,'mushi','idle',265,skin=2); por(im,'alex','idle',700,skin=1,flip=True)
for cx,nm,cs in [(265,'MUSHI SALES MUSHIMBA','COSTUME 02/05'),(700,'ALEX FREIRE','COSTUME 01/05')]:
    d.rectangle([cx-180,428,cx+180,472],fill=(10,5,22,225),outline=(168,85,247),width=2)
    d.text((cx,442),nm,font=fonte(19),fill=(255,255,255),anchor='mm')
    d.text((cx,462),cs,font=fonte(15),fill=(250,204,21),anchor='mm')
d.polygon([(420,478),(540,478),(528,512),(432,512)],fill=(185,28,28,255),outline=(250,204,21),width=2)
d.text((480,495),'LUTAR',font=fonte(24),fill=(255,255,255),anchor='mm')
im.convert('RGB').save(f'{out}/79-selecao-mushi-alex.png')

# 80 luta nova: Piu chute no Nuscas bloqueando, Usina
im = fundo(); d = ImageDraw.Draw(im,'RGBA')
sombra(d,330); sombra(d,640)
por(im,'piu','chute',330); por(im,'nuscas','bloquear',640,flip=True)
faisca(d,448,232,40)
d.text((120,120),'2 HITS',font=fonte(36),fill=(250,204,21))
hud(d,'PIU','NUSCAS'); rodape(d,'ESPELHO 0.24.0 - Piu x Nuscas, Usina do Metal')
im.convert('RGB').save(f'{out}/80-luta-piu-nuscas.png')

# 81 luta nova: Darkness soco, Alex tomando hit, impacto no contato
im = fundo(); d = ImageDraw.Draw(im,'RGBA')
sombra(d,320); sombra(d,592)
por(im,'guigo','soco',320); por(im,'alex','hit',592,flip=True)
faisca(d,508,205,50)
d.text((110,115),'3 HITS',font=fonte(38),fill=(250,204,21))
hud(d,'DARKNESS','ALEX'); rodape(d,'ESPELHO 0.24.0 - Darkness x Alex, impacto no contato')
im.convert('RGB').save(f'{out}/81-luta-darkness-alex-impacto.png')

# 82 elenco dos seis lado a lado, alturas reais (Batuta mais alto)
im = fundo_cen('bar',0.5); d = ImageDraw.Draw(im,'RGBA')
d.text((480,34),'AQUELA GALERA',font=fonte(38),fill=(255,255,255),anchor='mm')
ordem = ['piu','nuscas','guigo','rodolpho','mushi','alex']
for i,ch in enumerate(ordem):
    cx = 95 + i*154
    sombra(d,cx); por(im,ch,'idle',cx,fator=0.80,flip=(i>=3))
    d.text((cx,492),NOME[ch],font=fonte(17),fill=(255,255,255),anchor='mm')
im.convert('RGB').save(f'{out}/82-elenco-seis-palco.png')

# 83 treino: Mushi especial x Batuta bloqueando
im = fundo_cen('treino',0.15); d = ImageDraw.Draw(im,'RGBA')
sombra(d,300); sombra(d,662)
por(im,'mushi','especial',300); por(im,'rodolpho','bloquear',662,flip=True)
faisca(d,552,228,44)
hud(d,'MUSHI','BATUTA'); rodape(d,'ESPELHO 0.24.0 - treino, Mushi x Batuta')
im.convert('RGB').save(f'{out}/83-treino-mushi-batuta.png')
print('renders 78-83 ok')
