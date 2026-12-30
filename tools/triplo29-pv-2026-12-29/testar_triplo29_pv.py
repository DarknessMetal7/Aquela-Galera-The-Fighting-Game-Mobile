#!/usr/bin/env python3
"""Teste host triplo29 PV 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("pv29_{p}"')==1,f"pv29_{p} 1x no clip")
 params=quadro_params(f"pv29_{p}")
 ok(params is not None and "hit" not in params,f"pv29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_PV_2026_12_29" in KT and '"0.593.0"' in KT,"versao 0.593.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 656" in g and 'versionName = "0.593.0"' in g,"gradle 656")
m=re.search(r"private fun fatorPosePv2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv29 24 entradas")
ok("fatorPoseJ2920261229(pose) ?:\n        fatorPosePv2920261229(pose) ?:\n        1f" in KT,"fatorPosePv29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO29_PV\b",KT))==2,"preload triplo29 pv")
ok("POSES_PRELOAD_TRIPLO28_PV +\n                        POSES_PRELOAD_TRIPLO29_PV +\n" in KT,"preload pv29 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv29_*.png")))==24,"pv 24 pv29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv29_*.png")),"copia sem duplicar pv29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 135" in wf and "esperado: 12523" in wf and "PV 970 PNGs" in wf,"workflow 135/12523 pv 970")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==135 and total==12523,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.568.0"' in c3 and "FR_XPV20_23 5713" in c3 and "EXTRA_EQ[5408]" in c3 and "extraPv20=carregarAtlas(extra_pv20_t3x," in c3 and "atlasResidente[11]&&!extraPv20" in c3,"3ds 0.568.0 atlas extra_pv20 dono 11")
ok("frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:frame<5570?3:frame<5594?4:frame<5618?6:frame<5642?9:frame<5666?10:frame<5690?7:11" in c3 and "frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:frame<5570?extraPiu21:frame<5594?extraMushi20:frame<5618?extraSombra22:frame<5642?extraRafael21:frame<5666?extraGil20:frame<5690?extraJao21:extraPv20" in c3 and "frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame<5570?frame-5546:frame<5594?frame-5570:frame<5618?frame-5594:frame<5642?frame-5618:frame<5666?frame-5642:frame<5690?frame-5666:frame-5690" in c3,"cadeias dono/atlas/indice pv20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.456.0"' in cr and "#define NPOSE 5094" in cr and "#define TEX_MAX 5729" in cr and cr.count("POSE_XPV29_")>=24,"r36s 2.456.0 POSE_XPV29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
