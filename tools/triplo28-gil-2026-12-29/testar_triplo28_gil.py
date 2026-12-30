#!/usr/bin/env python3
"""Teste host triplo28 Gil 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("gl28_{p}"')==1,f"gl28_{p} 1x no clip")
 params=quadro_params(f"gl28_{p}")
 ok(params is not None and "hit" not in params,f"gl28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida/vizinho")
ok("TRIPLO28_GIL_2026_12_29" in KT and '"0.580.0"' in KT,"versao 0.580.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 643" in g and 'versionName = "0.580.0"' in g,"gradle 643")
m=re.search(r"private fun fatorPoseGl2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl28 24 entradas")
ok("fatorPoseRf2820261229(pose) ?:\n        fatorPoseGl2820261229(pose) ?:\n        1f" in KT,"fatorPoseGl28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_GIL\b",KT))==2,"preload triplo28 gil")
ok("POSES_PRELOAD_TRIPLO27_GIL +\n                        POSES_PRELOAD_TRIPLO28_GIL\n" in KT,"preload gl28 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl28_*.png")))==24,"gil 24 gl28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl28_*.png")),"sombra sem duplicar gl28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 133" in wf and "esperado: 12211" in wf and "Gil 946 PNGs" in wf,"workflow 133/12211 gil 946")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==133 and total==12211,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.555.0"' in c3 and "FR_XG19_23 5401" in c3 and "EXTRA_EQ[5096]" in c3 and "extraGil19=carregarAtlas(extra_gil19_t3x," in c3 and "atlasResidente[10]&&!extraGil19" in c3,"3ds 0.555.0 atlas extra_gil19 dono 10")
ok("frame<5378?9:10" in c3 and "frame<5378?extraRafael20:extraGil19" in c3 and "frame<5378?frame-5330:frame-5378" in c3,"cadeias dono/atlas/indice gil19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.443.0"' in cr and "#define NPOSE 4782" in cr and "#define TEX_MAX 5393" in cr and cr.count("POSE_XGL28_")>=24,"r36s 2.443.0 POSE_XGL28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
