#!/usr/bin/env python3
"""Teste host triplo3 Alex 2026-12-26 (Mobile 0.286.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a3_{p}"')==1,f"a3_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a3_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a3_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 509->485")
ok("TRIPLO3_ALEX_2026_12_26" in KT and '"0.286.0"' in KT,"versao 0.286.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 349" in g and 'versionName = "0.286.0"' in g,"gradle 349")
m=re.search(r"private fun fatorPoseA3Alex20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA3 24 entradas")
ok("fatorPoseA3Alex20261226(pose) ?:\n        1f" in KT,"fatorPoseA3 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO3_ALEX\b",KT))==2,"preload triplo3")
sombra=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(sombra.glob("a3_*.png")),"Sombra sem duplicar a3_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 64" in wf and "esperado: 6211" in wf,"workflow 64/6211")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==64 and total==6211,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
