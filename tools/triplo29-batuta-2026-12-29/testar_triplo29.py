#!/usr/bin/env python3
"""Teste host triplo29 Batuta 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("bt29_{p}"')==1,f"bt29_{p} 1x no clip")
 params=quadro_params(f"bt29_{p}")
 ok(params is not None and "hit" not in params,f"bt29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_BATUTA_2026_12_29" in KT and '"0.584.0"' in KT,"versao 0.584.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 647" in g and 'versionName = "0.584.0"' in g,"gradle 647")
m=re.search(r"private fun fatorPoseBt2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt29 24 entradas")
ok("fatorPoseDk2920261229(pose) ?:\n        fatorPoseBt2920261229(pose) ?:\n        1f" in KT,"fatorPoseBt29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO29_BATUTA\b",KT))==2,"preload triplo29 batuta")
ok("POSES_PRELOAD_TRIPLO28_BATUTA +\n                        POSES_PRELOAD_TRIPLO29_BATUTA +\n" in KT,"preload bt29 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt29_*.png")))==24,"rodolpho 24 bt29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt29_*.png")),"sombra sem duplicar bt29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 133" in wf and "esperado: 12307" in wf and "Batuta 1227 PNGs" in wf,"workflow 133/12307 batuta 1227")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==133 and total==12307,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.559.0"' in c3 and "FR_XB22_23 5497" in c3 and "EXTRA_EQ[5192]" in c3 and "extraBatuta22=carregarAtlas(extra_batuta22_t3x," in c3 and "atlasResidente[1]&&!extraBatuta22" in c3,"3ds 0.559.0 atlas extra_batuta22 dono 1")
ok("frame<5474?0:1" in c3 and "frame<5474?extraDarkness22:extraBatuta22" in c3 and "frame<5474?frame-5450:frame-5474" in c3,"cadeias dono/atlas/indice batuta22")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.447.0"' in cr and "#define NPOSE 4878" in cr and "#define TEX_MAX 5489" in cr and cr.count("POSE_XB29_")>=24,"r36s 2.447.0 POSE_XB29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
