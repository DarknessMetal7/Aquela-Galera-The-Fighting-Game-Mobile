#!/usr/bin/env python3
"""Teste host triplo6 Piu 2026-12-27 (Mobile 0.318.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p6_{p}"')==1,f"p6_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p6_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p6_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 388->364")
ok("TRIPLO6_PIU_2026_12_27" in KT and '"0.318.0"' in KT,"versao 0.318.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 381" in g and 'versionName = "0.318.0"' in g,"gradle 381")
m=re.search(r"private fun fatorPoseP6Piu20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl3 24 entradas")
ok("fatorPoseP6Piu20261227(pose) ?:\n        1f" in KT,"fatorPoseGl3 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO6_PIU\b",KT))==2,"preload triplo6")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("p6_*.png")),"sombra sem duplicar p6_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 73" in wf and "esperado: 6979" in wf,"workflow 73/6979")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==73 and total==6979,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
