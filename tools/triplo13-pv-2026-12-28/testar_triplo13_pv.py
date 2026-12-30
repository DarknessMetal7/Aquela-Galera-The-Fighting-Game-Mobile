#!/usr/bin/env python3
"""Teste host triplo13 PV 2026-12-28 (Mobile 0.425.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv13_{p}"')==1,f"pv13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 246->222")
ok("TRIPLO13_PV_2026_12_28" in KT and '"0.425.0"' in KT,"versao 0.425.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 488" in g and 'versionName = "0.425.0"' in g,"gradle 488")
m=re.search(r"private fun fatorPosePv1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv13 24 entradas")
ok("fatorPoseJ1320261228(pose) ?:\n        fatorPosePv1320261228(pose) ?:\n        1f" in KT,"fatorPosePv13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_PV\b",KT))==2,"preload triplo13 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv13_*.png")))==24,"pv 24 pv13_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/pv/skin1").glob("pv13_*.png")))==24,"pv 24 pv13_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8491" in wf,"workflow 89/8491")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8491,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.400.0"' in c3 and "FR_XPV5_23 1681" in c3 and "EXTRA_EQ[1376]" in c3 and "extraPv5=carregarAtlas(extra_pv5_t3x," in c3,"3ds 0.400.0 atlas extra_pv5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.288.0"' in cr and "#define NPOSE 1062" in cr and cr.count("POSE_XPV13_")>=24,"r36s 2.288.0 POSE_XPV13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==222,f"blend PV {_blend}==222")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
