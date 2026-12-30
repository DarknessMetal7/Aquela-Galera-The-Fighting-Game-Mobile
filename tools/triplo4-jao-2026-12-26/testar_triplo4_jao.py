#!/usr/bin/env python3
"""Teste host triplo4 Jao 2026-12-26 (Mobile 0.301.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j4_{p}"')==1,f"j4_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j4_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j4_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 434->410")
ok("TRIPLO4_JAO_2026_12_26" in KT and '"0.301.0"' in KT,"versao 0.301.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 364" in g and 'versionName = "0.301.0"' in g,"gradle 364")
m=re.search(r"private fun fatorPoseJ4Jao20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl4 24 entradas")
ok("fatorPoseJ4Jao20261226(pose) ?:\n        1f" in KT,"fatorPoseGl4 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO4_JAO\b",KT))==2,"preload triplo4")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("j4_*.png")),"sombra sem duplicar j4_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 67" in wf and "esperado: 6571" in wf,"workflow 67/6571")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==67 and total==6571,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
