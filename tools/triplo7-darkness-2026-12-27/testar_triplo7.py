#!/usr/bin/env python3
"""Teste host triplo7 Darkness 2026-12-27 (Mobile 0.314.0 local)."""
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
 ok(KT.count(f'QuadroAnim("r_{p}"')>=1,f"r_{p} no clip (Darkness+Sombra copia)")
 ms=re.findall(rf'QuadroAnim\("r_{p}", \d+([^)]*)\)',KT)
 ok(ms and all("hit" not in x for x in ms),f"r_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 462->438")
ok("TRIPLO7_DARKNESS_2026_12_27" in KT and '"0.314.0"' in KT,"versao 0.314.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 377" in g and 'versionName = "0.314.0"' in g,"gradle 377")
m=re.search(r"private fun fatorPoseR20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseR 24 entradas")
ok("fatorPoseR20261227(pose) ?:\n        1f" in KT,"fatorPoseR na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO7\b",KT))==2,"preload triplo7")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("r_*.png")),"sombra sem duplicar r_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 73" in wf and "esperado: 6883" in wf,"workflow 73/6883")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==73 and total==6883,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
