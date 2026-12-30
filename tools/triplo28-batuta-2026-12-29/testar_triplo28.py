#!/usr/bin/env python3
"""Teste host triplo28 Batuta 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("bt28_{p}"')==1,f"bt28_{p} 1x no clip")
 params=quadro_params(f"bt28_{p}")
 ok(params is not None and "hit" not in params,f"bt28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO28_BATUTA_2026_12_29" in KT and '"0.573.0"' in KT,"versao 0.573.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 636" in g and 'versionName = "0.573.0"' in g,"gradle 636")
m=re.search(r"private fun fatorPoseBt2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt28 24 entradas")
ok("fatorPoseDk2820261229(pose) ?:\n        fatorPoseBt2820261229(pose) ?:\n        1f" in KT,"fatorPoseBt28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_BATUTA\b",KT))==2,"preload triplo28 batuta")
ok("POSES_PRELOAD_TRIPLO27_BATUTA +\n                        POSES_PRELOAD_TRIPLO28_BATUTA +\n" in KT,"preload bt28 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt28_*.png")))==24,"rodolpho 24 bt28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt28_*.png")),"sombra sem duplicar bt28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 130" in wf and "esperado: 12043" in wf and "Batuta 1203 PNGs" in wf,"workflow 130/12043 batuta 1203")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==130 and total==12043,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.548.0"' in c3 and "FR_XB21_23 5233" in c3 and "EXTRA_EQ[4928]" in c3 and "extraBatuta21=carregarAtlas(extra_batuta21_t3x," in c3 and "atlasResidente[1]&&!extraBatuta21" in c3,"3ds 0.548.0 atlas extra_batuta21 dono 1")
ok("frame<5210?0:1" in c3 and "frame<5210?extraDarkness21:extraBatuta21" in c3 and "frame<5210?frame-5186:frame-5210" in c3,"cadeias dono/atlas/indice batuta21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.436.0"' in cr and "#define NPOSE 4614" in cr and "#define TEX_MAX 5201" in cr and cr.count("POSE_XB28_")>=24,"r36s 2.436.0 POSE_XB28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
