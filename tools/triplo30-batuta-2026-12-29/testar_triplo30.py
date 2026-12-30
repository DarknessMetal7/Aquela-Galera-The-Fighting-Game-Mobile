#!/usr/bin/env python3
"""Teste host triplo30 Batuta 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("bt30_{p}"')==1,f"bt30_{p} 1x no clip")
 params=quadro_params(f"bt30_{p}")
 ok(params is not None and "hit" not in params,f"bt30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_BATUTA_2026_12_29" in KT and '"0.595.0"' in KT,"versao 0.595.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 658" in g and 'versionName = "0.595.0"' in g,"gradle 658")
m=re.search(r"private fun fatorPoseBt3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt30 24 entradas")
ok("fatorPoseDk3020261229(pose) ?:\n        fatorPoseBt3020261229(pose) ?:\n        1f" in KT,"fatorPoseBt30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_BATUTA\b",KT))==2,"preload triplo30 batuta")
ok("POSES_PRELOAD_TRIPLO29_BATUTA +\n                        POSES_PRELOAD_TRIPLO30_BATUTA +\n" in KT,"preload bt30 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt30_*.png")))==24,"rodolpho 24 bt30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt30_*.png")),"sombra sem duplicar bt30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12571" in wf and "Batuta 1251 PNGs" in wf,"workflow 136/12571 batuta 1251")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12571,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.570.0"' in c3 and "FR_XB23_23 5761" in c3 and "EXTRA_EQ[5456]" in c3 and "extraBatuta23=carregarAtlas(extra_batuta23_t3x," in c3 and "atlasResidente[1]&&!extraBatuta23" in c3,"3ds 0.570.0 atlas extra_batuta23 dono 1")
ok("frame<5738?0:1" in c3 and "frame<5738?extraDarkness23:extraBatuta23" in c3 and "frame<5738?frame-5714:frame-5738" in c3,"cadeias dono/atlas/indice batuta23")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.458.0"' in cr and "#define NPOSE 5142" in cr and "#define TEX_MAX 5777" in cr and cr.count("POSE_XB30_")>=24,"r36s 2.458.0 POSE_XB30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
