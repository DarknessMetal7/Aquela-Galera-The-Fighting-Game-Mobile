#!/usr/bin/env python3
"""Teste host triplo13 Gil 2026-12-28 (Mobile 0.423.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl13_{p}"')==1,f"gl13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 258->234")
ok("TRIPLO13_GIL_2026_12_28" in KT and '"0.423.0"' in KT,"versao 0.423.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 486" in g and 'versionName = "0.423.0"' in g,"gradle 486")
m=re.search(r"private fun fatorPoseGl1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl13 24 entradas")
ok("fatorPoseRf1320261228(pose) ?:\n        fatorPoseGl1320261228(pose) ?:\n        1f" in KT,"fatorPoseGl13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_GIL\b",KT))==2,"preload triplo13 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl13_*.png")))==24,"gil 24 gl13_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/gil/skin1").glob("gl13_*.png")))==24,"gil 24 gl13_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8443" in wf,"workflow 89/8443")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8443,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.398.0"' in c3 and "FR_XG5_23 1633" in c3 and "EXTRA_EQ[1328]" in c3 and "extraGil5=carregarAtlas(extra_gil5_t3x," in c3,"3ds 0.398.0 atlas extra_gil5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.286.0"' in cr and "#define NPOSE 1014" in cr and cr.count("POSE_XGL13_")>=24,"r36s 2.286.0 POSE_XGL13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==234,f"blend Gil {_blend}==234")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
