#!/usr/bin/env python3
"""Render espelho + video de movimento com sprites pixel SNK (128px nativo).
Nao e captura de aparelho: usa os assets reais do jogo, nearest."""
from PIL import Image, ImageDraw, ImageFont
import os, math
A='workspace/jogo-luta-3ds/mobile/app/src/main/assets'
def spr(ch,pose,h=348):
    im=Image.open(f'{A}/sprites/{ch}/skin1/{pose}.png').convert('RGBA')
    return im.resize((round(im.width*h/im.height),h),Image.NEAREST)
def fundo():
    im=Image.open(f'{A}/cenarios/bar.png').convert('RGB').resize((960,540),Image.NEAREST)
    # veu escuro leve atras dos lutadores (sem blur: pixel fica)
    veil=Image.new('RGB',(960,540),(8,4,18))
    return Image.blend(im,veil,0.35).convert('RGBA')
def fonte(s):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        if os.path.exists(p): return ImageFont.truetype(p,s)
    return ImageFont.load_default()
def hud(d,hp1=0.72,hp2=0.55):
    d.rectangle([24,18,424,40],fill=(40,8,18),outline=(250,204,21),width=2)
    d.rectangle([24,18,24+400*hp1,40],fill=(60,220,60))
    d.rectangle([536,18,936,40],fill=(40,8,18),outline=(250,204,21),width=2)
    d.rectangle([936-400*hp2,18,936,40],fill=(60,220,60))
    d.rectangle([448,12,512,56],fill=(10,6,20),outline=(250,204,21),width=2)
    d.text((480,34),'87',font=fonte(30),fill=(255,255,255),anchor='mm')
    d.text((24,46),'ALEX',font=fonte(22),fill=(255,255,255))
    d.text((936,46),'MUSHI',font=fonte(22),fill=(255,255,255),anchor='ra')
def impacto(d,x,y,r=34):
    for ang in range(0,360,30):
        L=r if ang%60==0 else r*0.55
        d.line([x,y,x+L*math.cos(math.radians(ang)),y+L*math.sin(math.radians(ang))],fill=(255,240,160),width=5)
    d.ellipse([x-10,y-10,x+10,y+10],fill=(255,255,255))
    d.ellipse([x-r,y-r,x+r,y+r],outline=(255,180,60),width=3)
def cena(p1,p2,x1=300,x2=660,hit=False,label=''):
    im=fundo(); d=ImageDraw.Draw(im,'RGBA')
    d.rectangle([0,474,960,540],fill=(18,10,30,235)); d.line([0,474,960,474],fill=(168,85,247),width=3)
    for cx in (x1,x2): d.ellipse([cx-70,466,cx+70,484],fill=(0,0,0,140))
    a=spr('alex',p1); im.alpha_composite(a,(x1-a.width//2,474-348))
    m=spr('mushi',p2).transpose(Image.FLIP_LEFT_RIGHT); im.alpha_composite(m,(x2-m.width//2,474-348))
    if hit: impacto(d,x1+178,238)
    hud(d)
    if label: d.text((24,512),label,font=fonte(17),fill=(220,200,255))
    return im
if __name__=='__main__':
    cena('soco','hit',x1=340,x2=625,hit=True,label='ESPELHO DO MOTOR - sprite pixel SNK 128px | Mobile 0.23 / 3DS 0.17 / R36S').save('workspace/jogo-luta-3ds/mobile/renders/74-luta-pixel-snk-impacto.png')
    # folha de ciclos andar/correr/idle dos 6
    chs=['guigo','rodolpho','nuscas','piu','mushi','alex']
    sheet=Image.new('RGB',(1500,760),(18,8,36)); d=ImageDraw.Draw(sheet)
    d.text((20,12),'AQUELA GALERA - CICLOS PIXEL SNK (idle/andar/correr)',font=fonte(30),fill=(255,230,140))
    poses=['idle','idle2','idle3','andar','andar2','andar3','correr','correr2','correr3']
    for r,ch in enumerate(chs):
        for c,p in enumerate(poses):
            s=spr(ch,p,h=104); sheet.paste(s,(20+c*163+(150-s.width)//2,60+r*116),s)
        d.text((20,60+r*116),ch.upper(),font=fonte(15),fill=(200,170,255))
    sheet.save('workspace/jogo-luta-3ds/mobile/renders/75-ciclos-pixel-snk.png')
    # video movimento: idle->andar->correr->soco(hit)->chute->especial, timing KOF
    seq=[('idle','idle',False,300,660)]*6+[('idle2','idle2',False,300,660)]*6+[('idle3','idle',False,300,660)]*6
    for i,p in enumerate(['andar','andar2','andar3','andar','andar2','andar3']):
        seq+=[(p,'idle',False,300+i*22,660)]*4
    for i,p in enumerate(['correr','correr2','correr3','correr','correr2','correr3']):
        seq+=[(p,'idle2',False,432+i*18,660)]*3
    seq+=[('soco2','idle',False,540,660)]*3+[('soco','hit',True,548,676)]*5+[('soco','hit2',False,548,690)]*5
    seq+=[('idle','levantar',False,520,680)]*6+[('chute2','idle',False,530,670)]*3+[('chute','hit',True,538,700)]*5
    seq+=[('especial2','idle',False,500,680)]*4+[('especial','hit2',True,520,720)]*6+[('vitoria','cair',False,500,720)]*10
    os.makedirs('/tmp/agframes',exist_ok=True)
    for i,(p1,p2,hit,x1,x2) in enumerate(seq):
        cena(p1,p2,x1,x2,hit).save(f'/tmp/agframes/{i:03d}.png')
    print('frames',len(seq))
