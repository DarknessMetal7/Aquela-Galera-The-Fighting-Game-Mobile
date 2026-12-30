#!/usr/bin/env python3
"""Teste host triplo28 Piu 2026-12-29 (local, sem subir)."""
import json, re, zipfile
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = (BASE/"mobile/app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text()
falhas=[]
def ok(c,m):
 print(("OK " if c else "FALHA ")+m)
 if not c: falhas.append(m)
man=json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
poses=[i["pose"] for i in man["poses"]]
ok(len(poses)==24,"24 poses")
# balanced parse for hit check
def quadro_params(token):
 m=re.search(r'QuadroAnim\("'+re.escape(token)+r'",\s*\d+',KT)
 if not m: return None
 k=m.end(); d=1
 while d and k<len(KT):
  if KT[k]=='(': d+=1
  elif KT[k]==')': d-=1
  k+=1
 return KT[m.end():k-1]
for p in poses:
 ok(KT.count(f'QuadroAnim("p28_{p}"')==1,f"p28_{p} 1x no clip")
 params=quadro_params(f"p28_{p}")
 ok(params is not None and "hit" not in params,f"p28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO28_PIU_2026_12_29" in KT and '"0.576.0"' in KT,"versao 0.576.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 639" in g and 'versionName = "0.576.0"' in g,"gradle 639")
m=re.search(r"private fun fatorPoseP2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP28 24 entradas")
ok("fatorPoseA2820261229(pose) ?:\n        fatorPoseP2820261229(pose) ?:\n        1f" in KT,"fatorPoseP28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_PIU\b",KT))==2,"preload triplo28 piu")
ok("POSES_PRELOAD_TRIPLO27_PIU +\n                        POSES_PRELOAD_TRIPLO28_PIU +\n" in KT,"preload p28 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p28_*.png")))==24,"piu 24 p28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p28_*.png")),"sombra sem duplicar p28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 132" in wf and "esperado: 12115" in wf and "Piu 1159 PNGs" in wf,"workflow 132/12115 piu 1159")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==132 and total==12115,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.551.0"' in c3 and "FR_XP20_23 5305" in c3 and "EXTRA_EQ[5000]" in c3 and "extraPiu20=carregarAtlas(extra_piu20_t3x," in c3 and "atlasResidente[3]&&!extraPiu20" in c3,"3ds 0.551.0 atlas extra_piu20 dono 3")
ok("frame<5282?5:3" in c3 and "frame<5282?extraAlex21:extraPiu20" in c3 and "frame<5282?frame-5258:frame-5282" in c3,"cadeias dono/atlas/indice piu20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.439.0"' in cr and "#define NPOSE 4686" in cr and "#define TEX_MAX 5297" in cr and cr.count("POSE_XP28_")>=24,"r36s 2.439.0 POSE_XP28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
