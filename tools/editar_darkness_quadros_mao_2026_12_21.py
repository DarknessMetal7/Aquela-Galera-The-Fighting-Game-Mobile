#!/usr/bin/env python3
"""Edicao a mao pixel a pixel (sem IA nova) dos intermediarios
derivados/repetidos do Darkness: cachos redesenhados dentro
da massa do cabelao roxo (fios de luz ondulados recortados
pela mascara do cabelo), mechas soltas onduladas na silhueta
e dobras redesenhadas no casaco (recortadas pela mascara do
tecido escuro). Rosto/bigode/cavanhaque/olhos com lapis e
maos em garra nao sao tocados; canvas e pose preservados."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def wavy(p0, dire, length, amp, waves, droop=0.25, n=40):
    dx,dy=dire; L=math.hypot(dx,dy); dx,dy=dx/L,dy/L; px,py=-dy,dx
    pts=[]
    for i in range(n):
        t=i/(n-1)
        off=math.sin(t*waves*2*math.pi)*amp*t
        pts.append((p0[0]+dx*length*t+px*off,
                    p0[1]+dy*length*t+py*off+droop*length*t*t))
    return pts

def tapered(d, pts, width, col):
    for i in range(len(pts)-1):
        t=i/(len(pts)-1); w=max(1.0,width*(1-t*0.75))
        d.line([pts[i],pts[i+1]],fill=col,width=int(round(w)))

def masks(a):
    r,g,b,al=[a[...,i].astype(int) for i in range(4)]
    hair=(al>180)&(b>55)&(b>=r-5)&(r>g+12)&(b>g+25)
    lum=a[...,:3].astype(int).mean(axis=2)
    coat=(al>180)&(lum<58)&(~hair)
    h=al.shape[0]; coat[:int(h*0.38),:]=False
    return hair,coat

def edit(path, dire, seed, strength=1.0):
    im=Image.open(path).convert('RGBA'); a=np.asarray(im)
    H,W=im.height,im.width; s=H/440.0
    hair,coat=masks(a)
    cols=a[hair][:,:3] if hair.sum()>50 else np.array([[92,45,120]])
    med=np.median(cols,axis=0)
    hi=tuple(min(255,int(c*1.7)+35) for c in med)+(255,)
    mid=tuple(min(255,int(c*1.25)+15) for c in med)+(255,)
    dark=tuple(max(0,int(c*0.45)) for c in med)+(255,)
    rng=np.random.default_rng(seed)
    over=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(over)
    ys,xs=np.where(hair)
    if len(xs)>50:
        # cachos internos: curvas onduladas descendo pela massa
        for k in range(13):
            x=float(rng.uniform(np.percentile(xs,8),np.percentile(xs,88)))
            col=ys[xs==int(x)] if (xs==int(x)).any() else ys
            y=float(np.percentile(col,12))
            ln=float(rng.uniform(70,150))*s*strength
            pts=wavy((x,y),(dire[0]*0.35,1),ln,7*s,2.2,droop=0.05)
            tapered(d,pts,max(2.0,6.4*s),dark if k%3==0 else hi)
            pts2=[(x+3*s,y) for x,y in pts]
            tapered(d,pts2,max(1.2,2.2*s),mid)
    # recorta cachos internos a mascara do cabelo (dilatada 2px)
    hm=Image.fromarray((hair*255).astype('uint8')).filter(ImageFilter.MaxFilter(5))
    oa=np.asarray(over).copy(); oa[...,3]=(oa[...,3].astype(int)*np.asarray(hm)//255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    # dobras do casaco recortadas ao tecido escuro
    over=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(over)
    ys2,xs2=np.where(coat)
    if len(xs2)>200:
        for k in range(10):
            x=float(rng.uniform(np.percentile(xs2,6),np.percentile(xs2,80)))
            col=ys2[xs2==int(x)] if (xs2==int(x)).any() else ys2
            y=float(np.percentile(col,15))
            ln=float(rng.uniform(35,80))*s*strength
            pts=wavy((x,y),(dire[0]*0.5,1),ln,5*s,1.6,droop=0.04)
            tapered(d,pts,max(1.4,3.2*s),(56,52,70,255) if k%2 else (5,4,9,255))
    cm=Image.fromarray((coat*255).astype('uint8')).filter(ImageFilter.MaxFilter(3))
    oa=np.asarray(over).copy(); oa[...,3]=(oa[...,3].astype(int)*np.asarray(cm)//255).astype('uint8')
    im.alpha_composite(Image.fromarray(oa))
    return im

if __name__=='__main__':
    jobs=[('levantar',(-0.7,-0.2)),('tonto2',(-1,0.15)),('andar6',(-1,0.05)),('dash4',(-1,-0.1))]
    M=os.path.expanduser('~/workspace/jogo-luta-3ds/mobile/app/src/main/assets/sprites/guigo/skin1')
    tiles=[]
    for i,(name,dire) in enumerate(jobs):
        tiles+=[(name+' antes',Image.open(f'{M}/{name}.png').convert('RGBA')),
                (name+' depois',edit(f'{M}/{name}.png',dire,seed=10+i))]
    R=os.path.expanduser('~/workspace/r36s-ports/aquela-galera/gamedata/sprites/guigo/skin1/idle15.png')
    tiles+=[('r36s idle15 antes',Image.open(R).convert('RGBA')),('r36s idle15 depois',edit(R,(-0.8,0.15),seed=31))]
    G=os.path.expanduser('~/workspace/jogo-luta-3ds/3ds/gfx/darkness_f159.png')
    tiles+=[('3ds f159 antes',Image.open(G).convert('RGBA')),('3ds f159 depois',edit(G,(-1,0.05),seed=41))]
    cw,ch,cols=300,340,4
    sheet=Image.new('RGBA',(cols*cw,2*ch),(42,42,52,255)); dd=ImageDraw.Draw(sheet)
    for i,(label,im) in enumerate(tiles):
        t=im.copy(); t.thumbnail((cw-12,ch-36)); x,y=(i%cols)*cw,(i//cols)*ch
        sheet.alpha_composite(t,(x+6,y+30)); dd.text((x+6,y+8),label,fill=(255,255,0,255))
    sheet.convert('RGB').save('/tmp/proto-darkness.jpg',quality=88); print('ok')
