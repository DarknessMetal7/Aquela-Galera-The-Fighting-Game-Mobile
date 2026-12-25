from PIL import Image
import numpy as np, os, json
from scipy import ndimage
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
folhas=[
 ('media-generation-create-a-professional-hand-dra-0-c21f3885-5206-42df-ad69-2859ccc4d80c.webp',
  ['v_idle',None,'v_andar','v_andar2','v_correr','v_pular']),
 ('media-generation-create-a-professional-hand-dra-0-c4ba54cb-e302-4a05-9fca-5c6b483bc44e.webp',
  ['v_pular2','v_agachar','v_defender','v_soco_prep','v_soco','v_ombrada']),
 ('media-generation-create-a-professional-hand-dra-0-c45ad669-3dc6-419f-b26a-614181b35565.webp',
  ['v_chute_prep','v_chute','v_especial_prep','v_especial','v_super_prep','v_super']),
 ('media-generation-create-a-professional-hand-dra-0-62a18f8e-42d9-4089-b9ed-ddc086a29682.webp',
  ['v_apanhar','v_cair','v_levantar','v_taunt','v_vitoria','v_entrada']),
]
out=os.path.join(base,'opcoes/batuta-video-2026-12-25/poses-cruas'); os.makedirs(out,exist_ok=True)
poses={}
for fn,names in folhas:
    im=Image.open(os.path.join(base,'opcoes/batuta-video-2026-12-25/folhas',fn)).convert('RGB')
    a=np.asarray(im).astype(int)
    m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    cand=m>165
    lab0,n0=ndimage.label(cand)
    border=set(np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]])))-{0}
    bg=np.isin(lab0,list(border))
    alpha=np.where(bg,0,255).astype(np.uint8)
    rim=ndimage.binary_dilation(bg)&~bg
    alpha[rim]=np.clip((215-m[rim])*255//60,40,255).astype(np.uint8)
    rgb=a.copy(); spill=np.clip(m-40,0,None)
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
    print(fn[-12:],'mains',len(mains),[c['area'] for c in mains])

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
        if abs(near['cx']-c['cx'])<430: near.setdefault('extra',[]).append(c)
    for name,c in zip(names,mains):
        if name is None: print('REJEITADA cabelo errado'); continue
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
