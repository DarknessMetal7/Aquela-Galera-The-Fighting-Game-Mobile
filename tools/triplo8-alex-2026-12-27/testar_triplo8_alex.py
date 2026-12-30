#!/usr/bin/env python3
"""Teste host triplo8 Alex 2026-12-27 (Mobile 0.339.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a8_{p}"')==1,f"a8_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a8_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a8_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 389->365")
ok("TRIPLO8_ALEX_2026_12_27" in KT and '"0.339.0"' in KT,"versao 0.339.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 402" in g and 'versionName = "0.339.0"' in g,"gradle 402")
m=re.search(r"private fun fatorPoseA8Alex20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA8 24 entradas")
ok("fatorPoseA8Alex20261227(pose) ?:\n        fatorPoseN8Nuscas20261227(pose) ?:" in KT,"fatorPoseA8 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO8_ALEX\b",KT))==2,"preload triplo8")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("a8_*.png")),"sombra sem duplicar a8_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 78" in wf and "esperado: 7483" in wf,"workflow 78/7483")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==78 and total==7483,f"zips {len(zips)}/{total}")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
