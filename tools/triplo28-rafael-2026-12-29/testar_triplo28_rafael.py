#!/usr/bin/env python3
"""Teste host triplo28 Rafael 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("rf28_{p}"')==1,f"rf28_{p} 1x no clip")
 params=quadro_params(f"rf28_{p}")
 ok(params is not None and "hit" not in params,f"rf28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida/vizinho")
ok("TRIPLO28_RAFAEL_2026_12_29" in KT and '"0.579.0"' in KT,"versao 0.579.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 642" in g and 'versionName = "0.579.0"' in g,"gradle 642")
m=re.search(r"private fun fatorPoseRf2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf28 24 entradas")
ok("fatorPoseSo2820261229(pose) ?:\n        fatorPoseRf2820261229(pose) ?:\n        1f" in KT,"fatorPoseRf28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_RAFAEL\b",KT))==2,"preload triplo28 rafael")
ok("POSES_PRELOAD_TRIPLO27_RAFAEL +\n                        POSES_PRELOAD_TRIPLO28_RAFAEL\n" in KT,"preload rf28 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf28_*.png")))==24,"rafael 24 rf28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf28_*.png")),"sombra sem duplicar rf28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 132" in wf and "esperado: 12187" in wf and "Rafael 970 PNGs" in wf,"workflow 132/12187 rafael 970")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==132 and total==12187,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.554.0"' in c3 and "FR_XR20_23 5377" in c3 and "EXTRA_EQ[5072]" in c3 and "extraRafael20=carregarAtlas(extra_rafael20_t3x," in c3 and "atlasResidente[9]&&!extraRafael20" in c3,"3ds 0.554.0 atlas extra_rafael20 dono 9")
ok("frame<5354?6:9" in c3 and "frame<5354?extraSombra21:extraRafael20" in c3 and "frame<5354?frame-5330:frame-5354" in c3,"cadeias dono/atlas/indice rafael20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.442.0"' in cr and "#define NPOSE 4758" in cr and "#define TEX_MAX 5369" in cr and cr.count("POSE_XRF28_")>=24,"r36s 2.442.0 POSE_XRF28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
