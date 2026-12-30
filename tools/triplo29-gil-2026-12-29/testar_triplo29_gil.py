#!/usr/bin/env python3
"""Teste host triplo29 Gil 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("gl29_{p}"')==1,f"gl29_{p} 1x no clip")
 params=quadro_params(f"gl29_{p}")
 ok(params is not None and "hit" not in params,f"gl29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_GIL_2026_12_29" in KT and '"0.591.0"' in KT,"versao 0.591.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 654" in g and 'versionName = "0.591.0"' in g,"gradle 654")
m=re.search(r"private fun fatorPoseGl2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl29 24 entradas")
ok("fatorPoseRf2920261229(pose) ?:\n        fatorPoseGl2920261229(pose) ?:\n        1f" in KT,"fatorPoseGl29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO29_GIL\b",KT))==2,"preload triplo29 gil")
ok("POSES_PRELOAD_TRIPLO28_GIL +\n                        POSES_PRELOAD_TRIPLO29_GIL\n" in KT,"preload gl29 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl29_*.png")))==24,"gil 24 gl29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl29_*.png")),"copia sem duplicar gl29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 135" in wf and "esperado: 12475" in wf and "Gil 970 PNGs" in wf,"workflow 135/12475 gil 970")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==135 and total==12475,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.566.0"' in c3 and "FR_XG20_23 5665" in c3 and "EXTRA_EQ[5360]" in c3 and "extraGil20=carregarAtlas(extra_gil20_t3x," in c3 and "atlasResidente[10]&&!extraGil20" in c3,"3ds 0.566.0 atlas extra_gil20 dono 10")
ok("frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:frame<5570?3:frame<5594?4:frame<5618?6:frame<5642?9:10" in c3 and "frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:frame<5570?extraPiu21:frame<5594?extraMushi20:frame<5618?extraSombra22:frame<5642?extraRafael21:extraGil20" in c3 and "frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame<5570?frame-5546:frame<5594?frame-5570:frame<5618?frame-5594:frame<5642?frame-5618:frame-5642" in c3,"cadeias dono/atlas/indice gil20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.454.0"' in cr and "#define NPOSE 5046" in cr and "#define TEX_MAX 5681" in cr and cr.count("POSE_XGL29_")>=24,"r36s 2.454.0 POSE_XGL29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
