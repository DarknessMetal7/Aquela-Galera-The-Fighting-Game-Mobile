#!/usr/bin/env python3
"""Teste host triplo17 Rafael 2026-12-28 (Mobile 0.466.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf17_{p}"')==1,f"rf17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 186->162")
ok("TRIPLO17_RAFAEL_2026_12_28" in KT and '"0.466.0"' in KT,"versao 0.466.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 529" in g and 'versionName = "0.466.0"' in g,"gradle 529")
m=re.search(r"private fun fatorPoseRf1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf17 24 entradas")
ok("fatorPoseSo1720261228(pose) ?:\n        fatorPoseRf1720261228(pose) ?:\n        1f" in KT,"fatorPoseRf17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_RAFAEL\b",KT))==2,"preload triplo17 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf17_*.png")))==24,"rafael 24 rf17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf17_*.png")),"sombra sem duplicar rf17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9475" in wf and "Rafael 706 PNGs" in wf,"workflow 103/9475 rafael 706")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9475,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.441.0"' in c3 and "FR_XR9_23 2665" in c3 and "EXTRA_EQ[2360]" in c3 and "extraRafael9=carregarAtlas(extra_rafael9_t3x," in c3 and "atlasResidente[9]&&!extraRafael9" in c3,"3ds 0.441.0 atlas extra_rafael9 dono 9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.329.0"' in cr and "#define NPOSE 2046" in cr and "#define TEX_MAX 2393" in cr and cr.count("POSE_XRF17_")>=24,"r36s 2.329.0 POSE_XRF17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==162,f"blend Rafael {_blend}==162")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
