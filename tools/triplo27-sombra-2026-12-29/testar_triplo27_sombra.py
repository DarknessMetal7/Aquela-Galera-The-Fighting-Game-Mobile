#!/usr/bin/env python3
"""Teste host triplo27 Sombra 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("so27_{p}"')==1,f"so27_{p} 1x no clip")
 params=quadro_params(f"so27_{p}")
 ok(params is not None and "hit" not in params,f"so27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_MUSHI_2026_12_29" in KT and '"0.567.0"' in KT,"versao 0.567.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 630" in g and 'versionName = "0.567.0"' in g,"gradle 630")
m=re.search(r"private fun fatorPoseSo2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo27 24 entradas")
ok("fatorPoseMu2720261229(pose) ?:\n        fatorPoseSo2720261229(pose) ?:\n        1f" in KT,"fatorPoseSo27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_SOMBRA\b",KT))==2,"preload triplo27 sombra")
ok("POSES_PRELOAD_TRIPLO25_SOMBRA +\n                        POSES_PRELOAD_TRIPLO27_SOMBRA\n" in KT,"preload so27 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so27_*.png")))==24,"sombra 24 so27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/mushi/skin1").glob("so27_*.png")),"mushi sem duplicar so27_* (copia sem duplicar)")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 127" in wf and "esperado: 11899" in wf and "Sombra 1102 PNGs" in wf,"workflow 127/11899 sombra 1102")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==127 and total==11899,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.542.0"' in c3 and "FR_XS20_23 5089" in c3 and "EXTRA_EQ[4784]" in c3 and "extraSombra20=carregarAtlas(extra_sombra20_t3x," in c3 and "atlasResidente[6]&&!extraSombra20" in c3,"3ds 0.542.0 atlas extra_sombra20 dono 6")
ok("frame<5066?4:6" in c3 and "frame<5066?extraMushi18:extraSombra20" in c3 and "frame<5066?frame-5042:frame-5066" in c3,"cadeias dono/atlas/indice sombra20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.430.0"' in cr and "#define NPOSE 4470" in cr and "#define TEX_MAX 5057" in cr and "BASE_B[4399]" in cr and cr.count("POSE_XSO27_")>=24,"r36s 2.430.0 POSE_XSO27 NPOSE4470")
ok(KT.count('QuadroAnim("s2_b_')==0,"blend Sombra 0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
