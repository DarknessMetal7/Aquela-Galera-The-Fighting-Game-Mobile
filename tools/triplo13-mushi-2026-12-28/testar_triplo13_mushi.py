#!/usr/bin/env python3
"""Teste host triplo13 Mushi 2026-12-28 (Mobile 0.420.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu13_{p}"')==1,f"mu13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 161->137")
ok("TRIPLO13_MUSHI_2026_12_28" in KT and '"0.420.0"' in KT,"versao 0.420.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 483" in g and 'versionName = "0.420.0"' in g,"gradle 483")
m=re.search(r"private fun fatorPoseMu1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu13 24 entradas")
ok("fatorPoseP1320261228(pose) ?:\n        fatorPoseMu1320261228(pose) ?:\n        1f" in KT,"fatorPoseMu13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_MUSHI\b",KT))==2,"preload triplo13 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu13_*.png")))==24,"mushi 24 mu13_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu13_*.png")),"sombra sem duplicar mu13_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8371" in wf,"workflow 89/8371")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8371,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.395.0"' in c3 and "FR_XM5_23 1561" in c3 and "EXTRA_EQ[1256]" in c3 and "extraMushi5=carregarAtlas(extra_mushi5_t3x," in c3,"3ds 0.395.0 atlas extra_mushi5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.283.0"' in cr and "#define NPOSE 942" in cr and cr.count("POSE_XMU13_")>=24,"r36s 2.283.0 POSE_XMU13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==137,f"blend Mushi {_blend}==137")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
