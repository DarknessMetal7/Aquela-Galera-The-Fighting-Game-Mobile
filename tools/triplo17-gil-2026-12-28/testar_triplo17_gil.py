#!/usr/bin/env python3
"""Teste host triplo17 Gil 2026-12-28 (Mobile 0.467.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl17_{p}"')==1,f"gl17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 162->138")
ok("TRIPLO17_GIL_2026_12_28" in KT and '"0.467.0"' in KT,"versao 0.467.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 530" in g and 'versionName = "0.467.0"' in g,"gradle 530")
m=re.search(r"private fun fatorPoseGl1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl17 24 entradas")
ok("fatorPoseRf1720261228(pose) ?:\n        fatorPoseGl1720261228(pose) ?:\n        1f" in KT,"fatorPoseGl17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_GIL\b",KT))==2,"preload triplo17 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl17_*.png")))==24,"gil 24 gl17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl17_*.png")),"sombra sem duplicar gl17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9499" in wf and "Gil 706 PNGs" in wf,"workflow 103/9499 gil 706")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9499,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.442.0"' in c3 and "FR_XG9_23 2689" in c3 and "EXTRA_EQ[2384]" in c3 and "extraGil9=carregarAtlas(extra_gil9_t3x," in c3 and "atlasResidente[10]&&!extraGil9" in c3,"3ds 0.442.0 atlas extra_gil9 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.330.0"' in cr and "#define NPOSE 2070" in cr and "#define TEX_MAX 2417" in cr and cr.count("POSE_XGL17_")>=24,"r36s 2.330.0 POSE_XGL17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==138,f"blend Gil {_blend}==138")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
