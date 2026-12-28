#!/usr/bin/env python3
"""Teste host triplo11 Nuscas 2026-12-27 (Mobile 0.395.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n11_{p}"')==1,f"n11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 369->345")
ok("TRIPLO11_NUSCAS_2026_12_27" in KT and '"0.395.0"' in KT,"versao 0.395.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 458" in g and 'versionName = "0.395.0"' in g,"gradle 458")
m=re.search(r"private fun fatorPoseN1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN11 24 entradas")
ok("fatorPoseN1120261227(pose) ?:\n        1f" in KT,"fatorPoseN11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_NUSCAS\b",KT))==2,"preload triplo11 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("n11_*.png")),"sombra sem duplicar n11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 82" in wf and "esperado: 7771" in wf,"workflow 82/7771")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==82 and total==7771,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.370.0"' in c3 and "FR_XN3_23 961" in c3 and "EXTRA_EQ[656]" in c3,"3ds 0.370.0 atlas extra_nuscas3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.258.0"' in cr and "#define NPOSE 342" in cr and cr.count("POSE_XN11_")>=24,"r36s 2.258.0 POSE_XN11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(u_b_[^"]+)"',b).__len__() for n,b in _clips if "NUSCAS" in n)
ok(_blend==345,f"blend Nuscas {_blend}==345")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
