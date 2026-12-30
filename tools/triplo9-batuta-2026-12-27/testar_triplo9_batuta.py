#!/usr/bin/env python3
"""Teste host triplo9 Batuta 2026-12-27 (Mobile 0.337.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt9_{p}"')>=1,f"bt9_{p} no clip")
 ms=re.findall(rf'QuadroAnim\("bt9_{p}", \d+([^)]*\)(?:\.copy\([^)]*\))?)',KT)
 ok(ms and all("hit =" not in x and "hit=" not in x for x in ms),f"bt9_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 373->349")
ok("TRIPLO9_BATUTA_2026_12_27" in KT and '"0.337.0"' in KT,"versao 0.337.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 400" in g and 'versionName = "0.337.0"' in g,"gradle 400")
m=re.search(r"private fun fatorPoseBt9Batuta20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt9 24 entradas")
ok("fatorPoseBt9Batuta20261227(pose) ?:\n        fatorPoseBt8Batuta20261227(pose) ?:" in KT,"fatorPoseBt9 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO9_BATUTA\b",KT))==2,"preload triplo9 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not any((copia/f"bt9_{p}.png").exists() for p in poses),"sombra sem duplicar bt9_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 77" in wf and "esperado: 7435" in wf,"workflow 77/7435")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==77 and total==7435,f"zips {len(zips)}/{total}")
rod=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(rod.glob("*.png")))==771,"rodolpho 771 sprites")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.321.0"' in c3 and "TRIPLO9_BATUTA_2026_12_27" in c3,"3ds 0.321.0 sem slot declarado")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.217.0"' in cr and cr.count('strcmp(VERSAO,"2.217.0")')==154,"r36s 2.217.0 pinos")
par=json.loads((Path(__file__).parent/"paridade-r36s.json").read_text())
ok(len(par)==24,"r36s 24/24 slots")
r36rod=Path.home()/"workspace/r36s-ports/aquela-galera/gamedata/sprites/rodolpho/skin1"
ok(len(list(r36rod.glob("*.png")))==187,"r36s rodolpho segue 187 PNG")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
