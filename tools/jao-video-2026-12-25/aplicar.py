from PIL import Image
import os, shutil, json
import numpy as np
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/jao-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/joao/skin1')
backup=os.path.join(base,'mobile/tools/jao-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['j2_idle','j2_idle2','j2_andar','j2_andar2','j2_correr','j2_pular','j2_pular2','j2_agachar','j2_defender','j2_soco_prep','j2_soco','j2_palma','j2_chute_prep','j2_chute','j2_especial_prep','j2_especial','j2_super_prep','j2_super','j2_apanhar','j2_cair','j2_levantar','j2_taunt','j2_vitoria','j2_entrada']
s=440/639  # idle cru 639 -> canvas 440, mesma proporcao Darkness
# personagem menor nas folhas 2 (defender 598) e 3 (chute_prep 526),
# folha 4 um pouco maior (taunt 649) contra idle 639; escala uniforme
# por folha corrige a
# proporcao entre folhas sem deformar pose nenhuma.
escala_folha={}
for i,n in enumerate(names):
    folha=i//6
    escala_folha[n]=s*[1.0,1.069,1.215,0.985][folha]
imgs={}
for n in names:
    im=Image.open(os.path.join(cruas,n+'.png')).convert('RGBA')
    k=escala_folha[n]
    im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
    imgs[n]=im; im.save(os.path.join(dest,n+'.png'))
def blend(a,b,t):
    A,B=imgs[a],imgs[b]; W=max(A.width,B.width); H=max(A.height,B.height)
    ca=Image.new('RGBA',(W,H),(0,0,0,0)); cb=Image.new('RGBA',(W,H),(0,0,0,0))
    ca.paste(A,((W-A.width)//2,H-A.height),A); cb.paste(B,((W-B.width)//2,H-B.height),B)
    return Image.blend(ca,cb,t)
pairs=[('j2_idle','j2_idle2'),('j2_andar','j2_andar2'),('j2_correr','j2_pular'),('j2_pular','j2_pular2'),
('j2_idle2','j2_agachar'),('j2_idle','j2_defender'),('j2_soco_prep','j2_soco'),('j2_idle','j2_soco'),
('j2_chute_prep','j2_chute'),('j2_especial_prep','j2_especial'),('j2_super_prep','j2_super'),
('j2_apanhar','j2_idle'),('j2_cair','j2_levantar'),('j2_levantar','j2_idle'),('j2_entrada','j2_idle'),
('j2_taunt','j2_idle'),('j2_vitoria','j2_idle'),('j2_andar','j2_correr'),('j2_agachar','j2_defender'),
('j2_idle','j2_soco_prep'),('j2_soco','j2_palma'),('j2_palma','j2_especial'),
('j2_taunt','j2_vitoria'),('j2_idle2','j2_entrada')]
derived={}
for a,b in pairs:
    key=a[3:]+'_'+b[3:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'j2_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
# despill final pos-resize: franja magenta do LANCZOS some
for n in list(imgs):
    a=np.asarray(imgs[n]).astype(int); m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    spill=np.clip(m-25,0,None)
    a[:,:,0]=np.clip(a[:,:,0]-spill,0,255); a[:,:,2]=np.clip(a[:,:,2]-spill,0,255)
    cap=np.clip((90-m)*255//50,0,255)
    a[:,:,3]=np.minimum(a[:,:,3],cap)
    imgs[n]=Image.fromarray(a.astype('uint8'),'RGBA'); imgs[n].save(os.path.join(dest,n+'.png'))
print('novas desenhadas aproveitadas',len(names),'derivadas blend',len(derived))
for n in names: print(n,imgs[n].size,round(imgs[n].height/440,3))
for old,new in [('idle','j2_idle'),('idle2','j2_idle2'),('idle3','j2_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/jao-video-2026-12-25/sprites-j2.json'),'w'),indent=1)
json.dump({k:list(v) for k,v in derived.items()},open(os.path.join(base,'mobile/tools/jao-video-2026-12-25/derivadas.json'),'w'),indent=1)
cols,cell=6,300
sheet=Image.new('RGBA',(cols*cell,4*cell),(40,40,50,255))
for i,n in enumerate(names):
    im=imgs[n].copy(); im.thumbnail((cell-10,cell-10))
    sheet.paste(im,((i%cols)*cell+(cell-im.width)//2,(i//cols)*cell+cell-im.height-5),im)
sheet.convert('RGB').save(os.path.join(base,'opcoes/jao-video-2026-12-25/contato-24-poses.png'))
