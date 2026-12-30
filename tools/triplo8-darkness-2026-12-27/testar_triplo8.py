#!/usr/bin/env python3
"""Teste host triplo8 Darkness 2026-12-27 (Mobile 0.325.0 local)."""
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
 ok(KT.count(f'QuadroAnim("s_{p}"')>=1,f"s_{p} no clip")
 ms=re.findall(rf'QuadroAnim\("s_{p}", \d+([^)]*)\)',KT)
 ok(ms and all("hit" not in x for x in ms),f"s_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 438->414")
ok("TRIPLO8_DARKNESS_2026_12_27" in KT and '"0.325.0"' in KT,"versao 0.325.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 388" in g and 'versionName = "0.325.0"' in g,"gradle 388")
m=re.search(r"private fun fatorPoseS20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseS 24 entradas")
ok("fatorPoseS20261227(pose) ?:\n        fatorPoseR20261227(pose) ?:" in KT,"fatorPoseS na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO8\b",KT))==2,"preload triplo8")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not any((copia/f"s_{p}.png").exists() for p in poses),"sombra sem duplicar s_* desta leva")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 74" in wf and "esperado: 7147" in wf,"workflow 74/7147")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==74 and total==7147,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.303.0"' in c3,"3ds 0.303.0 sem slot declarado")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.203.0"' in cr and cr.count('strcmp(VERSAO,"2.203.0")')==154,"r36s 2.203.0 pinos")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
