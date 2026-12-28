#!/usr/bin/env python3
"""Teste host triplo11 PV 2026-12-27 (Mobile 0.403.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv11_{p}"')==1,f"pv11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 294->270")
ok("TRIPLO11_PV_2026_12_27" in KT and '"0.403.0"' in KT,"versao 0.403.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 466" in g and 'versionName = "0.403.0"' in g,"gradle 466")
m=re.search(r"private fun fatorPosePv1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv11 24 entradas")
ok("fatorPosePv1120261227(pose) ?:\n        1f" in KT,"fatorPosePv11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_PV\b",KT))==2,"preload triplo11 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(not list(copia.glob("pv11_*.png")),"guigo sem duplicar pv11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 84" in wf and "esperado: 7963" in wf and "PV 562 PNGs" in wf and "Jao 562 PNGs" in wf and "Sombra 742 PNGs" in wf,"workflow 84/7963")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==84 and total==7963,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.378.0"' in c3 and "FR_XPV3_23 1153" in c3 and "EXTRA_EQ[848]" in c3 and "extraPv3=carregarAtlas(extra_pv3_t3x," in c3,"3ds 0.378.0 atlas extra_pv3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.266.0"' in cr and "#define NPOSE 534" in cr and cr.count("POSE_XPV11_")>=24,"r36s 2.266.0 POSE_XPV11")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("pv2_b_',b)) for n,b in _clips if n.endswith("_PV"))
ok(_blend==270,f"blend PV {_blend}==270")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
