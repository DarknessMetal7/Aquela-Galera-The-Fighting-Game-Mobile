#!/usr/bin/env python3
"""Teste host triplo17 Jao 2026-12-28 (Mobile 0.468.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j17_{p}"')==1,f"j17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 154->130")
ok("TRIPLO17_JAO_2026_12_28" in KT and '"0.468.0"' in KT,"versao 0.468.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 531" in g and 'versionName = "0.468.0"' in g,"gradle 531")
m=re.search(r"private fun fatorPoseJ1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ17 24 entradas")
ok("fatorPoseGl1720261228(pose) ?:\n        fatorPoseJ1720261228(pose) ?:\n        1f" in KT,"fatorPoseJ17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_JAO\b",KT))==2,"preload triplo17 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j17_*.png")))==24,"joao 24 j17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j17_*.png")),"sombra sem duplicar j17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9523" in wf and "Jao 706 PNGs" in wf,"workflow 103/9523 jao 706")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9523,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.443.0"' in c3 and "FR_XJ10_23 2713" in c3 and "EXTRA_EQ[2408]" in c3 and "extraJao10=carregarAtlas(extra_jao10_t3x," in c3 and "atlasResidente[7]&&!extraJao10" in c3,"3ds 0.443.0 atlas extra_jao10 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.331.0"' in cr and "#define NPOSE 2094" in cr and "#define TEX_MAX 2441" in cr and cr.count("POSE_XJ17_")>=24,"r36s 2.331.0 POSE_XJ17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==130,f"blend Jao {_blend}==130")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
