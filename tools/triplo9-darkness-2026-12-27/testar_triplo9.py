#!/usr/bin/env python3
"""Teste host triplo9 Darkness 2026-12-27 (Mobile 0.336.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk9_{p}"')>=1,f"dk9_{p} no clip")
 ms=re.findall(rf'QuadroAnim\("dk9_{p}", \d+([^)]*)\)',KT)
 ok(ms and all("hit" not in x for x in ms),f"dk9_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 414->390")
ok("TRIPLO9_DARKNESS_2026_12_27" in KT and '"0.336.0"' in KT,"versao 0.336.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 399" in g and 'versionName = "0.336.0"' in g,"gradle 399")
m=re.search(r"private fun fatorPoseDk920261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk9 24 entradas")
ok("fatorPoseDk920261227(pose) ?:\n        fatorPoseS20261227(pose) ?:" in KT,"fatorPoseDk9 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO9\b",KT))==2,"preload triplo9")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not any((copia/f"dk9_{p}.png").exists() for p in poses),"sombra sem duplicar dk9_* desta leva")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 77" in wf and "esperado: 7411" in wf,"workflow 77/7411")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==77 and total==7411,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.319.0"' in c3,"3ds 0.319.0 sem slot declarado")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.215.0"' in cr and cr.count('"2.215.0"')>=154,"r36s 2.215.0 pinos")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
