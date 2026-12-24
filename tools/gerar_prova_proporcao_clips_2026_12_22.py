#!/usr/bin/env python3
"""Prova local (nao e captura de aparelho): renderiza os clips REAIS
do MainActivity.kt (poses/ticks/dy/rot/escX/escY) dos 12, escala
uniforme 0.167.0, mesma altura desenhada do Darkness, correndo/
pulando/lutando. Grade 4x3 com linha-guia na altura do idle."""
import re, os, subprocess, math
from PIL import Image, ImageDraw, ImageFont
KT = open("app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read()
clips = {}
for m in re.finditer(r'val (CLIP_[A-Z0-9_]+) by lazy \{ ClipAnim\("([^"]+)"', KT):
    start = m.end(); d = 1; i = start
    while d > 0:
        d += (KT[i] == '(') - (KT[i] == ')'); i += 1
    qs = []
    for pose, ticks, resto in re.findall(r'QuadroAnim\("([^"]+)",\s*(\d+)([^)]*)\)', KT[start:i]):
        def val(k, pad=0.0):
            mm = re.search(rf"\b{k} = (-?[\d.]+)f", resto)
            return float(mm.group(1)) if mm else pad
        qs.append(dict(pose=pose, ticks=int(ticks), dx=val("dx"), dy=val("dy"),
                       rot=val("rot"), escX=val("escX", 1.0), escY=val("escY", 1.0)))
    clips[m.group(1)] = qs

CHARS = [("DARKNESS","guigo"),("BATUTA","rodolpho"),("NUSCAS","nuscas"),("PIU","piu"),
         ("MUSHI","mushi"),("ALEX","alex"),("SOMBRA","sombra"),("JOAO*","joao"),
         ("JONATHAN*","jonathan"),("RAFAEL*","rafael"),("GIL*","gil"),("PV*","pv")]
SOLO = {"DARKNESS":("CLIP_GARRA_DESCENDENTE","CLIP_GARRA_LARGO","CLIP_GARRA_REKKA1"),
        "BATUTA":("CLIP_BATUTA_SOCO_PESADO","CLIP_BATUTA_CHUTE_PESADO","CLIP_BATUTA_PUNHO_SISMICO"),
        "NUSCAS":("CLIP_NUSCAS_SOCO_GIRATORIO","CLIP_NUSCAS_CHUTE_RODADO","CLIP_NUSCAS_GIRO_TROCA_LADO"),
        "PIU":("CLIP_PIU_SOCO_ESFORCADO","CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_ESFORCADO"),
        "MUSHI":("CLIP_MUSHI_PALMA_JUDO","CLIP_MUSHI_CHUTE_JUDO","CLIP_MUSHI_PROJECAO"),
        "ALEX":("CLIP_ALEX_SOCO_PRECISO","CLIP_ALEX_CHUTE_BAIXO","CLIP_ALEX_AVANCO_BAIXO")}
SIG = {"joao":"js_placa","jonathan":"jc_abraco","rafael":"rn_fala","gil":"gm_ritmo","pv":"pv_acelerado"}
FATOR = {"idle":1,"idle2":1,"idle3":1,"andar":1,"correr":.959,"pular":.939,"soco":.92,
         "chute":.96,"especial":.97,"taunt":.98,"vitoria":1,"bloquear":1.016,"agachar":.875}
def fator(pose):
    base = re.sub(r'v(15|25)$','',pose); base = re.sub(r'^[a-z]_','',base)
    base = re.sub(r'\d+$','',base) if base not in FATOR else base
    return FATOR.get(base, FATOR.get(re.sub(r'\d+$','',base), 1.0))
def clip_de(nome, pasta, acao):
    base = {"correr":"CLIP_CORRER","pular":"CLIP_PULAR","soco":"CLIP_SOCO","chute":"CLIP_CHUTE",
            "especial":"CLIP_ESPECIAL","idle":"CLIP_IDLE","taunt":"CLIP_TAUNT"}[acao]
    if nome in SOLO and acao in ("soco","chute","especial"):
        return clips[SOLO[nome][("soco","chute","especial").index(acao)]]
    if f"{base}_{nome}" in clips: return clips[f"{base}_{nome}"]
    return clips[base]

W,H,FPS = 1280,720,30
S = 0.52            # escala da prova sobre a altura do jogo (355px idle)
ALT = 348*1.02*S    # 184.6px pra TODOS
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_cache={}
def sprite(pasta, pose, escX, escY):
    key=(pasta,pose,round(escX,3),round(escY,3))
    if key in _cache: return _cache[key]
    im=Image.open(f"app/src/main/assets/sprites/{pasta}/skin1/{pose}.png").convert("RGBA")
    alt=max(1,int(ALT*fator(pose)*escY)); larg=max(1,int(ALT*fator(pose)*im.width/im.height*escX))
    im=im.resize((larg,alt),Image.LANCZOS); _cache[key]=im; return im

FASES=[("CORRENDO","correr",3.0),("PULANDO","pular",3.0),("SOCO","soco",3.0),
       ("CHUTE","chute",3.0),("ESPECIAL","especial",3.0),("IDLE / TAUNT","idle",3.0)]
def frame(t):
    img=Image.new("RGB",(W,H),(10,8,28)); d=ImageDraw.Draw(img,"RGBA")
    acc=0; fase=FASES[-1]; ft=0
    for nome_f,acao,dur in FASES:
        if t < acc+dur: fase=(nome_f,acao,dur); ft=t-acc; break
        acc+=dur
    d.text((24,12),f"Aquela Galera Mobile 0.167.0 - prova local dos clips reais (nao e aparelho) - {fase[0]}",
           font=ImageFont.truetype(FB,24),fill=(255,214,64))
    d.text((24,44),"escala uniforme, mesma altura do Darkness (linha amarela = topo do idle)  * arte provisoria",
           font=ImageFont.truetype(FB,17),fill=(216,200,255))
    cw,ch=320,208; y0=76
    for idx,(nome,pasta) in enumerate(CHARS):
        cx0=(idx%4)*cw; cy0=y0+(idx//4)*ch
        d.rounded_rectangle([cx0+6,cy0+4,cx0+cw-6,cy0+ch-6],12,outline=(139,92,246),width=2)
        d.text((cx0+14,cy0+10),nome,font=ImageFont.truetype(FB,19),fill=(255,255,255))
        base=cy0+ch-18; centro=cx0+cw//2
        d.line([(cx0+12,base-ALT),(cx0+cw-12,base-ALT)],fill=(255,214,64,160),width=1)
        d.line([(cx0+12,base),(cx0+cw-12,base)],fill=(120,110,180),width=2)
        acao=fase[1]
        if acao=="idle" and idx%2: acao="taunt"
        qs=clip_de(nome.rstrip("*"),pasta,acao)
        total=sum(q["ticks"] for q in qs)
        tick=int(ft*60)%total; q=qs[0]
        for qq in qs:
            if tick<qq["ticks"]: q=qq; break
            tick-=qq["ticks"]
        pose=q["pose"]
        if acao=="especial" and pasta in SIG and pose in ("especial","especial2"):
            pose=SIG[pasta]
        im=sprite(pasta,pose,q["escX"],q["escY"])
        if abs(q["rot"])>0.5: im=im.rotate(-q["rot"],expand=True,resample=Image.BILINEAR)
        dx=q["dx"]*S; dy=q["dy"]*S
        if fase[1]=="correr": dx+=math.sin(ft*2.2+idx)*46
        if fase[1]=="pular": dy-=abs(math.sin(ft*2.6+idx*0.7))*52
        x=int(centro-im.width/2+dx); y=int(base-im.height+dy)
        if im.width < cw-16: x=max(cx0+8,min(x,cx0+cw-8-im.width))
        # recorta na celula (especial largo dos novos nao invade o vizinho)
        cel=Image.new("RGBA",(cw,ch),(0,0,0,0))
        cel.alpha_composite(im,(x-cx0,y-cy0))
        img.paste(cel,(cx0,cy0),cel)
    return img

os.makedirs("capturas-reais",exist_ok=True)
frame(1.5).save("capturas-reais/2026-12-22-proporcao-uniforme-correndo.png")
frame(7.5).save("capturas-reais/2026-12-22-proporcao-uniforme-lutando.png")
frame(16.5).save("capturas-reais/2026-12-22-proporcao-uniforme-idle.png")
out="capturas-reais/2026-12-22-proporcao-uniforme-todos-correndo-pulando-lutando.mp4"
proc=subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),
    "-i","-","-c:v","libx264","-profile:v","main","-pix_fmt","yuv420p","-crf","21","-preset","medium",
    "-movflags","+faststart",out],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
for i in range(int(FPS*18)):
    proc.stdin.write(frame(i/FPS).tobytes())
proc.stdin.close(); proc.wait()
print("OK",out,os.path.getsize(out))
