#!/usr/bin/env python3
"""Teste host triplo10 Darkness 2026-12-27 (Mobile 0.347.0 local)."""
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
for p in poses:
 ok(KT.count(f'QuadroAnim("dk10_{p}"')==1,f"dk10_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk10_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk10_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 390->366")
ok("TRIPLO10_DARKNESS_2026_12_27" in KT and '"0.347.0"' in KT,"versao 0.347.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 410" in g and 'versionName = "0.347.0"' in g,"gradle 410")
m=re.search(r"private fun fatorPoseDk1020261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk10 24 entradas")
ok("fatorPoseDk1020261227(pose) ?:\n        1f" in KT,"fatorPoseDk10 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO10\b",KT))==2,"preload triplo10")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("dk10_*.png")),"sombra sem duplicar dk10_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 81" in wf and "esperado: 7675" in wf,"workflow 81/7675")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==81 and total==7675,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.336.0"' in c3 and "FR_XD4_23 865" in c3 and "EXTRA_EQ[560]" in c3,"3ds 0.336.0 atlas extra_darkness4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.227.0"' in cr and "#define NPOSE 270" in cr and cr.count("POSE_XD10_")>=24,"r36s 2.227.0 POSE_XD10")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
