#!/usr/bin/env python3
"""Teste host triplo27 Mushi 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("mu27_{p}"')==1,f"mu27_{p} 1x no clip")
 params=quadro_params(f"mu27_{p}")
 ok(params is not None and "hit" not in params,f"mu27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_MUSHI_2026_12_29" in KT and '"0.566.0"' in KT,"versao 0.566.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 629" in g and 'versionName = "0.566.0"' in g,"gradle 629")
m=re.search(r"private fun fatorPoseMu2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu27 24 entradas")
ok("fatorPoseP2720261229(pose) ?:\n        fatorPoseMu2720261229(pose) ?:\n        1f" in KT,"fatorPoseMu27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_MUSHI\b",KT))==2,"preload triplo27 mushi")
ok("POSES_PRELOAD_TRIPLO25_MUSHI +\n                        POSES_PRELOAD_TRIPLO27_MUSHI +\n" in KT,"preload mu27 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu27_*.png")))==24,"mushi 24 mu27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu27_*.png")),"sombra sem duplicar mu27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 127" in wf and "esperado: 11875" in wf and "Mushi 1134 PNGs" in wf,"workflow 127/11875 mushi 1134")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==127 and total==11875,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.541.0"' in c3 and "FR_XMU18_23 5065" in c3 and "EXTRA_EQ[4760]" in c3 and "extraMushi18=carregarAtlas(extra_mushi18_t3x," in c3 and "atlasResidente[4]&&!extraMushi18" in c3,"3ds 0.541.0 atlas extra_mushi18 dono 4")
ok("frame<5042?3:4" in c3 and "frame<5042?extraPiu19:extraMushi18" in c3 and "frame<5042?frame-5018:frame-5042" in c3,"cadeias dono/atlas/indice mushi18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.429.0"' in cr and "#define NPOSE 4446" in cr and "#define TEX_MAX 5033" in cr and cr.count("POSE_XMU27_")>=24,"r36s 2.429.0 POSE_XMU27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
