#!/usr/bin/env python3
"""Teste host triplo28 Darkness 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("dk28_{p}"')==1,f"dk28_{p} 1x no clip")
 params=quadro_params(f"dk28_{p}")
 ok(params is not None and "hit" not in params,f"dk28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO28_DARKNESS_2026_12_29" in KT and '"0.572.0"' in KT,"versao 0.572.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 635" in g and 'versionName = "0.572.0"' in g,"gradle 635")
m=re.search(r"private fun fatorPoseDk2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk28 24 entradas")
ok("fatorPosePv2720261229(pose) ?:\n        fatorPoseDk2820261229(pose) ?:\n        1f" in KT,"fatorPoseDk28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28\b",KT))==2,"preload triplo28")
ok("POSES_PRELOAD_TRIPLO27 +\n                        POSES_PRELOAD_TRIPLO28 +\n" in KT,"preload dk28 no ramo guigo")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk28_*.png")))==24,"guigo 24 dk28_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk28_*.png")),"sombra sem duplicar dk28_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 130" in wf and "esperado: 12019" in wf and "Darkness 1186 PNGs" in wf,"workflow 130/12019 darkness 1186")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==130 and total==12019,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.547.0"' in c3 and "FR_XD21_23 5209" in c3 and "EXTRA_EQ[4904]" in c3 and "extraDarkness21=carregarAtlas(extra_darkness21_t3x," in c3 and "atlasResidente[0]&&!extraDarkness21" in c3,"3ds 0.547.0 atlas extra_darkness21 dono 0")
ok("frame<5186?11:0" in c3 and "frame<5186?extraPv18:extraDarkness21" in c3 and "frame<5186?frame-5162:frame-5186" in c3,"cadeias dono/atlas/indice darkness21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.435.0"' in cr and "#define NPOSE 4590" in cr and "#define TEX_MAX 5177" in cr and cr.count("POSE_XD28_")>=24,"r36s 2.435.0 POSE_XD28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
