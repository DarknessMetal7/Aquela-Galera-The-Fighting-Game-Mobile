#!/usr/bin/env python3
"""Teste host triplo28 Mushi 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("p28_{p}"')==1,f"mu28_{p} 1x no clip")
 params=quadro_params(f"p28_{p}")
 ok(params is not None and "hit" not in params,f"mu28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO28_MUSHI_2026_12_29" in KT and '"0.577.0"' in KT,"versao 0.577.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 640" in g and 'versionName = "0.577.0"' in g,"gradle 640")
m=re.search(r"private fun fatorPoseMu2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu28 24 entradas")
ok("fatorPoseP2820261229(pose) ?:\n        fatorPoseMu2820261229(pose) ?:\n        1f" in KT,"fatorPoseMu28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_MUSHI\b",KT))==2,"preload triplo28 mushi")
ok("POSES_PRELOAD_TRIPLO27_MUSHI +\n                        POSES_PRELOAD_TRIPLO28_MUSHI +\n" in KT,"preload mu28 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu28_*.png")))==24,"mushi 24 mu28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu28_*.png")),"sombra sem duplicar mu28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 132" in wf and "esperado: 12139" in wf and "Mushi 1158 PNGs" in wf,"workflow 132/12139 mushi 1158")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==132 and total==12139,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.552.0"' in c3 and "FR_XMU19_23 5329" in c3 and "EXTRA_EQ[5024]" in c3 and "extraMushi19=carregarAtlas(extra_mushi19_t3x," in c3 and "atlasResidente[4]&&!extraMushi19" in c3,"3ds 0.552.0 atlas extra_mushi19 dono 4")
ok("frame<5306?3:4" in c3 and "frame<5306?extraPiu20:extraMushi19" in c3 and "frame<5306?frame-5282:frame-5306" in c3,"cadeias dono/atlas/indice mushi19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.440.0"' in cr and "#define NPOSE 4710" in cr and "#define TEX_MAX 5321" in cr and cr.count("POSE_XMU28_")>=24,"r36s 2.440.0 POSE_XMU28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
