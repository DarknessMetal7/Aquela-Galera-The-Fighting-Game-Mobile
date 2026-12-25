from PIL import Image
import os, re, shutil, json
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/darkness-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/guigo/skin1')
backup=os.path.join(base,'mobile/tools/darkness-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['w_idle','w_idle2','w_andar','w_andar2','w_correr','w_pular','w_pular2','w_agachar','w_defender','w_garra_prep','w_garra','w_soco','w_chute_prep','w_chute','w_especial_prep','w_especial','w_super_prep','w_super','w_apanhar','w_cair','w_levantar','w_taunt','w_vitoria','w_entrada']
s=440/627
imgs={}
for n in names:
    im=Image.open(os.path.join(cruas,n+'.png')).convert('RGBA')
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    imgs[n]=im; im.save(os.path.join(dest,n+'.png'))
# derived blends (NOT drawn poses)
pairs=[('w_idle','w_idle2'),('w_andar','w_andar2'),('w_correr','w_pular'),('w_pular','w_pular2'),
('w_idle2','w_agachar'),('w_idle','w_defender'),('w_garra_prep','w_garra'),('w_idle','w_soco'),
('w_chute_prep','w_chute'),('w_especial_prep','w_especial'),('w_super_prep','w_super'),
('w_apanhar','w_idle'),('w_cair','w_levantar'),('w_levantar','w_idle'),('w_entrada','w_idle'),
('w_taunt','w_idle'),('w_vitoria','w_idle'),('w_andar','w_correr'),('w_agachar','w_defender')]
def blend(a,b,t):
    A,B=imgs[a],imgs[b]; W=max(A.width,B.width); H=max(A.height,B.height)
    ca=Image.new('RGBA',(W,H),(0,0,0,0)); cb=Image.new('RGBA',(W,H),(0,0,0,0))
    ca.paste(A,((W-A.width)//2,H-A.height),A); cb.paste(B,((W-B.width)//2,H-B.height),B)
    return Image.blend(ca,cb,t)
derived={}
for a,b in pairs:
    key=a[2:]+'_'+b[2:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'w_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
print('novas desenhadas',len(names),'derivadas blend',len(derived))
for n in names+list(derived): print(n,imgs[n].size,round(imgs[n].height/440,3))
# idle trio for selection grid/portrait (fator 1, canvas 440 bottom aligned)
for old,new in [('idle','w_idle'),('idle2','w_idle2'),('idle3','w_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/darkness-video-2026-12-25/sprites-w.json'),'w'),indent=1)
