#!/usr/bin/env python3
"""Teste host triplo8 PV 2026-12-27 (Mobile 0.346.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv9_{p}"')==1,f"pv9_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv9_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv9_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 334->310")
ok("TRIPLO8_PV_2026_12_27" in KT and '"0.346.0"' in KT,"versao 0.346.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 409" in g and 'versionName = "0.346.0"' in g,"gradle 409")
m=re.search(r"private fun fatorPosePv9Pv20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv9 24 entradas")
ok("fatorPosePv9Pv20261227(pose) ?:\n        1f" in KT,"fatorPosePv9 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO8_PV\b",KT))==2,"preload triplo8")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("pv9_*.png")),"sombra sem duplicar pv9_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 81" in wf and "esperado: 7651" in wf,"workflow 81/7651")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==81 and total==7651,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
