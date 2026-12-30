#!/usr/bin/env python3
"""Teste host triplo13 Rafael 2026-12-28 (Mobile 0.422.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf13_{p}"')==1,f"rf13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 282->258")
ok("TRIPLO13_RAFAEL_2026_12_28" in KT and '"0.422.0"' in KT,"versao 0.422.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 485" in g and 'versionName = "0.422.0"' in g,"gradle 485")
m=re.search(r"private fun fatorPoseRf1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf13 24 entradas")
ok("fatorPoseSo1320261228(pose) ?:\n        fatorPoseRf1320261228(pose) ?:\n        1f" in KT,"fatorPoseRf13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_RAFAEL\b",KT))==2,"preload triplo13 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf13_*.png")))==24,"rafael 24 rf13_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/rafael/skin1").glob("rf13_*.png")))==24,"rafael 24 rf13_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8419" in wf,"workflow 89/8419")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8419,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.397.0"' in c3 and "FR_XR5_23 1609" in c3 and "EXTRA_EQ[1304]" in c3 and "extraRafael5=carregarAtlas(extra_rafael5_t3x," in c3,"3ds 0.397.0 atlas extra_rafael5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.285.0"' in cr and "#define NPOSE 990" in cr and cr.count("POSE_XRF13_")>=24,"r36s 2.285.0 POSE_XRF13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==258,f"blend Rafael {_blend}==258")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
