#!/usr/bin/env python3
"""Teste host triplo11 Mushi 2026-12-27 (Mobile 0.398.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu11_{p}"')==1,f"mu11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 209->185")
ok("TRIPLO11_MUSHI_2026_12_27" in KT and '"0.398.0"' in KT,"versao 0.398.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 461" in g and 'versionName = "0.398.0"' in g,"gradle 461")
m=re.search(r"private fun fatorPoseMu1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu11 24 entradas")
ok("fatorPoseMu1120261227(pose) ?:\n        1f" in KT,"fatorPoseMu11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_MUSHI\b",KT))==2,"preload triplo11 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("mu11_*.png")),"sombra sem duplicar mu11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 82" in wf and "esperado: 7843" in wf,"workflow 82/7843")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==82 and total==7843,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok("extraAlex4=carregarAtlas(extra_alex4_t3x," in c3 and '#define VERSAO_JOGO "0.373.0"' in c3 and "FR_XM3_23 1033" in c3 and "EXTRA_EQ[728]" in c3,"3ds 0.373.0 atlas extra_mushi3 + extraAlex4 corrigido")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.261.0"' in cr and "#define NPOSE 414" in cr and cr.count("POSE_XMU11_")>=24,"r36s 2.261.0 POSE_XMU11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(m2_b_[^"]+)"',b).__len__() for n,b in _clips if "MUSHI" in n)
ok(_blend==185,f"blend Mushi {_blend}==185")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
