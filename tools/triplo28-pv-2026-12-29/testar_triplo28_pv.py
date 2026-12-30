#!/usr/bin/env python3
"""Teste host triplo28 PV 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("j28_{p}"')==1,f"pv28_{p} 1x no clip")
 params=quadro_params(f"pv28_{p}")
 ok(params is not None and "hit" not in params,f"pv28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida/vizinho")
ok("TRIPLO28_PV_2026_12_29" in KT and '"0.582.0"' in KT,"versao 0.582.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 645" in g and 'versionName = "0.582.0"' in g,"gradle 645")
m=re.search(r"private fun fatorPosePv2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv28 24 entradas")
ok("fatorPoseJ2820261229(pose) ?:\n        fatorPosePv2820261229(pose) ?:\n        1f" in KT,"fatorPosePv28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_PV\b",KT))==2,"preload triplo28 pv")
ok("POSES_PRELOAD_TRIPLO27_PV +\n                        POSES_PRELOAD_TRIPLO28_PV +\n" in KT,"preload pv28 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv28_*.png")))==24,"pv 24 pv28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv28_*.png")),"sombra sem duplicar pv28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 133" in wf and "esperado: 12259" in wf and "PV 946 PNGs" in wf,"workflow 133/12259 pv 946")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==133 and total==12259,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.557.0"' in c3 and "FR_XPV19_23 5449" in c3 and "EXTRA_EQ[5144]" in c3 and "extraPv19=carregarAtlas(extra_pv19_t3x," in c3 and "atlasResidente[11]&&!extraPv19" in c3,"3ds 0.557.0 atlas extra_pv19 dono 11")
ok("frame<5426?7:11" in c3 and "frame<5354?extraSombra21:frame<5378?extraRafael20:frame<5402?extraGil19:frame<5426?extraJao20:extraPv19" in c3 and "frame<5354?frame-5330:frame<5378?frame-5354:frame<5402?frame-5378:frame<5426?frame-5402:frame-5426" in c3,"cadeias dono/atlas/indice pv19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.445.0"' in cr and "#define NPOSE 4830" in cr and "#define TEX_MAX 5441" in cr and cr.count("POSE_XPV28_")>=24,"r36s 2.445.0 POSE_XPV28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
