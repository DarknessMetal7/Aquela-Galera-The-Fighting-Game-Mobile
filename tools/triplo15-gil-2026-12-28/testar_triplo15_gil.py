#!/usr/bin/env python3
"""Teste host triplo15 Gil 2026-12-28 (Mobile 0.445.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl15_{p}"')==1,f"gl15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 210->186")
ok("TRIPLO15_GIL_2026_12_28" in KT and '"0.445.0"' in KT,"versao 0.445.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 508" in g and 'versionName = "0.445.0"' in g,"gradle 508")
m=re.search(r"private fun fatorPoseGl1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl15 24 entradas")
ok("fatorPoseRf1520261228(pose) ?:\n        fatorPoseGl1520261228(pose) ?:\n        1f" in KT,"fatorPoseGl15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_GIL\b",KT))==2,"preload triplo15 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl15_*.png")))==24,"gil 24 gl15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl15_*.png")),"sombra sem duplicar gl15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 97" in wf and "esperado: 8971" in wf and "Gil 658 PNGs" in wf,"workflow 97/8971 gil 658")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==97 and total==8971,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.420.0"' in c3 and "FR_XG7_23 2161" in c3 and "EXTRA_EQ[1856]" in c3 and "extraGil7=carregarAtlas(extra_gil7_t3x," in c3 and "atlasResidente[10]&&!extraGil7" in c3 and "frame<2114?frame-2090:frame<2138?frame-2114:frame-2138" in c3,"3ds 0.420.0 atlas extra_gil7 dono 10 + correcao cadeia Sombra")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.308.0"' in cr and "#define NPOSE 1542" in cr and "#define TEX_MAX 1841" in cr and cr.count("POSE_XGL15_")>=24,"r36s 2.308.0 POSE_XGL15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==186,f"blend Gil {_blend}==186")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
