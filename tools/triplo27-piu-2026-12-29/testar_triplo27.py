#!/usr/bin/env python3
"""Teste host triplo27 Piu 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("p27_{p}"')==1,f"p27_{p} 1x no clip")
 params=quadro_params(f"p27_{p}")
 ok(params is not None and "hit" not in params,f"p27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_PIU_2026_12_29" in KT and '"0.565.0"' in KT,"versao 0.565.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 628" in g and 'versionName = "0.565.0"' in g,"gradle 628")
m=re.search(r"private fun fatorPoseP2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP27 24 entradas")
ok("fatorPoseA2720261229(pose) ?:\n        fatorPoseP2720261229(pose) ?:\n        1f" in KT,"fatorPoseP27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_PIU\b",KT))==2,"preload triplo27 piu")
ok("POSES_PRELOAD_TRIPLO25_PIU +\n                        POSES_PRELOAD_TRIPLO27_PIU +\n" in KT,"preload p27 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p27_*.png")))==24,"piu 24 p27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p27_*.png")),"sombra sem duplicar p27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11851" in wf and "Piu 1135 PNGs" in wf,"workflow 126/11851 piu 1135")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11851,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.540.0"' in c3 and "FR_XP19_23 5041" in c3 and "EXTRA_EQ[4736]" in c3 and "extraPiu19=carregarAtlas(extra_piu19_t3x," in c3 and "atlasResidente[3]&&!extraPiu19" in c3,"3ds 0.540.0 atlas extra_piu19 dono 3")
ok("frame<5018?5:3" in c3 and "frame<5018?extraAlex20:extraPiu19" in c3 and "frame<5018?frame-4994:frame-5018" in c3,"cadeias dono/atlas/indice piu19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.428.0"' in cr and "#define NPOSE 4422" in cr and "#define TEX_MAX 5009" in cr and cr.count("POSE_XP27_")>=24,"r36s 2.428.0 POSE_XP27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
