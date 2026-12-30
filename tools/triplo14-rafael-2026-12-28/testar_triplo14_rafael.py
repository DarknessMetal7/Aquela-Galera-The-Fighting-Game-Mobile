#!/usr/bin/env python3
"""Teste host triplo14 Rafael 2026-12-28 (Mobile 0.433.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf14_{p}"')==1,f"rf14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 258->234")
ok("TRIPLO14_RAFAEL_2026_12_28" in KT and '"0.433.0"' in KT,"versao 0.433.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 496" in g and 'versionName = "0.433.0"' in g,"gradle 496")
m=re.search(r"private fun fatorPoseRf1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf14 24 entradas")
ok("fatorPoseSo1420261228(pose) ?:\n        fatorPoseRf1420261228(pose) ?:\n        1f" in KT,"fatorPoseRf14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_RAFAEL\b",KT))==2,"preload triplo14 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf14_*.png")))==24,"rafael 24 rf14_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/rafael/skin1").glob("rf14_*.png")))==24,"rafael 24 rf14_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 92" in wf and "esperado: 8683" in wf,"workflow 92/8683")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==92 and total==8683,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.408.0"' in c3 and "FR_XR6_23 1873" in c3 and "EXTRA_EQ[1568]" in c3 and "extraRafael6=carregarAtlas(extra_rafael6_t3x," in c3,"3ds 0.408.0 atlas extra_rafael6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.296.0"' in cr and "#define NPOSE 1254" in cr and cr.count("POSE_XRF14_")>=24,"r36s 2.296.0 POSE_XRF14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==234,f"blend Rafael {_blend}==234")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
