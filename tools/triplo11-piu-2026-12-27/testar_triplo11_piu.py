#!/usr/bin/env python3
"""Teste host triplo11 Piu 2026-12-27 (Mobile 0.397.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p11_{p}"')==1,f"p11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 306->282")
ok("TRIPLO11_PIU_2026_12_27" in KT and '"0.397.0"' in KT,"versao 0.397.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 460" in g and 'versionName = "0.397.0"' in g,"gradle 460")
m=re.search(r"private fun fatorPoseP1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP11 24 entradas")
ok("fatorPoseP1120261227(pose) ?:\n        1f" in KT,"fatorPoseP11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_PIU\b",KT))==2,"preload triplo11 piu")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("p11_*.png")),"sombra sem duplicar p11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 82" in wf and "esperado: 7819" in wf,"workflow 82/7819")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==82 and total==7819,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.372.0"' in c3 and "FR_XP4_23 1009" in c3 and "EXTRA_EQ[704]" in c3,"3ds 0.372.0 atlas extra_piu4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.260.0"' in cr and "#define NPOSE 390" in cr and cr.count("POSE_XP11_")>=24,"r36s 2.260.0 POSE_XP11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(p_b_[^"]+)"',b).__len__() for n,b in _clips if "PIU" in n)
ok(_blend==282,f"blend Piu {_blend}==282")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
