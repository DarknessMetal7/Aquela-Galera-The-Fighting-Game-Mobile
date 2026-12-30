#!/usr/bin/env python3
"""Teste host historia PV hpv_* nas tres (2026-12-26)."""
import hashlib, json, re, zipfile
from pathlib import Path
from PIL import Image
RAIZ=Path.home()/"workspace"; MOB=RAIZ/"jogo-luta-3ds/mobile"; DS=RAIZ/"jogo-luta-3ds/3ds"; R36=RAIZ/"r36s-ports/aquela-galera"
POSES="chega_passo olha_lua bracos_cruzados ajeita_corrente mao_chamando vira_guarda aponta_rival chama_mao cabeca_baixa_respira palma_peito olhar_lateral guarda_rival cruzado_respiro respira_fundo palma_levantada passo_frente guarda_baixa ajeita_camiseta recua_susto avanca_palma comemora_bracos_altos alivio_maos_joelhos acena_turma riso_final".split()
falhas=[]
def chk(c,m):
 print(("OK  " if c else "FALHA ")+m)
 if not c: falhas.append(m)
kt=(MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
c3=(DS/"source/main.c").read_text(); cr=(R36/"src/main.c").read_text()
chk('"0.282.0"' in kt,"mobile 0.282.0"); chk("versionCode = 345" in (MOB/"app/build.gradle.kts").read_text(),"code345")
chk('"0.258.0"' in c3,"3ds 0.258.0"); chk('"2.159.0"' in cr,"r36s 2.159.0")
raf=MOB/"app/src/main/assets/sprites/pv/skin1"
for pose in POSES:
 im=Image.open(raf/f"hpv_{pose}.png").convert("RGBA"); bb=im.getchannel("A").getbbox()
 chk(im.height==520 and bb[3]>=512,f"hpv_{pose} canvas520 pes-base {im.size}")
chk(len(list(raf.glob("*.png")))==394,"pv 394 sprites")
chk(len({hashlib.md5((raf/f"hpv_{p}.png").read_bytes()).hexdigest() for p in POSES})==24,"24 hpv_* distintas")
m=re.search(r"CLIP_HISTORIA_PV.*?listOf\((.*?)\), loop = false\)",kt,re.S)
q=re.findall(r'QuadroAnim\("(hpv_[a-z_]+)", 15\)',m.group(1)) if m else []
chk(q==[f"hpv_{p}" for p in POSES],f"clip mobile 24 ordem ({len(q)})")
chk('"PV" -> CLIP_HISTORIA_PV' in kt,"clipCena pv")
chk("idx == 9 || idx == 10 || idx == 11" in kt and "lider == 9 || lider == 10 || lider == 11" in kt and "prox == 9 || prox == 10 || prox == 11" in kt and "endingIdx == 9 || endingIdx == 10 || endingIdx == 11" in kt,"inicio/interludio/final pv mobile")
chk("fatorPoseHPV20261226(pose)" in kt and "POSES_PRELOAD_HISTORIA_PV" in kt,"fator/preload hpv_*")
zips=sorted((MOB/"tools").glob("sprites-*-parte*.zip")); total=0; conteudo={}
for z in zips:
 with zipfile.ZipFile(z) as zz:
  total+=len(zz.namelist())
  for n in zz.namelist(): conteudo[n]=hashlib.md5(zz.read(n)).hexdigest()
chk(len(zips)==64 and total==6115,f"zips mobile 64/{total}")
chk(all(conteudo.get(f"sprites/pv/skin1/hpv_{p}.png")==hashlib.md5((raf/f"hpv_{p}.png").read_bytes()).hexdigest() for p in POSES),"hpv_* zips byte a byte")
wf=(MOB/".github/workflows/build.yml").read_text(); chk("6115" in wf and "-ne 64" in wf and "PV 394 PNGs" in wf,"workflow 64/6115/394")
man3=json.loads((DS/"tools/historia-pv-paridade-2026-12-26.json").read_text()); chk(man3["total"]==24,"manifesto 3ds 24")
for reg in man3["slots"].values():
 chk(hashlib.md5((DS/"gfx"/reg["arquivo"]).read_bytes()).hexdigest()==reg["depois"],f"3ds slot {reg['slot']}")
m3=re.search(r"CLIP_CENA_HISTORIA_PV\[24\]=\{(.*?)\};",c3,re.S); toks=re.findall(r"CQ\((FR_[A-Z0-9_]+),15,",m3.group(1)) if m3 else []
chk(len(toks)==24,f"clip 3ds 24 tokens ({len(toks)})")
chk("tipo==CENA_HISTORIA&&quem==11" in c3 and "quem==6||quem==7||quem==9||quem==10||quem==11" in c3 and "prox==9||prox==10||prox==11" in c3,"wiring 3ds")
rem=(DS/"tools/remontar_gfx.py").read_text(); dados=(DS/"gfx.zip").read_bytes()
chk(hashlib.sha256(dados).hexdigest() in rem and str(len(dados)) in rem,"gfx.zip pino")
with zipfile.ZipFile(DS/"gfx.zip") as zz: chk(len(zz.namelist())==1962 and zz.testzip() is None,"gfx.zip 1962 integro")
manr=json.loads((R36/"tools/historia-pv-paridade-2026-12-26.json").read_text()); chk(manr["total"]==24,"manifesto r36s 24")
dst=R36/"gamedata/sprites/paulo-vitor-pv/skin1"
for reg in manr["slots"].values():
 chk(hashlib.md5((dst/reg["arquivo"]).read_bytes()).hexdigest()==reg["depois"],f"r36s slot {reg['slot']}")
chk(len(list(dst.glob("*.png")))==187,"pv r36s 187 png")
mr=re.search(r"CENA_HISTORIA_PV\[24\]=\{(.*?)\};",cr,re.S); toksr=re.findall(r"POSE_[A-Z0-9_]+",mr.group(1)) if mr else []
chk(len(toksr)==24,f"clip r36s 24 tokens ({len(toksr)})")
chk("proxBase==5||proxBase==6||proxBase==8||proxBase==9||proxBase==10" in cr and "ch==10?CENA_HISTORIA_PV" in cr and "chBase==8||chBase==9||chBase==10" in cr and "cena>=21&&cena<=42" in cr and "cena>=41?10" in cr,"wiring r36s cenas41/42")
bloco=re.search(r"LARG_POSE_LARGA\[\]\[3\] = \{(.*?)\};",cr,re.S).group(1)
chk(len(re.findall(r"\{\d+,\d+,\d+\}",bloco))==250,"LARG 250")
partes=sorted((R36/"tools").glob("sprites-paulo-vitor-pv-parte*.zip"))
chk(sum(len(zipfile.ZipFile(z).namelist()) for z in partes)==187,"zips r36s pv 187")
chk("idx == 6 && !sombraLiberado()" in kt,"trava sombra mobile intacta")
print(f"\n{'FALHAS: '+str(falhas) if falhas else 'TUDO OK'}")
raise SystemExit(1 if falhas else 0)
