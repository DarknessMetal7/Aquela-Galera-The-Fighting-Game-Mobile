from PIL import Image
import numpy as np, os, json
from scipy import ndimage
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
folhas=[('folha1-idle-andar-correr-pular.webp',
  ['a_idle','a_idle2','a_andar','a_andar2','a_correr','a_pular']),
 ('folha2-pular-agachar-defender-soco-corte.webp',
  ['a_pular2','a_agachar','a_defender','a_soco_prep','a_soco','a_corte_costas']),
 ('folha3-chute-especial-super.webp',
  ['a_chute_prep','a_chute','a_especial_prep','a_especial','a_super_prep','a_super']),
 ('folha4-apanhar-cair-levantar-taunt-vitoria-entrada.webp',
  ['a_apanhar','a_cair','a_levantar','a_taunt','a_vitoria','a_entrada'])]
out=os.path.join(base,'opcoes/alex-video-2026-12-25/poses-cruas'); os.makedirs(out,exist_ok=True)
poses={}
for fn,names in folhas:
    im=Image.open(os.path.join(base,'opcoes/alex-video-2026-12-25/folhas',fn)).convert('RGB')
    a=np.asarray(im).astype(int)
    m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    cand=m>165
    lab0,n0=ndimage.label(cand)
    border=set(np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]])))-{0}
    bg=cand  # magenta forte em qualquer lugar (bolsos dentro dos arcos de energia)
    # alpha por distancia do magenta: franja rosa do brilho azul some (m>=90), corpo m<40 fica opaco
    alpha=np.clip((90-m)*255//50,0,255).astype(np.uint8)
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
        if abs(near['cx']-c['cx'])<300: near.setdefault('extra',[]).append(c)
    for name,c in zip(names,mains):
        if name is None: continue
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
# limpeza: rastro solto da entrada que caiu na vitoria
p=os.path.join(out,'a_vitoria.png'); im=Image.open(p).convert('RGBA'); a=np.asarray(im).copy()
lab,n=ndimage.label(a[:,:,3]>150)
for i,sl in enumerate(ndimage.find_objects(lab),1):
    if (lab[sl]==i).sum()<3000 and (sl[1].start+sl[1].stop)/2>0.85*im.width: a[lab==i,3]=0
im=Image.fromarray(a,'RGBA'); im=im.crop(im.getchannel('A').getbbox()); im.save(p)
poses['a_vitoria']={'w':im.width,'h':im.height}; print('a_vitoria limpa',im.size)
json.dump(poses,open(os.path.join(out,'poses.json'),'w'),indent=1)
# limpeza: rastro solto do soco que caiu no corte_costas (canto superior esquerdo)
p=os.path.join(out,'a_corte_costas.png'); im=Image.open(p).convert('RGBA'); a=np.asarray(im).copy()
lab,n=ndimage.label(a[:,:,3]>150)
for i,sl in enumerate(ndimage.find_objects(lab),1):
    if (lab[sl]==i).sum()<4000 and sl[1].stop<0.4*im.width and sl[0].start<0.4*im.height: a[lab==i,3]=0
im=Image.fromarray(a,'RGBA'); im=im.crop(im.getchannel('A').getbbox()); im.save(p)
poses['a_corte_costas']={'w':im.width,'h':im.height}; print('a_corte_costas limpa',im.size)
json.dump(poses,open(os.path.join(out,'poses.json'),'w'),indent=1)
