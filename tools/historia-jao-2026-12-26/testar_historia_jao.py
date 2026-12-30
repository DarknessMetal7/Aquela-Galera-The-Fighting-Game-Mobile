#!/usr/bin/env python3
"""Teste host historia Jao hj_* nas tres (2026-12-26)."""
import hashlib, json, re, zipfile
from pathlib import Path
from PIL import Image
RAIZ=Path.home()/"workspace"; MOB=RAIZ/"jogo-luta-3ds/mobile"; DS=RAIZ/"jogo-luta-3ds/3ds"; R36=RAIZ/"r36s-ports/aquela-galera"
POSES="chega_passo olha_lua bracos_cruzados ajeita_gorro mao_chamando vira_guarda aponta_rival chama_mao cabeca_baixa_respira palma_peito olhar_lateral guarda_rival cruzado_respiro respira_fundo palma_levantada passo_frente guarda_baixa ajeita_camiseta recua_susto avanca_palma comemora_bracos_altos alivio_maos_joelhos acena_turma riso_final".split()
falhas=[]
def chk(c,m):
 print(("OK  " if c else "FALHA ")+m)
 if not c: falhas.append(m)
kt=(MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
c3=(DS/"source/main.c").read_text(); cr=(R36/"src/main.c").read_text()
chk('"0.281.0"' in kt,"mobile 0.281.0"); chk("versionCode = 344" in (MOB/"app/build.gradle.kts").read_text(),"code344")
chk('"0.257.0"' in c3,"3ds 0.257.0"); chk('"2.158.0"' in cr,"r36s 2.158.0")
raf=MOB/"app/src/main/assets/sprites/joao/skin1"
for pose in POSES:
 im=Image.open(raf/f"hj_{pose}.png").convert("RGBA"); bb=im.getchannel("A").getbbox()
 chk(im.height==520 and bb[3]>=512,f"hj_{pose} canvas520 pes-base {im.size}")
chk(len(list(raf.glob("*.png")))==394,"jao 394 sprites")
chk(len({hashlib.md5((raf/f"hj_{p}.png").read_bytes()).hexdigest() for p in POSES})==24,"24 hj_* distintas")
m=re.search(r"CLIP_HISTORIA_JAO.*?listOf\((.*?)\), loop = false\)",kt,re.S)
q=re.findall(r'QuadroAnim\("(hj_[a-z_]+)", 15\)',m.group(1)) if m else []
chk(q==[f"hj_{p}" for p in POSES],f"clip mobile 24 ordem ({len(q)})")
chk('"JÃO" -> CLIP_HISTORIA_JAO' in kt,"clipCena jao")
chk("idx == 7 || idx == 9 || idx == 10" in kt and "lider == 7 || lider == 9 || lider == 10" in kt and "prox == 7 || prox == 9 || prox == 10" in kt and "endingIdx == 7 || endingIdx == 9 || endingIdx == 10" in kt,"inicio/interludio/final jao mobile")
chk("fatorPoseHJ20261226(pose)" in kt and "POSES_PRELOAD_HISTORIA_JAO" in kt,"fator/preload hj_*")
zips=sorted((MOB/"tools").glob("sprites-*-parte*.zip")); total=0; conteudo={}
for z in zips:
 with zipfile.ZipFile(z) as zz:
  total+=len(zz.namelist())
  for n in zz.namelist(): conteudo[n]=hashlib.md5(zz.read(n)).hexdigest()
chk(len(zips)==63 and total==6091,f"zips mobile 63/{total}")
chk(all(conteudo.get(f"sprites/joao/skin1/hj_{p}.png")==hashlib.md5((raf/f"hj_{p}.png").read_bytes()).hexdigest() for p in POSES),"hj_* zips byte a byte")
wf=(MOB/".github/workflows/build.yml").read_text(); chk("6091" in wf and "-ne 63" in wf and "Jao 394 PNGs" in wf,"workflow 63/6091/394")
man3=json.loads((DS/"tools/historia-jao-paridade-2026-12-26.json").read_text()); chk(man3["total"]==24,"manifesto 3ds 24")
for reg in man3["slots"].values():
 chk(hashlib.md5((DS/"gfx"/reg["arquivo"]).read_bytes()).hexdigest()==reg["depois"],f"3ds slot {reg['slot']}")
m3=re.search(r"CLIP_CENA_HISTORIA_JAO\[24\]=\{(.*?)\};",c3,re.S); toks=re.findall(r"CQ\((FR_[A-Z0-9_]+),15,",m3.group(1)) if m3 else []
chk(len(toks)==24,f"clip 3ds 24 tokens ({len(toks)})")
chk("tipo==CENA_HISTORIA&&quem==7" in c3 and "quem==7||quem==9||quem==10" in c3 and "prox==7||prox==9||prox==10" in c3,"wiring 3ds")
rem=(DS/"tools/remontar_gfx.py").read_text(); dados=(DS/"gfx.zip").read_bytes()
chk(hashlib.sha256(dados).hexdigest() in rem and str(len(dados)) in rem,"gfx.zip pino")
with zipfile.ZipFile(DS/"gfx.zip") as zz: chk(len(zz.namelist())==1962 and zz.testzip() is None,"gfx.zip 1962 integro")
manr=json.loads((R36/"tools/historia-jao-paridade-2026-12-26.json").read_text()); chk(manr["total"]==24,"manifesto r36s 24")
dst=R36/"gamedata/sprites/joao-sequela/skin1"
for reg in manr["slots"].values():
 chk(hashlib.md5((dst/reg["arquivo"]).read_bytes()).hexdigest()==reg["depois"],f"r36s slot {reg['slot']}")
chk(len(list(dst.glob("*.png")))==187,"jao r36s 187 png")
mr=re.search(r"CENA_HISTORIA_JAO\[24\]=\{(.*?)\};",cr,re.S); toksr=re.findall(r"POSE_[A-Z0-9_]+",mr.group(1)) if mr else []
chk(len(toksr)==24,f"clip r36s 24 tokens ({len(toksr)})")
chk("ch==6?CENA_HISTORIA_JAO" in cr and "chBase==6||chBase==8||chBase==9" in cr and "cena>=21&&cena<=40" in cr and "cena>=39?6" in cr,"wiring r36s cenas39/40")
bloco=re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",cr,re.S).group(1)
chk(len(re.findall(r"\{\d+,\d+,\d+\}",bloco))==249,"LARG 249")
partes=sorted((R36/"tools").glob("sprites-joao-sequela-parte*.zip"))
chk(sum(len(zipfile.ZipFile(z).namelist()) for z in partes)==187,"zips r36s jao 187")
chk("idx == 6 && !sombraLiberado()" in kt,"trava sombra mobile intacta")
print(f"\n{'FALHAS: '+str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
