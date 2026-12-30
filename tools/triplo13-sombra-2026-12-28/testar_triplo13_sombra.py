#!/usr/bin/env python3
"""Teste host triplo13 Sombra 2026-12-28 (Mobile 0.421.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so13_{p}"')==1,f"so13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 81->57")
ok("TRIPLO13_SOMBRA_2026_12_28" in KT and '"0.421.0"' in KT,"versao 0.421.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 484" in g and 'versionName = "0.421.0"' in g,"gradle 484")
m=re.search(r"private fun fatorPoseSo1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo13 24 entradas")
ok("fatorPoseMu1320261228(pose) ?:\n        fatorPoseSo1320261228(pose) ?:\n        1f" in KT,"fatorPoseSo13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_SOMBRA\b",KT))==2,"preload triplo13 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so13_*.png")))==24,"sombra 24 so13_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("so13_*.png")))==24,"sombra 24 so13_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8395" in wf,"workflow 89/8395")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8395,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.396.0"' in c3 and "FR_XS7_23 1585" in c3 and "EXTRA_EQ[1280]" in c3 and "extraSombra7=carregarAtlas(extra_sombra7_t3x," in c3,"3ds 0.396.0 atlas extra_sombra7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.284.0"' in cr and "#define NPOSE 966" in cr and cr.count("POSE_XSO13_")>=24,"r36s 2.284.0 POSE_XSO13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==57,f"blend Sombra {_blend}==57")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
