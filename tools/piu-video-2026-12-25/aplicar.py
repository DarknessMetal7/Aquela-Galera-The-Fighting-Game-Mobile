from PIL import Image
import os, shutil, json
import numpy as np
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/piu-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/piu/skin1')
backup=os.path.join(base,'mobile/tools/piu-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['p_idle','p_idle2','p_andar','p_andar2','p_correr','p_pular','p_pular2','p_agachar','p_defender','p_soco_prep','p_soco','p_aponta','p_chute_prep','p_chute','p_especial_prep','p_especial','p_super_prep','p_super','p_apanhar','p_cair','p_levantar','p_taunt','p_vitoria','p_entrada']
s=440/701  # idle cru 701 -> canvas 440, mesma proporcao Darkness
# personagem veio menor nas folhas 2/3/4 que na folha1 (aponta em pe 625,
# chute_prep 581, taunt 661 contra idle 701); escala uniforme por folha
# corrige a proporcao entre folhas sem deformar pose nenhuma.
escala_folha={}
for i,n in enumerate(names):
    folha=i//6
    escala_folha[n]=s*[1.0,1.08,1.15,1.04][folha]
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
pairs=[('p_idle','p_idle2'),('p_andar','p_andar2'),('p_correr','p_pular'),('p_pular','p_pular2'),
('p_idle2','p_agachar'),('p_idle','p_defender'),('p_soco_prep','p_soco'),('p_idle','p_soco'),
('p_chute_prep','p_chute'),('p_especial_prep','p_especial'),('p_super_prep','p_super'),
('p_apanhar','p_idle'),('p_cair','p_levantar'),('p_levantar','p_idle'),('p_entrada','p_idle'),
('p_taunt','p_idle'),('p_vitoria','p_idle'),('p_andar','p_correr'),('p_agachar','p_defender'),
('p_idle','p_aponta'),('p_soco','p_aponta'),('p_aponta','p_taunt'),('p_aponta','p_vitoria'),
('p_idle2','p_entrada')]
derived={}
for a,b in pairs:
    key=a[2:]+'_'+b[2:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'p_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
# despill final pos-resize: franja magenta do LANCZOS some; notas do golpe
# voltam de roxo pra azul-branco (R do brilho azul reduzido, roupa/pele intactas)
for n in list(imgs):
    a=np.asarray(imgs[n]).astype(int); m=np.minimum(a[:,:,0],a[:,:,2])-a[:,:,1]
    spill=np.clip(m-25,0,None)
    a[:,:,0]=np.clip(a[:,:,0]-spill,0,255); a[:,:,2]=np.clip(a[:,:,2]-spill,0,255)
    a[:,:,3]=np.minimum(a[:,:,3],np.clip((90-m)*255//50,0,255))
    nota=(a[:,:,2]>180)&(a[:,:,2]-a[:,:,1]>35)&(a[:,:,0]>=a[:,:,1]-5)&(a[:,:,3]>40)
    a[:,:,0]=np.where(nota,(a[:,:,1]*3)//4,a[:,:,0])
    imgs[n]=Image.fromarray(a.astype('uint8'),'RGBA'); imgs[n].save(os.path.join(dest,n+'.png'))
print('novas desenhadas aproveitadas',len(names),'derivadas blend',len(derived))
for n in names: print(n,imgs[n].size,round(imgs[n].height/440,3))
for old,new in [('idle','p_idle'),('idle2','p_idle2'),('idle3','p_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
# p_aponta/p_soco antigos sobrescritos pelas poses novas: backup deles tambem
# (feito antes da primeira aplicacao; aqui so registra se ainda nao existe)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/piu-video-2026-12-25/sprites-p.json'),'w'),indent=1)
json.dump({k:list(v) for k,v in derived.items()},open(os.path.join(base,'mobile/tools/piu-video-2026-12-25/derivadas.json'),'w'),indent=1)
# contato das 24 poses aplicadas
cols,cell=6,300
sheet=Image.new('RGBA',(cols*cell,4*cell),(40,40,50,255))
for i,n in enumerate(names):
    im=imgs[n].copy(); im.thumbnail((cell-10,cell-10))
    sheet.paste(im,((i%cols)*cell+(cell-im.width)//2,(i//cols)*cell+cell-im.height-5),im)
sheet.convert('RGB').save(os.path.join(base,'opcoes/piu-video-2026-12-25/contato-24-poses.png'))
