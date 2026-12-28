#!/usr/bin/env python3
"""Teste host triplo11 Darkness 2026-12-27 (Mobile 0.393.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk11_{p}"')==1,f"dk11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 345->321")
ok("TRIPLO11_DARKNESS_2026_12_27" in KT and '"0.393.0"' in KT,"versao 0.393.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 456" in g and 'versionName = "0.393.0"' in g,"gradle 456")
m=re.search(r"private fun fatorPoseDk1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk11 24 entradas")
ok("fatorPoseDk1120261227(pose) ?:\n        1f" in KT,"fatorPoseDk11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11\b",KT))==2,"preload triplo11")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("dk11_*.png")),"sombra sem duplicar dk11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 81" in wf and "esperado: 7723" in wf,"workflow 81/7723")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==81 and total==7723,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.368.0"' in c3 and "FR_XD5_23 913" in c3 and "EXTRA_EQ[608]" in c3,"3ds 0.368.0 atlas extra_darkness5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.256.0"' in cr and "#define NPOSE 294" in cr and cr.count("POSE_XD11_")>=24,"r36s 2.256.0 POSE_XD11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(w_b_[^"]+)"',b).__len__() for n,b in _clips if n.endswith("_DARKNESS") or n.startswith("CLIP_GARRA") or n=="CLIP_TELEPORTE_SOMBRIO")
ok(_blend==321,f"blend Darkness {_blend}==321")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
