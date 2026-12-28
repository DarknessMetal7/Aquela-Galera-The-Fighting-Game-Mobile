#!/usr/bin/env python3
"""Teste host triplo11 Gil 2026-12-27 (Mobile 0.401.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl11_{p}"')==1,f"gl11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 306->282")
ok("TRIPLO11_GIL_2026_12_27" in KT and '"0.401.0"' in KT,"versao 0.401.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 464" in g and 'versionName = "0.401.0"' in g,"gradle 464")
m=re.search(r"private fun fatorPoseGl1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl11 24 entradas")
ok("fatorPoseGl1120261227(pose) ?:\n        1f" in KT,"fatorPoseGl11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_GIL\b",KT))==2,"preload triplo11 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(not list(copia.glob("gl11_*.png")),"guigo sem duplicar gl11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 84" in wf and "esperado: 7915" in wf and "Gil 562 PNGs" in wf and "Rafael 562 PNGs" in wf and "Sombra 742 PNGs" in wf,"workflow 84/7915")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==84 and total==7915,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.376.0"' in c3 and "FR_XG3_23 1105" in c3 and "EXTRA_EQ[800]" in c3 and "extraGil3=carregarAtlas(extra_gil3_t3x," in c3,"3ds 0.376.0 atlas extra_gil3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.264.0"' in cr and "#define NPOSE 486" in cr and cr.count("POSE_XGL11_")>=24,"r36s 2.264.0 POSE_XGL11")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("g2_b_',b)) for n,b in _clips if "_GIL" in n)
ok(_blend==282,f"blend Gil {_blend}==282")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
