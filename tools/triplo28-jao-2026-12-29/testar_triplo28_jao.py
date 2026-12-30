#!/usr/bin/env python3
"""Teste host triplo28 Jao 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("j28_{p}"')==1,f"j28_{p} 1x no clip")
 params=quadro_params(f"j28_{p}")
 ok(params is not None and "hit" not in params,f"j28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida/vizinho")
ok("TRIPLO28_JAO_2026_12_29" in KT and '"0.581.0"' in KT,"versao 0.581.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 644" in g and 'versionName = "0.581.0"' in g,"gradle 644")
m=re.search(r"private fun fatorPoseJ2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ28 24 entradas")
ok("fatorPoseGl2820261229(pose) ?:\n        fatorPoseJ2820261229(pose) ?:\n        1f" in KT,"fatorPoseJ28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_JAO\b",KT))==2,"preload triplo28 jao")
ok("POSES_PRELOAD_TRIPLO27_JAO +\n                        POSES_PRELOAD_TRIPLO28_JAO\n" in KT,"preload j28 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j28_*.png")))==24,"joao 24 j28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j28_*.png")),"sombra sem duplicar j28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 133" in wf and "esperado: 12235" in wf and "Jao 946 PNGs" in wf,"workflow 133/12235 jao 946")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==133 and total==12235,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.556.0"' in c3 and "FR_XJ20_23 5425" in c3 and "EXTRA_EQ[5120]" in c3 and "extraJao20=carregarAtlas(extra_jao20_t3x," in c3 and "atlasResidente[7]&&!extraJao20" in c3,"3ds 0.556.0 atlas extra_jao20 dono 7")
ok("frame<5402?10:7" in c3 and "frame<5354?extraSombra21:frame<5378?extraRafael20:frame<5402?extraGil19:extraJao20" in c3 and "frame<5354?frame-5330:frame<5378?frame-5354:frame<5402?frame-5378:frame-5402" in c3,"cadeias dono/atlas/indice jao20 + sombra21 restaurado")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.444.0"' in cr and "#define NPOSE 4806" in cr and "#define TEX_MAX 5417" in cr and cr.count("POSE_XJ28_")>=24,"r36s 2.444.0 POSE_XJ28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
