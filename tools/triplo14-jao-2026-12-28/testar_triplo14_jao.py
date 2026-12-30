#!/usr/bin/env python3
"""Teste host triplo14 Jao 2026-12-28 (Mobile 0.435.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j14_{p}"')==1,f"j14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 226->202")
ok("TRIPLO14_JAO_2026_12_28" in KT and '"0.435.0"' in KT,"versao 0.435.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 498" in g and 'versionName = "0.435.0"' in g,"gradle 498")
m=re.search(r"private fun fatorPoseJ1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ14 24 entradas")
ok("fatorPoseGl1420261228(pose) ?:\n        fatorPoseJ1420261228(pose) ?:\n        1f" in KT,"fatorPoseJ14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_JAO\b",KT))==2,"preload triplo14 joao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j14_*.png")))==24,"joao 24 j14_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/joao/skin1").glob("j14_*.png")))==24,"joao 24 j14_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 93" in wf and "esperado: 8731" in wf,"workflow 93/8731")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==93 and total==8731,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.410.0"' in c3 and "FR_XJ7_23 1921" in c3 and "EXTRA_EQ[1616]" in c3 and "extraJao7=carregarAtlas(extra_jao7_t3x," in c3,"3ds 0.410.0 atlas extra_jao7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.298.0"' in cr and "#define NPOSE 1302" in cr and cr.count("POSE_XJ14_")>=24,"r36s 2.298.0 POSE_XJ14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==202,f"blend Jao {_blend}==202")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
