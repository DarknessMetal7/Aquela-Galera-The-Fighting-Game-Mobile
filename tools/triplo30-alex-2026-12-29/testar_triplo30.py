#!/usr/bin/env python3
"""Teste host triplo30 Alex 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("a30_{p}"')==1,f"a30_{p} 1x no clip")
 params=quadro_params(f"a30_{p}")
 ok(params is not None and "hit" not in params,f"a30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_ALEX_2026_12_29" in KT and '"0.597.0"' in KT,"versao 0.597.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 660" in g and 'versionName = "0.597.0"' in g,"gradle 660")
m=re.search(r"private fun fatorPoseA3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA30 24 entradas")
ok("fatorPoseN3020261229(pose) ?:\n        fatorPoseA3020261229(pose) ?:\n        1f" in KT,"fatorPoseA30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_ALEX\b",KT))==2,"preload triplo30 alex")
ok("POSES_PRELOAD_TRIPLO29_ALEX +\n                        POSES_PRELOAD_TRIPLO30_ALEX +\n" in KT,"preload a30 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a30_*.png")))==24,"alex 24 a30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a30_*.png")),"sombra sem duplicar a30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12619" in wf and "Alex 1236 PNGs" in wf,"workflow 136/12619 alex 1236")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12619,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.572.0"' in c3 and "FR_XA23_23 5809" in c3 and "EXTRA_EQ[5504]" in c3 and "extraAlex23=carregarAtlas(extra_alex23_t3x," in c3 and "atlasResidente[5]&&!extraAlex23" in c3,"3ds 0.572.0 atlas extra_alex23 dono 5")
ok("frame<5786?2:5" in c3 and "frame<5786?extraNuscas22:extraAlex23" in c3 and "frame<5786?frame-5762:frame-5786" in c3,"cadeias dono/atlas/indice alex23")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.460.0"' in cr and "#define NPOSE 5190" in cr and "#define TEX_MAX 5849" in cr and cr.count("POSE_XA30_")>=24,"r36s 2.460.0 POSE_XA30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
