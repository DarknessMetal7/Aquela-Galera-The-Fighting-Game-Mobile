from PIL import Image
import os, shutil, json
base=os.path.expanduser('~/workspace/jogo-luta-3ds')
cruas=os.path.join(base,'opcoes/batuta-video-2026-12-25/poses-cruas')
dest=os.path.join(base,'mobile/app/src/main/assets/sprites/rodolpho/skin1')
backup=os.path.join(base,'mobile/tools/batuta-video-2026-12-25/backup-antes')
os.makedirs(backup,exist_ok=True)
names=['v_idle','v_andar','v_andar2','v_correr','v_pular','v_pular2','v_agachar','v_defender','v_soco_prep','v_soco','v_ombrada','v_chute_prep','v_chute','v_especial_prep','v_especial','v_super_prep','v_super','v_apanhar','v_cair','v_levantar','v_taunt','v_vitoria','v_entrada']
s=440/587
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
# v_idle2 DESENHADO (2026-12-25, idle2-nova/; pose antiga rejeitada: cabelo longo errado)
# crua gerada 1280x1920 em poses-cruas/v_idle2.png; escala propria p/ 287x430 (fator 0.9773, respiro abaixo do v_idle 440)
_im=Image.open(os.path.join(cruas,'v_idle2.png')).convert('RGBA').resize((287,430),Image.LANCZOS)
imgs['v_idle2']=_im; _im.save(os.path.join(dest,'v_idle2.png'))
pairs=[('v_idle','v_idle2'),('v_andar','v_andar2'),('v_correr','v_pular'),('v_pular','v_pular2'),
('v_idle2','v_agachar'),('v_idle','v_defender'),('v_soco_prep','v_soco'),('v_idle','v_soco'),
('v_chute_prep','v_chute'),('v_especial_prep','v_especial'),('v_super_prep','v_super'),
('v_apanhar','v_idle'),('v_cair','v_levantar'),('v_levantar','v_idle'),('v_entrada','v_idle'),
('v_taunt','v_idle'),('v_vitoria','v_idle'),('v_andar','v_correr'),('v_agachar','v_defender'),
('v_idle','v_ombrada'),('v_soco','v_ombrada'),('v_correr','v_ombrada')]
derived={}  # v_idle2 agora desenhado, nao derivado
for a,b in pairs:
    key=a[2:]+'_'+b[2:]
    for t,tag in [(1/3,'33'),(2/3,'67')]:
        n=f'v_b_{key}{tag}'; im=blend(a,b,t); imgs[n]=im; im.save(os.path.join(dest,n+'.png')); derived[n]=(a,b,t)
print('novas desenhadas aproveitadas',len(names),'derivadas blend',len(derived),'(inclui v_idle2)')
for n in names+['v_idle2']: print(n,imgs[n].size,round(imgs[n].height/440,3))
for old,new in [('idle','v_idle'),('idle2','v_idle2'),('idle3','v_idle')]:
    src=os.path.join(dest,old+'.png')
    if not os.path.exists(os.path.join(backup,old+'.png')): shutil.copy(src,os.path.join(backup,old+'.png'))
    im=imgs[new]; canvas=Image.new('RGBA',(im.width,440),(0,0,0,0))
    canvas.paste(im,(0,440-im.height),im); canvas.save(src)
json.dump({n:{'w':imgs[n].width,'h':imgs[n].height,'fator':round(imgs[n].height/440,4)} for n in imgs},
          open(os.path.join(base,'mobile/tools/batuta-video-2026-12-25/sprites-v.json'),'w'),indent=1)
json.dump({k:list(v) for k,v in derived.items()},open(os.path.join(base,'mobile/tools/batuta-video-2026-12-25/derivadas.json'),'w'),indent=1)
