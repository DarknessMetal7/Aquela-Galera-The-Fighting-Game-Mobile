#!/usr/bin/env python3
"""Teste host triplo27 Batuta 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("bt27_{p}"')==1,f"bt27_{p} 1x no clip")
 params=quadro_params(f"bt27_{p}")
 ok(params is not None and "hit" not in params,f"bt27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_BATUTA_2026_12_29" in KT and '"0.562.0"' in KT,"versao 0.562.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 625" in g and 'versionName = "0.562.0"' in g,"gradle 625")
m=re.search(r"private fun fatorPoseBt2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt27 24 entradas")
ok("fatorPoseDk2720261229(pose) ?:\n        fatorPoseBt2720261229(pose) ?:\n        1f" in KT,"fatorPoseBt27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_BATUTA\b",KT))==2,"preload triplo27 batuta")
ok("POSES_PRELOAD_TRIPLO25_BATUTA +\n                        POSES_PRELOAD_TRIPLO27_BATUTA +\n" in KT,"preload bt27 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt27_*.png")))==24,"rodolpho 24 bt27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt27_*.png")),"sombra sem duplicar bt27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11779" in wf and "Batuta 1179 PNGs" in wf,"workflow 126/11779 batuta 1179")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11779,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.537.0"' in c3 and "FR_XB20_23 4969" in c3 and "EXTRA_EQ[4664]" in c3 and "extraBatuta20=carregarAtlas(extra_batuta20_t3x," in c3 and "atlasResidente[1]&&!extraBatuta20" in c3,"3ds 0.537.0 atlas extra_batuta20 dono 1")
ok("frame<4946?0:1" in c3 and "frame<4946?extraDarkness20:extraBatuta20" in c3 and "frame<4946?frame-4922:frame-4946" in c3,"cadeias dono/atlas/indice batuta20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.425.0"' in cr and "#define NPOSE 4350" in cr and "#define TEX_MAX 4913" in cr and cr.count("POSE_XB27_")>=24,"r36s 2.425.0 POSE_XB27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
