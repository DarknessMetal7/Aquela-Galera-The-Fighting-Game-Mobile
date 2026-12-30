#!/usr/bin/env python3
"""Teste host triplo30 Darkness 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("dk30_{p}"')==1,f"dk30_{p} 1x no clip")
 params=quadro_params(f"dk30_{p}")
 ok(params is not None and "hit" not in params,f"dk30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_DARKNESS_2026_12_29" in KT and '"0.594.0"' in KT,"versao 0.594.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 657" in g and 'versionName = "0.594.0"' in g,"gradle 657")
m=re.search(r"private fun fatorPoseDk3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk30 24 entradas")
ok("fatorPosePv2920261229(pose) ?:\n        fatorPoseDk3020261229(pose) ?:\n        1f" in KT,"fatorPoseDk30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30\b",KT))==2,"preload triplo30")
ok("POSES_PRELOAD_TRIPLO29 +\n                        POSES_PRELOAD_TRIPLO30 +\n" in KT,"preload dk30 no ramo guigo")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk30_*.png")))==24,"guigo 24 dk30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk30_*.png")),"sombra sem duplicar dk30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 135" in wf and "esperado: 12547" in wf and "Darkness 1234 PNGs" in wf,"workflow 135/12547 darkness 1234")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==135 and total==12547,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.569.0"' in c3 and "FR_XD23_23 5737" in c3 and "EXTRA_EQ[5432]" in c3 and "extraDarkness23=carregarAtlas(extra_darkness23_t3x," in c3 and "atlasResidente[0]&&!extraDarkness23" in c3,"3ds 0.569.0 atlas extra_darkness23 dono 0")
ok("frame<5714?11:0" in c3 and "frame<5714?extraPv20:extraDarkness23" in c3 and "frame<5714?frame-5690:frame-5714" in c3,"cadeias dono/atlas/indice darkness23")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.457.0"' in cr and "#define NPOSE 5118" in cr and "#define TEX_MAX 5753" in cr and cr.count("POSE_XD30_")>=24,"r36s 2.457.0 POSE_XD30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
