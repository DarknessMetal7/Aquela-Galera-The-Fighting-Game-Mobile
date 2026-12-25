from PIL import Image
import numpy as np, os, json
from scipy import ndimage
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
folhas=[
 ('media-generation-create-a-professional-hand-dra-0-bc333544-7cdc-42b9-8147-0a257f00d8eb.webp',
  ['w_idle','w_idle2','w_andar','w_andar2','w_correr','w_pular']),
 ('media-generation-create-a-professional-hand-dra-0-b8c555fc-7044-4374-a150-3a1c476f6f22.webp',
  ['w_pular2','w_agachar','w_defender','w_garra_prep','w_garra','w_soco']),
 ('media-generation-create-a-professional-hand-dra-0-d8a989b1-49f3-4f4d-b012-acd24808228e.webp',
  ['w_chute_prep','w_chute','w_especial_prep','w_especial','w_super_prep','w_super']),
 ('media-generation-create-a-professional-hand-dra-0-f9bcfea9-8cca-4175-9d3b-8736f5ef8137.webp',
  ['w_apanhar','w_cair','w_levantar','w_taunt','w_vitoria','w_entrada']),
]
out=os.path.join(base,'opcoes/darkness-video-2026-12-25/poses-cruas'); os.makedirs(out,exist_ok=True)
poses={}
for fn,names in folhas:
    im=Image.open(os.path.join(base,'opcoes/darkness-video-2026-12-25/folhas',fn)).convert('RGB')
    a=np.asarray(im).astype(int)
    m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    cand=m>(165 if 'b8c555' in fn else 185)
    lab0,n0=ndimage.label(cand)
    border=set(np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]])))-{0}
    bg=np.isin(lab0,list(border))
    alpha=np.where(bg,0,255).astype(np.uint8)
    # feather only the 1px rim against background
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
    mains=sorted([c for c in comps if c['area']>40000],key=lambda c:c['cx'])
    smalls=[c for c in comps if c['area']<=40000]
    # split merged pair (garra+soco) at narrowest bridge column
    if len(mains)==5:
        big=max(mains,key=lambda c:c['sl'][1].stop-c['sl'][1].start)
        sl=big['sl']; sub=(lab[sl]==big['id'])
        col=sub.sum(axis=0); w=len(col)
        lo,hi=int(w*0.45),int(w*0.75)
        cut=lo+int(np.argmin(col[lo:hi]))
        print('split',fn[-12:],'largura',w,'corte em',cut,'ponte px',col[cut])
        left={'sl':(sl[0],slice(sl[1].start,sl[1].start+cut)),'area':big['area']//2,'id':big['id'],'cx':sl[1].start+cut/2,'x1':sl[1].start+cut}
        right={'sl':(sl[0],slice(sl[1].start+cut,sl[1].stop)),'area':big['area']//2,'id':big['id'],'cx':sl[1].start+cut+(w-cut)/2,'x0':sl[1].start+cut}
        mains=sorted([c for c in mains if c is not big]+[left,right],key=lambda c:c['cx'])
    assert len(mains)==6,(fn,len(mains))
    for c in smalls:  # sparkles join nearest pose
        near=min(mains,key=lambda k:abs(k['cx']-c['cx']))
        if abs(near['cx']-c['cx'])<430: near.setdefault('extra',[]).append(c)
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
