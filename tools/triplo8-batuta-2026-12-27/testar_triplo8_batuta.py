#!/usr/bin/env python3
"""Teste host triplo8 Batuta 2026-12-27 (Mobile 0.326.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt8_{p}"')>=1,f"bt8_{p} no clip")
 ms=re.findall(rf'QuadroAnim\("bt8_{p}", \d+([^)]*\)(?:\.copy\([^)]*\))?)',KT)
 ok(ms and all("hit =" not in x and "hit=" not in x for x in ms),f"bt8_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 397->373")
ok("TRIPLO8_BATUTA_2026_12_27" in KT and '"0.326.0"' in KT,"versao 0.326.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 389" in g and 'versionName = "0.326.0"' in g,"gradle 389")
m=re.search(r"private fun fatorPoseBt8Batuta20261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt8 24 entradas")
ok("fatorPoseBt8Batuta20261227(pose) ?:\n        fatorPoseBt7Batuta20261227(pose) ?:" in KT,"fatorPoseBt8 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO8_BATUTA\b",KT))==2,"preload triplo8 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not any((copia/f"bt8_{p}.png").exists() for p in poses),"sombra sem duplicar bt8_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 75" in wf and "esperado: 7171" in wf,"workflow 75/7171")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==75 and total==7171,f"zips {len(zips)}/{total}")
rod=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(rod.glob("*.png")))==747,"rodolpho 747 sprites")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.305.0"' in c3 and "TRIPLO8_BATUTA_2026_12_27" in c3,"3ds 0.305.0 sem slot declarado")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.205.0"' in cr and cr.count('strcmp(VERSAO,"2.205.0")')==154,"r36s 2.205.0 pinos")
par=json.loads((Path(__file__).parent/"paridade-r36s.json").read_text())
ok(len(par)==24,"r36s 24/24 slots")
r36rod=Path.home()/"workspace/r36s-ports/aquela-galera/gamedata/sprites/rodolpho/skin1"
ok(len(list(r36rod.glob("*.png")))==187,"r36s rodolpho segue 187 PNG")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
