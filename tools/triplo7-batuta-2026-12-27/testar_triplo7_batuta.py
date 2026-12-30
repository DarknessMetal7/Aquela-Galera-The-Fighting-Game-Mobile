#!/usr/bin/env python3
"""Teste host triplo7 Batuta 2026-12-27 (Mobile 0.315.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt7_{p}"')>=1,f"bt7_{p} no clip (Batuta+Sombra copia)")
 ms=re.findall(rf'QuadroAnim\("bt7_{p}", \d+([^)]*)\)',KT)
 ok(ms and all("hit" not in x for x in ms),f"bt7_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 421->397")
ok("TRIPLO7_BATUTA_2026_12_27" in KT and '"0.315.0"' in KT,"versao 0.315.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 378" in g and 'versionName = "0.315.0"' in g,"gradle 378")
m=re.search(r"private fun fatorPoseBt7Batuta20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt7 24 entradas")
ok("fatorPoseBt7Batuta20261227(pose) ?:\n        1f" in KT,"fatorPoseBt7 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO7_BATUTA\b",KT))==2,"preload triplo7 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("bt7_*.png")),"sombra sem duplicar bt7_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 73" in wf and "esperado: 6907" in wf,"workflow 73/6907")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==73 and total==6907,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
