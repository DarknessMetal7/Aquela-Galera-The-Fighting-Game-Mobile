#!/usr/bin/env python3
"""Teste host triplo28 Alex 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("a28_{p}"')==1,f"a28_{p} 1x no clip")
 params=quadro_params(f"a28_{p}")
 ok(params is not None and "hit" not in params,f"a28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO28_ALEX_2026_12_29" in KT and '"0.575.0"' in KT,"versao 0.575.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 638" in g and 'versionName = "0.575.0"' in g,"gradle 638")
m=re.search(r"private fun fatorPoseA2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA28 24 entradas")
ok("fatorPoseN2820261229(pose) ?:\n        fatorPoseA2820261229(pose) ?:\n        1f" in KT,"fatorPoseA28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_ALEX\b",KT))==2,"preload triplo28 alex")
ok("POSES_PRELOAD_TRIPLO27_ALEX +\n                        POSES_PRELOAD_TRIPLO28_ALEX +\n" in KT,"preload a28 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a28_*.png")))==24,"alex 24 a28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a28_*.png")),"sombra sem duplicar a28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 131" in wf and "esperado: 12091" in wf and "Alex 1188 PNGs" in wf,"workflow 131/12091 alex 1188")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==131 and total==12091,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.550.0"' in c3 and "FR_XA21_23 5281" in c3 and "EXTRA_EQ[4976]" in c3 and "extraAlex21=carregarAtlas(extra_alex21_t3x," in c3 and "atlasResidente[5]&&!extraAlex21" in c3,"3ds 0.550.0 atlas extra_alex21 dono 5")
ok("frame<5258?2:5" in c3 and "frame<5258?extraNuscas20:extraAlex21" in c3 and "frame<5258?frame-5234:frame-5258" in c3,"cadeias dono/atlas/indice alex21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.438.0"' in cr and "#define NPOSE 4662" in cr and "#define TEX_MAX 5273" in cr and cr.count("POSE_XA28_")>=24,"r36s 2.438.0 POSE_XA28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
