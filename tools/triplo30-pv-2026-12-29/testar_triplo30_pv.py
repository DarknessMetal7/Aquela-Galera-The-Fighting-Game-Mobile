#!/usr/bin/env python3
"""Teste host triplo30 PV 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("pv30_{p}"')==1,f"pv30_{p} 1x no clip")
 params=quadro_params(f"pv30_{p}")
 ok(params is not None and "hit" not in params,f"pv30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_PV_2026_12_29" in KT and '"0.604.0"' in KT,"versao 0.604.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 667" in g and 'versionName = "0.604.0"' in g,"gradle 667")
m=re.search(r"private fun fatorPosePV3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePV30 24 entradas")
ok("fatorPoseJ3020261229(pose) ?:\n        fatorPosePV3020261229(pose) ?:\n        1f" in KT,"fatorPosePV30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_PV\b",KT))==2,"preload triplo30 pv")
ok("POSES_PRELOAD_TRIPLO29_PV +\n                        POSES_PRELOAD_TRIPLO30_PV +\n" in KT,"preload pv30 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv30_*.png")))==24,"pv 24 pv30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv30_*.png")),"copia sem duplicar pv30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 137" in wf and "esperado: 12787" in wf and "PV 994 PNGs" in wf,"workflow 137/12787 pv 994")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==137 and total==12787,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.579.0"' in c3 and "FR_XPV21_23 5977" in c3 and "EXTRA_EQ[5672]" in c3 and "extraPv21=carregarAtlas(extra_pv21_t3x," in c3 and "atlasResidente[11]&&!extraPv21" in c3,"3ds 0.579.0 atlas extra_pv21 dono 11")
ok("frame<5762?1:frame<5786?2:frame<5810?5:frame<5834?3:frame<5858?4:frame<5882?6:frame<5906?9:frame<5930?10:frame<5954?7:11" in c3 and "frame<5762?extraBatuta23:frame<5786?extraNuscas22:frame<5810?extraAlex23:frame<5834?extraPiu22:frame<5858?extraMushi21:frame<5882?extraSombra23:frame<5906?extraRafael22:frame<5930?extraGil21:frame<5954?extraJao22:extraPv21" in c3 and "frame<5762?frame-5738:frame<5786?frame-5762:frame<5810?frame-5786:frame<5834?frame-5810:frame<5858?frame-5834:frame<5882?frame-5858:frame<5906?frame-5882:frame<5930?frame-5906:frame<5954?frame-5930:frame-5954" in c3,"cadeias dono/atlas/indice pv21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.467.0"' in cr and "#define NPOSE 5358" in cr and "#define TEX_MAX 6017" in cr and cr.count("POSE_XPV30_")>=24,"r36s 2.467.0 POSE_XPV30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","j2_b_","j2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
