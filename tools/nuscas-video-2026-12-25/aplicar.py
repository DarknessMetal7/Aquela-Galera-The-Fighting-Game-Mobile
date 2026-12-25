from PIL import Image
import os, shutil, json
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/nuscas-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/nuscas/skin1')
backup=os.path.join(base,'mobile/tools/nuscas-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['u_idle','u_idle2','u_andar','u_andar2','u_correr','u_pular','u_pular2','u_agachar','u_defender','u_soco_prep','u_soco','u_giro','u_chute_prep','u_chute','u_especial_prep','u_especial','u_super_prep','u_super','u_apanhar','u_cair','u_levantar','u_taunt','u_vitoria','u_entrada']
s=440/629  # idle cru 629 -> canvas 440, mesma proporcao Darkness
imgs={}
for n in names:
    im=Image.open(os.path.join(cruas,n+'.png')).convert('RGBA')
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    imgs[n]=im; im.save(os.path.join(dest,n+'.png'))
def blend(a,b,t):
    A,B=imgs[a],imgs[b]; W=max(A.width,B.width); H=max(A.height,B.height)
    ca=Image.new('RGBA',(W,H),(0,0,0,0)); cb=Image.new('RGBA',(W,H),(0,0,0,0))
    ca.paste(A,((W-A.width)//2,H-A.height),A); cb.paste(B,((W-B.width)//2,H-B.height),B)
    return Image.blend(ca,cb,t)
pairs=[('u_idle','u_idle2'),('u_andar','u_andar2'),('u_correr','u_pular'),('u_pular','u_pular2'),
('u_idle2','u_agachar'),('u_idle','u_defender'),('u_soco_prep','u_soco'),('u_idle','u_soco'),
('u_chute_prep','u_chute'),('u_especial_prep','u_especial'),('u_super_prep','u_super'),
('u_apanhar','u_idle'),('u_cair','u_levantar'),('u_levantar','u_idle'),('u_entrada','u_idle'),
('u_taunt','u_idle'),('u_vitoria','u_idle'),('u_andar','u_correr'),('u_agachar','u_defender'),
('u_idle','u_giro'),('u_soco','u_giro'),('u_correr','u_giro'),('u_giro','u_chute'),('u_idle','u_giro'),('u_soco','u_giro'),('u_chute','u_giro')]
derived={}  # u_idle2 agora desenhado, nao derivado
for a,b in pairs:
    key=a[2:]+'_'+b[2:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'u_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
# despill final pos-resize: franja magenta do LANCZOS some
import numpy as np
for n in list(imgs):
    a=np.asarray(imgs[n]).astype(int); m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    spill=np.clip(m-25,0,None)
    a[:,:,0]=np.clip(a[:,:,0]-spill,0,255); a[:,:,2]=np.clip(a[:,:,2]-spill,0,255)
    a[:,:,3]=np.minimum(a[:,:,3],np.clip((90-m)*255//50,0,255))
    imgs[n]=Image.fromarray(a.astype('uint8'),'RGBA'); imgs[n].save(os.path.join(dest,n+'.png'))
print('novas desenhadas aproveitadas',len(names),'derivadas blend',len(derived))
for n in names: print(n,imgs[n].size,round(imgs[n].height/440,3))
for old,new in [('idle','u_idle'),('idle2','u_idle2'),('idle3','u_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/nuscas-video-2026-12-25/sprites-u.json'),'w'),indent=1)
json.dump({k:list(v) for k,v in derived.items()},open(os.path.join(base,'mobile/tools/nuscas-video-2026-12-25/derivadas.json'),'w'),indent=1)
