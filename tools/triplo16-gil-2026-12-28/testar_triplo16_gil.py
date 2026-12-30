#!/usr/bin/env python3
"""Teste host triplo16 Gil 2026-12-28 (Mobile 0.456.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl16_{p}"')==1,f"gl16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 186->162")
ok("TRIPLO16_GIL_2026_12_28" in KT and '"0.456.0"' in KT,"versao 0.456.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 519" in g and 'versionName = "0.456.0"' in g,"gradle 519")
m=re.search(r"private fun fatorPoseGl1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl16 24 entradas")
ok("fatorPoseRf1620261228(pose) ?:\n        fatorPoseGl1620261228(pose) ?:\n        1f" in KT,"fatorPoseGl16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_GIL\b",KT))==2,"preload triplo16 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl16_*.png")))==24,"gil 24 gl16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl16_*.png")),"sombra sem duplicar gl16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9235" in wf and "Gil 682 PNGs" in wf,"workflow 99/9235 gil 682")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9235,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.431.0"' in c3 and "FR_XG8_23 2425" in c3 and "EXTRA_EQ[2120]" in c3 and "extraGil8=carregarAtlas(extra_gil8_t3x," in c3 and "atlasResidente[10]&&!extraGil8" in c3,"3ds 0.431.0 atlas extra_gil8 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.319.0"' in cr and "#define NPOSE 1806" in cr and "#define TEX_MAX 2129" in cr and cr.count("POSE_XGL16_")>=24,"r36s 2.319.0 POSE_XGL16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==162,f"blend Gil {_blend}==162")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
