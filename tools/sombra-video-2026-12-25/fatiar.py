from PIL import Image
import numpy as np, os, json
from scipy import ndimage
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
folhas=[('folha1-idle-andar-correr-pular.webp',
  ['s2_idle','s2_idle2','s2_andar','s2_andar2','s2_correr','s2_pular']),
 ('folha2-pular-agachar-defender-garra-soco.webp',
  ['s2_pular2','s2_agachar','s2_defender','s2_garra_prep','s2_garra','s2_soco']),
 ('folha3-chute-especial-super.webp',
  ['s2_chute_prep','s2_chute','s2_especial_prep','s2_especial','s2_super_prep','s2_super']),
 ('folha4-apanhar-cair-levantar-taunt-vitoria-entrada.webp',
  ['s2_apanhar','s2_cair','s2_levantar','s2_taunt','s2_vitoria','s2_entrada'])]
out=os.path.join(base,'opcoes/sombra-video-2026-12-25/poses-cruas'); os.makedirs(out,exist_ok=True)
poses={}
for fn,names in folhas:
    im=Image.open(os.path.join(base,'opcoes/sombra-video-2026-12-25/folhas',fn)).convert('RGB')
    a=np.asarray(im).astype(int)
    # Sombra e roxo: energia violeta (B>>R) nao pode cair na chave
    # magenta (R~=B=255). Alpha por distancia ao magenta puro e
    # despill so no pixel magenta-like (violeta preservado).
    m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    v=a[:,:,2]-a[:,:,0]
    bg=np.median(np.concatenate([a[:20,:20].reshape(-1,3),a[:20,-20:].reshape(-1,3),
        a[-20:,:20].reshape(-1,3),a[-20:,-20:].reshape(-1,3)]),axis=0)
    d=np.abs(a-bg).sum(axis=2)
    alpha=np.clip((d-25)*255//60,0,255).astype(np.uint8)
    rgb=a.copy(); spill=np.where(v<60,np.clip(m-40,0,None),0)
    rgb[:,:,0]=np.clip(rgb[:,:,0]-spill//2,0,255); rgb[:,:,2]=np.clip(rgb[:,:,2]-spill//3,0,255)
    rgba=np.dstack([rgb.astype(np.uint8),alpha])
    mask=alpha>150
    lab,n=ndimage.label(mask); objs=ndimage.find_objects(lab)
    comps=[]
    for i,sl in enumerate(objs,1):
        area=int((lab[sl]==i).sum())
        if area>800: comps.append({'sl':sl,'area':area,'id':i,'cx':(sl[1].start+sl[1].stop)/2})
    mains=sorted([c for c in comps if c['area']>25000],key=lambda c:c['cx'])
    smalls=[c for c in comps if c['area']<=25000]
    print(fn,'mains',len(mains),[c['area'] for c in mains])
    if len(mains)==5:
        big=max(mains,key=lambda c:c['sl'][1].stop-c['sl'][1].start)
        sl=big['sl']; sub=(lab[sl]==big['id'])
        col=sub.sum(axis=0); w=len(col)
        lo,hi=int(w*0.35),int(w*0.65)
        cut=lo+int(np.argmin(col[lo:hi]))
        print('split largura',w,'corte',cut,'ponte',col[cut])
        left={'sl':(sl[0],slice(sl[1].start,sl[1].start+cut)),'area':big['area']//2,'id':big['id'],'cx':sl[1].start+cut/2}
        right={'sl':(sl[0],slice(sl[1].start+cut,sl[1].stop)),'area':big['area']//2,'id':big['id'],'cx':sl[1].start+cut+(w-cut)/2}
        mains=sorted([c for c in mains if c is not big]+[left,right],key=lambda c:c['cx'])
    assert len(mains)==6,(fn,len(mains))
    for c in smalls:
        near=min(mains,key=lambda k:abs(k['cx']-c['cx']))
        if abs(near['cx']-c['cx'])<300: near.setdefault('extra',[]).append(c)
    for name,c in zip(names,mains):
        parts=[c]+c.get('extra',[])
        y0=min(p['sl'][0].start for p in parts); y1=max(p['sl'][0].stop for p in parts)
        x0=min(p['sl'][1].start for p in parts); x1=max(p['sl'][1].stop for p in parts)
        crop=rgba[y0:y1,x0:x1].copy(); keep=np.zeros(crop.shape[:2],bool)
        for p in parts:
            sub=(lab[p['sl']]==p['id'])
            keep[p['sl'][0].start-y0:p['sl'][0].stop-y0, p['sl'][1].start-x0:p['sl'][1].stop-x0]|=sub
        crop[~keep,3]=0
        img=Image.fromarray(crop,'RGBA'); bb=img.getchannel('A').getbbox(); img=img.crop(bb)
        img.save(os.path.join(out,name+'.png'))
        poses[name]={'w':img.width,'h':img.height}
        print(name,img.size)
json.dump(poses,open(os.path.join(out,'poses.json'),'w'),indent=1)
