#!/usr/bin/env python3
"""Teste host triplo30 Mushi 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("mu30_{p}"')==1,f"mu30_{p} 1x no clip")
 params=quadro_params(f"mu30_{p}")
 ok(params is not None and "hit" not in params,f"mu30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_MUSHI_2026_12_29" in KT and '"0.599.0"' in KT,"versao 0.599.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 662" in g and 'versionName = "0.599.0"' in g,"gradle 662")
m=re.search(r"private fun fatorPoseMu3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu30 24 entradas")
ok("fatorPoseP3020261229(pose) ?:\n        fatorPoseMu3020261229(pose) ?:\n        1f" in KT,"fatorPoseMu30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_MUSHI\b",KT))==2,"preload triplo30 mushi")
ok("POSES_PRELOAD_TRIPLO29_MUSHI +\n                        POSES_PRELOAD_TRIPLO30_MUSHI +\n" in KT,"preload mu30 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu30_*.png")))==24,"mushi 24 mu30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu30_*.png")),"sombra sem duplicar mu30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12667" in wf and "Mushi 1206 PNGs" in wf,"workflow 136/12667 mushi 1206")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12667,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.574.0"' in c3 and "FR_XMU21_23 5857" in c3 and "EXTRA_EQ[5552]" in c3 and "extraMushi21=carregarAtlas(extra_mushi21_t3x," in c3 and "atlasResidente[4]&&!extraMushi21" in c3,"3ds 0.574.0 atlas extra_mushi21 dono 4")
ok("frame<5834?3:4" in c3 and "frame<5834?extraPiu22:extraMushi21" in c3 and "frame<5834?frame-5810:frame-5834" in c3,"cadeias dono/atlas/indice mushi21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.462.0"' in cr and "#define NPOSE 5238" in cr and "#define TEX_MAX 5897" in cr and cr.count("POSE_XMU30_")>=24,"r36s 2.462.0 POSE_XMU30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
