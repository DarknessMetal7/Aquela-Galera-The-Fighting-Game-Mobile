import os, sys, hashlib
sys.path.insert(0,'/tmp')
from editar_darkness2 import edit
DIRS={'levantar':(-0.6,-0.3),'tonto':(-1,0.2),'bloquear':(0.6,0.1),'agachar':(0.5,0.2),
'andar':(-1,0.05),'correr':(-1,-0.05),'pular':(-0.6,0.4),'hit':(-1,-0.2),'cair':(-0.8,0.3),
'dash':(-1,-0.1),'esquiva':(-0.9,0.2),'virar':(0.7,0.05),'idle':(-0.5,0.1),'soco':(-0.8,0),
'chute':(-0.8,0.1),'especial':(-0.7,-0.1),'taunt':(0.4,-0.2),'vitoria':(0.3,-0.3)}
def dire(name):
    for k,v in DIRS.items():
        if name.startswith(k): return v
    return (-0.8,0.1)
def run(paths, seed0):
    for i,p in enumerate(paths):
        name=os.path.basename(p)[:-4]
        before=hashlib.md5(open(p,'rb').read()).hexdigest()
        im=edit(p,dire(name.replace('darkness_','')),seed=seed0+i*3,
                strength=1.45 if name=='levantar' else 1.0)
        im.save(p,optimize=True)
        after=hashlib.md5(open(p,'rb').read()).hexdigest()
        print(name, im.size, 'mudou' if before!=after else 'IGUAL')
M=os.path.expanduser('~/workspace/jogo-luta-3ds/mobile/app/src/main/assets/sprites/guigo/skin1')
mobile=['levantar','tonto2','bloquear3','agachar3','andar3','andar5','andar6','correr6','pular6','hit6','cair5','dash4','esquiva4','virar2']
print('== Mobile'); run([f'{M}/{n}.png' for n in mobile],100)
R=os.path.expanduser('~/workspace/r36s-ports/aquela-galera/gamedata/sprites/guigo/skin1')
r36s=sorted(f for f in os.listdir(R) if '15.png' in f or '25.png' in f)
print('== R36S'); run([f'{R}/{n}' for n in r36s],300)
G=os.path.expanduser('~/workspace/jogo-luta-3ds/3ds/gfx')
print('== 3DS'); run([f'{G}/darkness_f{i}.png' for i in range(159,169)],500)
