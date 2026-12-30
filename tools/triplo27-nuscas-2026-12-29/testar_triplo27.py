#!/usr/bin/env python3
"""Teste host triplo27 Nuscas 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("n27_{p}"')==1,f"n27_{p} 1x no clip")
 params=quadro_params(f"n27_{p}")
 ok(params is not None and "hit" not in params,f"n27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_NUSCAS_2026_12_29" in KT and '"0.563.0"' in KT,"versao 0.563.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 626" in g and 'versionName = "0.563.0"' in g,"gradle 626")
m=re.search(r"private fun fatorPoseN2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN27 24 entradas")
ok("fatorPoseBt2720261229(pose) ?:\n        fatorPoseN2720261229(pose) ?:\n        1f" in KT,"fatorPoseN27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_NUSCAS\b",KT))==2,"preload triplo27 nuscas")
ok("POSES_PRELOAD_TRIPLO26_NUSCAS +\n                        POSES_PRELOAD_TRIPLO27_NUSCAS +\n" in KT,"preload n27 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n27_*.png")))==24,"nuscas 24 n27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n27_*.png")),"sombra sem duplicar n27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11803" in wf and "Nuscas 1158 PNGs" in wf,"workflow 126/11803 nuscas 1158")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11803,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.538.0"' in c3 and "FR_XN19_23 4993" in c3 and "EXTRA_EQ[4688]" in c3 and "extraNuscas19=carregarAtlas(extra_nuscas19_t3x," in c3 and "atlasResidente[2]&&!extraNuscas19" in c3,"3ds 0.538.0 atlas extra_nuscas19 dono 2")
ok("frame<4970?1:2" in c3 and "frame<4970?extraBatuta20:extraNuscas19" in c3 and "frame<4970?frame-4946:frame-4970" in c3,"cadeias dono/atlas/indice nuscas19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.426.0"' in cr and "#define NPOSE 4374" in cr and "#define TEX_MAX 4961" in cr and cr.count("POSE_XN27_")>=24,"r36s 2.426.0 POSE_XN27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
