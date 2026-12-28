#!/usr/bin/env python3
"""Teste host triplo11 Batuta 2026-12-27 (Mobile 0.394.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt11_{p}"')==1,f"bt11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 324->300")
ok("TRIPLO11_BATUTA_2026_12_27" in KT and '"0.394.0"' in KT,"versao 0.394.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 457" in g and 'versionName = "0.394.0"' in g,"gradle 457")
m=re.search(r"private fun fatorPoseBt1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt11 24 entradas")
ok("fatorPoseBt1120261227(pose) ?:\n        1f" in KT,"fatorPoseBt11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_BATUTA\b",KT))==2,"preload triplo11 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("bt11_*.png")),"sombra sem duplicar bt11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 81" in wf and "esperado: 7747" in wf,"workflow 81/7747")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==81 and total==7747,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.369.0"' in c3 and "FR_XB5_23 937" in c3 and "EXTRA_EQ[632]" in c3,"3ds 0.369.0 atlas extra_batuta5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.257.0"' in cr and "#define NPOSE 318" in cr and cr.count("POSE_XB11_")>=24,"r36s 2.257.0 POSE_XB11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(v_b_[^"]+)"',b).__len__() for n,b in _clips if "BATUTA" in n)
ok(_blend==300,f"blend Batuta {_blend}==300")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
