#!/usr/bin/env python3
"""Teste host triplo29 Sombra 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("so29_{p}"')==1,f"so29_{p} 1x no clip")
 params=quadro_params(f"so29_{p}")
 ok(params is not None and "hit" not in params,f"so29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_SOMBRA_2026_12_29" in KT and '"0.589.0"' in KT,"versao 0.589.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 652" in g and 'versionName = "0.589.0"' in g,"gradle 652")
m=re.search(r"private fun fatorPoseSo2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo29 24 entradas")
ok("fatorPoseMu2920261229(pose) ?:\n        fatorPoseSo2920261229(pose) ?:\n        1f" in KT,"fatorPoseSo29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO29_SOMBRA\b",KT))==2,"preload triplo29 sombra")
ok("POSES_PRELOAD_TRIPLO28_SOMBRA +\n                        POSES_PRELOAD_TRIPLO29_SOMBRA\n" in KT,"preload so29 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so29_*.png")))==24,"sombra 24 so29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/guigo/skin1").glob("so29_*.png")),"copia sem duplicar so29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 135" in wf and "esperado: 12427" in wf and "Sombra 1150 PNGs" in wf,"workflow 135/12427 sombra 1150")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==135 and total==12427,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.564.0"' in c3 and "FR_XS22_23 5617" in c3 and "EXTRA_EQ[5312]" in c3 and "extraSombra22=carregarAtlas(extra_sombra22_t3x," in c3 and "atlasResidente[6]&&!extraSombra22" in c3,"3ds 0.564.0 atlas extra_sombra22 dono 6")
ok("frame<5474?0:frame<5498?1:frame<5522?2:frame<5546?5:frame<5570?3:frame<5594?4:6" in c3 and "frame<5474?extraDarkness22:frame<5498?extraBatuta22:frame<5522?extraNuscas21:frame<5546?extraAlex22:frame<5570?extraPiu21:frame<5594?extraMushi20:extraSombra22" in c3 and "frame<5474?frame-5450:frame<5498?frame-5474:frame<5522?frame-5498:frame<5546?frame-5522:frame<5570?frame-5546:frame<5594?frame-5570:frame-5594" in c3,"cadeias dono/atlas/indice sombra22")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.452.0"' in cr and "#define NPOSE 4998" in cr and "#define TEX_MAX 5633" in cr and cr.count("POSE_XSO29_")>=24,"r36s 2.452.0 POSE_XSO29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
