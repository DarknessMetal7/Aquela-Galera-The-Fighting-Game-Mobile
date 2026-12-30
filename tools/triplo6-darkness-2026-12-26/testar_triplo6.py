#!/usr/bin/env python3
"""Teste host triplo6 Darkness 2026-12-26 (Mobile 0.303.0 local)."""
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
 ok(KT.count(f'QuadroAnim("q_{p}"')>=1,f"q_{p} no clip (Darkness+Sombra copia)")
 ms=re.findall(rf'QuadroAnim\("q_{p}", \d+([^)]*)\)',KT)
 ok(ms and all("hit" not in x for x in ms),f"q_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 486->462")
ok("TRIPLO6_DARKNESS_2026_12_26" in KT and '"0.303.0"' in KT,"versao 0.303.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 366" in g and 'versionName = "0.303.0"' in g,"gradle 366")
m=re.search(r"private fun fatorPoseQ20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl4 24 entradas")
ok("fatorPoseQ20261226(pose) ?:\n        1f" in KT,"fatorPoseGl4 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO6\b",KT))==2,"preload triplo4")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("q_*.png")),"sombra sem duplicar q_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 67" in wf and "esperado: 6619" in wf,"workflow 67/6619")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==67 and total==6619,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
