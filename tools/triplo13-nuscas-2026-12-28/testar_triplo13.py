#!/usr/bin/env python3
"""Teste host triplo13 Nuscas 2026-12-28 (Mobile 0.417.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n13_{p}"')==1,f"n13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 321->297")
ok("TRIPLO13_NUSCAS_2026_12_28" in KT and '"0.417.0"' in KT,"versao 0.417.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 480" in g and 'versionName = "0.417.0"' in g,"gradle 480")
m=re.search(r"private fun fatorPoseN1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN13 24 entradas")
ok("fatorPoseBt1320261228(pose) ?:\n        fatorPoseN1320261228(pose) ?:\n        1f" in KT,"fatorPoseN13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_NUSCAS\b",KT))==2,"preload triplo13 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n13_*.png")))==24,"nuscas 24 n13_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n13_*.png")),"sombra sem duplicar n13_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 88" in wf and "esperado: 8299" in wf,"workflow 88/8299")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==88 and total==8299,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.392.0"' in c3 and "FR_XN5_23 1489" in c3 and "EXTRA_EQ[1184]" in c3 and "extraNuscas5=carregarAtlas(extra_nuscas5_t3x," in c3,"3ds 0.392.0 atlas extra_nuscas5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.280.0"' in cr and "#define NPOSE 870" in cr and cr.count("POSE_XN13_")>=24,"r36s 2.280.0 POSE_XN13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("u_b_',b)) for n,b in _clips if "NUSCAS" in n)
ok(_blend==297,f"blend Nuscas {_blend}==297")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
