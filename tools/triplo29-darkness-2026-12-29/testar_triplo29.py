#!/usr/bin/env python3
"""Teste host triplo29 Darkness 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("dk29_{p}"')==1,f"dk29_{p} 1x no clip")
 params=quadro_params(f"dk29_{p}")
 ok(params is not None and "hit" not in params,f"dk29_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO29_DARKNESS_2026_12_29" in KT and '"0.583.0"' in KT,"versao 0.583.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 646" in g and 'versionName = "0.583.0"' in g,"gradle 646")
m=re.search(r"private fun fatorPoseDk2920261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk29 24 entradas")
ok("fatorPosePv2820261229(pose) ?:\n        fatorPoseDk2920261229(pose) ?:\n        1f" in KT,"fatorPoseDk29 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28\b",KT))==2,"preload triplo29")
ok("POSES_PRELOAD_TRIPLO27 +\n                        POSES_PRELOAD_TRIPLO28 +\n" in KT,"preload dk29 no ramo guigo")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk29_*.png")))==24,"guigo 24 dk29_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk29_*.png")),"sombra sem duplicar dk29_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 133" in wf and "esperado: 12283" in wf and "Darkness 1210 PNGs" in wf,"workflow 133/12283 darkness 1210")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==133 and total==12283,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.558.0"' in c3 and "FR_XD22_23 5473" in c3 and "EXTRA_EQ[5168]" in c3 and "extraDarkness22=carregarAtlas(extra_darkness22_t3x," in c3 and "atlasResidente[0]&&!extraDarkness22" in c3,"3ds 0.558.0 atlas extra_darkness22 dono 0")
ok("frame<5450?11:0" in c3 and "frame<5450?extraPv19:extraDarkness22" in c3 and "frame<5450?frame-5426:frame-5450" in c3,"cadeias dono/atlas/indice darkness22")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.446.0"' in cr and "#define NPOSE 4854" in cr and "#define TEX_MAX 5465" in cr and cr.count("POSE_XD29_")>=24,"r36s 2.446.0 POSE_XD29")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
