#!/usr/bin/env python3
"""Teste host triplo14 Nuscas 2026-12-28 (Mobile 0.428.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n14_{p}"')==1,f"n14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 297->273")
ok("TRIPLO14_DARKNESS_2026_12_28" in KT and '"0.428.0"' in KT,"versao 0.428.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 491" in g and 'versionName = "0.428.0"' in g,"gradle 491")
m=re.search(r"private fun fatorPoseN1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN14 24 entradas")
ok("fatorPoseN1420261228(pose) ?:\n        1f" in KT,"fatorPoseN14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_NUSCAS\b",KT))==2,"preload triplo14")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n14_*.png")))==24,"nuscas 24 n14_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n14_*.png")),"sombra sem duplicar n14_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 90" in wf and "esperado: 8563" in wf,"workflow 88/8251")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==90 and total==8563,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.403.0"' in c3 and "FR_XN6_23 1753" in c3 and "EXTRA_EQ[1448]" in c3 and "extraNuscas6=carregarAtlas(extra_nuscas6_t3x," in c3,"3ds 0.403.0 atlas extra_nuscas6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.291.0"' in cr and "#define NPOSE 1134" in cr and cr.count("POSE_XN14_")>=24,"r36s 2.291.0 POSE_XN14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("u_b_',b)) for n,b in _clips if "NUSCAS" in n)
ok(_blend==273,f"blend Nuscas {_blend}==273")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
