#!/usr/bin/env python3
"""Teste host triplo14 Alex 2026-12-28 (Mobile 0.429.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a14_{p}"')==1,f"a14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 289->265")
ok("TRIPLO14_ALEX_2026_12_28" in KT and '"0.429.0"' in KT,"versao 0.429.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 492" in g and 'versionName = "0.429.0"' in g,"gradle 492")
m=re.search(r"private fun fatorPoseA1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA14 24 entradas")
ok("fatorPoseA1420261228(pose) ?:\n        1f" in KT,"fatorPoseA14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_ALEX\b",KT))==2,"preload triplo14")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a14_*.png")))==24,"alex 24 a14_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a14_*.png")),"sombra sem duplicar a14_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 91" in wf and "esperado: 8587" in wf,"workflow 91/8587")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==91 and total==8587,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.404.0"' in c3 and "FR_XA7_23 1777" in c3 and "EXTRA_EQ[1472]" in c3 and "extraAlex7=carregarAtlas(extra_alex7_t3x," in c3,"3ds 0.404.0 atlas extra_alex7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.292.0"' in cr and "#define NPOSE 1158" in cr and cr.count("POSE_XA14_")>=24,"r36s 2.292.0 POSE_XA14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("a_b_',b)) for n,b in _clips if "ALEX" in n)
ok(_blend==265,f"blend Alex {_blend}==265")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
