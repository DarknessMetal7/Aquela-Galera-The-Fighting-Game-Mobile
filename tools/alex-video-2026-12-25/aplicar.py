from PIL import Image
import os, shutil, json
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/alex-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/alex/skin1')
backup=os.path.join(base,'mobile/tools/alex-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['a_idle','a_idle2','a_andar','a_andar2','a_correr','a_pular','a_pular2','a_agachar','a_defender','a_soco_prep','a_soco','a_corte_costas','a_chute_prep','a_chute','a_especial_prep','a_especial','a_super_prep','a_super','a_apanhar','a_cair','a_levantar','a_taunt','a_vitoria','a_entrada']
s=440/631  # idle cru 631 -> canvas 440, mesma proporcao Darkness
# folha3 veio com personagem ~15% menor que as outras folhas (especial em pe
# 502px crus contra idle 631); escala uniforme por folha corrige a proporcao
# entre folhas sem deformar pose nenhuma.
escala_folha={n:s for n in names}
for n in names[12:18]: escala_folha[n]=s*1.15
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
pairs=[('a_idle','a_idle2'),('a_andar','a_andar2'),('a_correr','a_pular'),('a_pular','a_pular2'),
('a_idle2','a_agachar'),('a_idle','a_defender'),('a_soco_prep','a_soco'),('a_idle','a_soco'),
('a_chute_prep','a_chute'),('a_especial_prep','a_especial'),('a_super_prep','a_super'),
('a_apanhar','a_idle'),('a_cair','a_levantar'),('a_levantar','a_idle'),('a_entrada','a_idle'),
('a_taunt','a_idle'),('a_vitoria','a_idle'),('a_andar','a_correr'),('a_agachar','a_defender'),
('a_idle','a_corte_costas'),('a_soco','a_corte_costas'),('a_correr','a_corte_costas'),
('a_corte_costas','a_chute'),('a_idle2','a_entrada')]
derived={}
for a,b in pairs:
    key=a[2:]+'_'+b[2:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'a_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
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
for old,new in [('idle','a_idle'),('idle2','a_idle2'),('idle3','a_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/alex-video-2026-12-25/sprites-a.json'),'w'),indent=1)
json.dump({k:list(v) for k,v in derived.items()},open(os.path.join(base,'mobile/tools/alex-video-2026-12-25/derivadas.json'),'w'),indent=1)
# contato das 24 poses aplicadas
cols,cell=6,300
sheet=Image.new('RGBA',(cols*cell,4*cell),(40,40,50,255))
for i,n in enumerate(names):
    im=imgs[n].copy(); im.thumbnail((cell-10,cell-10))
    sheet.paste(im,((i%cols)*cell+(cell-im.width)//2,(i//cols)*cell+cell-im.height-5),im)
sheet.convert('RGB').save(os.path.join(base,'opcoes/alex-video-2026-12-25/contato-24-poses.png'))
