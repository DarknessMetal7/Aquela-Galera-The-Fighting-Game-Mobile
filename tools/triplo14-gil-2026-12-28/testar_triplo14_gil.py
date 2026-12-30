#!/usr/bin/env python3
"""Teste host triplo14 Gil 2026-12-28 (Mobile 0.434.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl14_{p}"')==1,f"gl14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 234->210")
ok("TRIPLO14_GIL_2026_12_28" in KT and '"0.434.0"' in KT,"versao 0.434.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 497" in g and 'versionName = "0.434.0"' in g,"gradle 497")
m=re.search(r"private fun fatorPoseGl1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl14 24 entradas")
ok("fatorPoseRf1420261228(pose) ?:\n        fatorPoseGl1420261228(pose) ?:\n        1f" in KT,"fatorPoseGl14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_GIL\b",KT))==2,"preload triplo14 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl14_*.png")))==24,"gil 24 gl14_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/gil/skin1").glob("gl14_*.png")))==24,"gil 24 gl14_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 92" in wf and "esperado: 8707" in wf,"workflow 92/8707")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==92 and total==8707,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.409.0"' in c3 and "FR_XG6_23 1897" in c3 and "EXTRA_EQ[1592]" in c3 and "extraGil6=carregarAtlas(extra_gil6_t3x," in c3,"3ds 0.409.0 atlas extra_gil6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.297.0"' in cr and "#define NPOSE 1278" in cr and cr.count("POSE_XGL14_")>=24,"r36s 2.297.0 POSE_XGL14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==210,f"blend Gil {_blend}==210")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
