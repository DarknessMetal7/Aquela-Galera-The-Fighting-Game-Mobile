#!/usr/bin/env python3
"""Teste host triplo7 Mushi 2026-12-27 (Mobile 0.330.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu7_{p}"')==1,f"mu7_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu7_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu7_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 257->233")
ok("TRIPLO7_MUSHI_2026_12_27" in KT and '"0.330.0"' in KT,"versao 0.330.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 393" in g and 'versionName = "0.330.0"' in g,"gradle 393")
m=re.search(r"private fun fatorPoseMu7Mushi20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl3 24 entradas")
ok("fatorPoseMu7Mushi20261227(pose) ?:\n        1f" in KT,"fatorPoseGl3 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO7_MUSHI\b",KT))==2,"preload triplo7")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("mu7_*.png")),"sombra sem duplicar mu7_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 75" in wf and "esperado: 7267" in wf,"workflow 75/7267")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==75 and total==7267,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
