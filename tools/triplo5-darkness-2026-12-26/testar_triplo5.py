#!/usr/bin/env python3
"""Teste host triplo5 Darkness 2026-12-26 (Mobile 0.283.0 local)."""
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
 ok(KT.count(f'QuadroAnim("z_{p}"')==1,f"z_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("z_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"z_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 510->486")
ok("TRIPLO5_DARKNESS_2026_12_26" in KT and '"0.283.0"' in KT,"versao 0.283.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 346" in g and 'versionName = "0.283.0"' in g,"gradle 346")
m=re.search(r"private fun fatorPoseZ20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseZ 24 entradas")
ok("fatorPoseZ20261226(pose) ?:\n        1f" in KT,"fatorPoseZ na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO5\b",KT))==2,"preload triplo5")
sombra=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(sombra.glob("z_*.png")),"Sombra sem duplicar z_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 64" in wf and "esperado: 6139" in wf,"workflow 64/6139")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==64 and total==6139,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
