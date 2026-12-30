#!/usr/bin/env python3
"""Teste host triplo13 Batuta 2026-12-28 (Mobile 0.416.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt13_{p}"')==1,f"bt13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 276->252")
ok("TRIPLO13_BATUTA_2026_12_28" in KT and '"0.416.0"' in KT,"versao 0.416.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 479" in g and 'versionName = "0.416.0"' in g,"gradle 479")
m=re.search(r"private fun fatorPoseBt1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt13 24 entradas")
ok("fatorPoseBt1320261228(pose) ?:\n        1f" in KT,"fatorPoseBt13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_BATUTA\b",KT))==2,"preload triplo13 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt13_*.png")))==24,"rodolpho 24 bt13_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt13_*.png")),"sombra sem duplicar bt13_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 88" in wf and "esperado: 8275" in wf,"workflow 88/8275")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==88 and total==8275,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.391.0"' in c3 and "FR_XB7_23 1465" in c3 and "EXTRA_EQ[1160]" in c3 and "extraBatuta7=carregarAtlas(extra_batuta7_t3x," in c3,"3ds 0.391.0 atlas extra_batuta7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.279.0"' in cr and "#define NPOSE 846" in cr and cr.count("POSE_XB13_")>=24,"r36s 2.279.0 POSE_XB13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("v_b_',b)) for n,b in _clips if "BATUTA" in n)
ok(_blend==252,f"blend Batuta {_blend}==252")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
