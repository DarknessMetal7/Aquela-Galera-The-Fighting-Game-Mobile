from PIL import Image
import numpy as np, os, json
from scipy import ndimage
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
folhas=[('folha1-idle-andar-correr-pular.webp',
  ['j2_idle','j2_idle2','j2_andar','j2_andar2','j2_correr','j2_pular']),
 ('folha2-pular-agachar-defender-soco-palma.webp',
  ['j2_pular2','j2_agachar','j2_defender','j2_soco_prep','j2_soco','j2_palma']),
 ('folha3-chute-especial-super.webp',
  ['j2_chute_prep','j2_chute','j2_especial_prep','j2_especial','j2_super_prep','j2_super']),
 ('folha4-apanhar-cair-levantar-taunt-vitoria-entrada.webp',
  ['j2_apanhar','j2_cair','j2_levantar','j2_taunt','j2_vitoria','j2_entrada'])]
out=os.path.join(base,'opcoes/jao-video-2026-12-25/poses-cruas'); os.makedirs(out,exist_ok=True)
poses={}
for fn,names in folhas:
    im=Image.open(os.path.join(base,'opcoes/jao-video-2026-12-25/folhas',fn)).convert('RGB')
    a=np.asarray(im).astype(int)
    m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    bg=np.median(np.concatenate([a[:20,:20].reshape(-1,3),a[:20,-20:].reshape(-1,3),
        a[-20:,:20].reshape(-1,3),a[-20:,-20:].reshape(-1,3)]),axis=0)
    d=np.abs(a-bg).sum(axis=2)
    alpha=np.clip((d-25)*255//60,0,255).astype(np.uint8)
    rgb=a.copy(); spill=np.clip(m-40,0,None)
    rgb[:,:,0]=np.clip(rgb[:,:,0]-spill//2,0,255); rgb[:,:,2]=np.clip(rgb[:,:,2]-spill//3,0,255)
    rgba=np.dstack([rgb.astype(np.uint8),alpha])
    mask=alpha>150
    lab,n=ndimage.label(mask); objs=ndimage.find_objects(lab)
    comps=[]
    for i,sl in enumerate(objs,1):
        area=int((lab[sl]==i).sum())
        if area>300: comps.append({'sl':sl,'area':area,'id':i,'cx':(sl[1].start+sl[1].stop)/2})
    # onda do super vem separada do corpo (40k): mains = 6 maiores
    cand=sorted([c for c in comps if c['area']>20000],key=lambda c:-c['area'])
    mains=sorted(cand[:6],key=lambda c:c['cx'])
    smalls=[c for c in comps if c not in mains]
    print(fn,'mains',len(mains),[c['area'] for c in mains],'smalls',[c['area'] for c in smalls])
    assert len(mains)==6,(fn,len(mains))
    for c in smalls:
        if c['area']<500: continue  # respingo solto, nao e arco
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
