#!/usr/bin/env python3
"""Teste host triplo29 Mushi 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("mu29_{p}"')==1,f"mu29_{p} 1x no clip")
 params=quadro_params(f"mu29_{p}")
 ok(params is not None and "hit" not in params,f"mu29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_MUSHI_2026_12_29" in KT and '"0.588.0"' in KT,"versao 0.588.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 651" in g and 'versionName = "0.588.0"' in g,"gradle 651")
m=re.search(r"private fun fatorPoseMu2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu29 24 entradas")
ok("fatorPoseP2920261229(pose) ?:\n        fatorPoseMu2920261229(pose) ?:\n        1f" in KT,"fatorPoseMu29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO29_MUSHI\b",KT))==2,"preload triplo29 mushi")
ok("POSES_PRELOAD_TRIPLO28_MUSHI +\n                        POSES_PRELOAD_TRIPLO29_MUSHI +\n" in KT,"preload mu29 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu29_*.png")))==24,"mushi 24 mu29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu29_*.png")),"sombra sem duplicar mu29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 134" in wf and "esperado: 12403" in wf and "Mushi 1182 PNGs" in wf,"workflow 134/12403 mushi 1182")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==134 and total==12403,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.563.0"' in c3 and "FR_XMU20_23 5593" in c3 and "EXTRA_EQ[5288]" in c3 and "extraMushi20=carregarAtlas(extra_mushi20_t3x," in c3 and "atlasResidente[4]&&!extraMushi20" in c3,"3ds 0.563.0 atlas extra_mushi20 dono 4")
ok("frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:frame<5570?3:4" in c3 and "frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:frame<5570?extraPiu21:extraMushi20" in c3 and "frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame<5570?frame-5546:frame-5570" in c3,"cadeias dono/atlas/indice mushi20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.451.0"' in cr and "#define NPOSE 4974" in cr and "#define TEX_MAX 5609" in cr and cr.count("POSE_XMU29_")>=24,"r36s 2.451.0 POSE_XMU29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
