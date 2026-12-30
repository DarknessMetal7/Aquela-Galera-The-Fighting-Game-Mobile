#!/usr/bin/env python3
"""Teste host triplo4 Piu 2026-12-26 (Mobile 0.296.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p4_{p}"')==1,f"p4_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p4_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p4_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 436->412")
ok("TRIPLO4_PIU_2026_12_26" in KT and '"0.296.0"' in KT,"versao 0.296.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 359" in g and 'versionName = "0.296.0"' in g,"gradle 359")
m=re.search(r"private fun fatorPoseP4Piu20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP4 24 entradas")
ok("fatorPoseP4Piu20261226(pose) ?:\n        1f" in KT,"fatorPoseP4 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO4_PIU\b",KT))==2,"preload triplo4")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("p4_*.png")),"sombra sem duplicar p4_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 65" in wf and "esperado: 6451" in wf,"workflow 65/6451")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==65 and total==6451,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
