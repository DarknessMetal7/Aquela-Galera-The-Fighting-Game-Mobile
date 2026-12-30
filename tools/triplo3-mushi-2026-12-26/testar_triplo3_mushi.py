#!/usr/bin/env python3
"""Teste host triplo3 Mushi 2026-12-26 (Mobile 0.288.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu3_{p}"')==1,f"mu3_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu3_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu3_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 353->329")
ok("TRIPLO3_MUSHI_2026_12_26" in KT and '"0.288.0"' in KT,"versao 0.288.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 351" in g and 'versionName = "0.288.0"' in g,"gradle 351")
m=re.search(r"private fun fatorPoseMu3Mushi20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu3 24 entradas")
ok("fatorPoseMu3Mushi20261226(pose) ?:\n        1f" in KT,"fatorPoseMu3 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO3_MUSHI\b",KT))==2,"preload triplo3")
sombra=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(sombra.glob("mu3_*.png")),"Sombra sem duplicar mu3_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 64" in wf and "esperado: 6259" in wf,"workflow 64/6259")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==64 and total==6259,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
