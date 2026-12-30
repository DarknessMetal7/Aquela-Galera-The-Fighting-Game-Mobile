#!/usr/bin/env python3
"""Teste host triplo15 Rafael 2026-12-28 (Mobile 0.444.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf15_{p}"')==1,f"rf15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 234->210")
ok("TRIPLO15_RAFAEL_2026_12_28" in KT and '"0.444.0"' in KT,"versao 0.444.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 507" in g and 'versionName = "0.444.0"' in g,"gradle 507")
m=re.search(r"private fun fatorPoseRf1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf15 24 entradas")
ok("fatorPoseSo1520261228(pose) ?:\n        fatorPoseRf1520261228(pose) ?:\n        1f" in KT,"fatorPoseRf15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_RAFAEL\b",KT))==2,"preload triplo15 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf15_*.png")))==24,"rafael 24 rf15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf15_*.png")),"sombra sem duplicar rf15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 96" in wf and "esperado: 8947" in wf and "Rafael 658 PNGs" in wf,"workflow 96/8947 rafael 658")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==96 and total==8947,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.419.0"' in c3 and "FR_XR7_23 2137" in c3 and "EXTRA_EQ[1832]" in c3 and "extraRafael7=carregarAtlas(extra_rafael7_t3x," in c3 and "atlasResidente[9]&&!extraRafael7" in c3,"3ds 0.419.0 atlas extra_rafael7 dono 9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.307.0"' in cr and "#define NPOSE 1518" in cr and "#define TEX_MAX 1817" in cr and cr.count("POSE_XRF15_")>=24,"r36s 2.307.0 POSE_XRF15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==210,f"blend Rafael {_blend}==210")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
