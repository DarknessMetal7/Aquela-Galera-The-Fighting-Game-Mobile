#!/usr/bin/env python3
"""Teste host triplo5 PV 2026-12-26 (Mobile 0.313.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv6_{p}"')==1,f"pv6_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv6_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv6_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 406->382")
ok("TRIPLO5_PV_2026_12_26" in KT and '"0.313.0"' in KT,"versao 0.313.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 376" in g and 'versionName = "0.313.0"' in g,"gradle 376")
m=re.search(r"private fun fatorPosePv6Pv20261226.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv6 24 entradas")
ok("fatorPosePv6Pv20261226(pose) ?:\n        1f" in KT or "fatorPoseJ5Jao20261226(pose) ?:\n        fatorPosePv6Pv20261226(pose) ?:\n        1f" in KT,"fatorPosePv6 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO5_PV\b",KT))==2,"preload triplo5")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("pv6_*.png")),"sombra sem duplicar pv6_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 72" in wf and "esperado: 6859" in wf,"workflow 72/6859")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==72 and total==6859,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
