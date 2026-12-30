#!/usr/bin/env python3
"""Teste host triplo16 PV 2026-12-28 (Mobile 0.458.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv16_{p}"')==1,f"pv16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 174->150")
ok("TRIPLO16_PV_2026_12_28" in KT and '"0.458.0"' in KT,"versao 0.458.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 521" in g and 'versionName = "0.458.0"' in g,"gradle 521")
m=re.search(r"private fun fatorPosePv1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv16 24 entradas")
ok("fatorPoseJ1620261228(pose) ?:\n        fatorPosePv1620261228(pose) ?:\n        1f" in KT,"fatorPosePv16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_PV\b",KT))==2,"preload triplo16 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv16_*.png")))==24,"pv 24 pv16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv16_*.png")),"sombra sem duplicar pv16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 100" in wf and "esperado: 9283" in wf and "PV 682 PNGs" in wf,"workflow 100/9283 pv 682")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==100 and total==9283,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.433.0"' in c3 and "FR_XPV8_23 2473" in c3 and "EXTRA_EQ[2168]" in c3 and "extraPv8=carregarAtlas(extra_pv8_t3x," in c3 and "atlasResidente[11]&&!extraPv8" in c3,"3ds 0.433.0 atlas extra_pv8 dono 11")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.321.0"' in cr and "#define NPOSE 1854" in cr and "#define TEX_MAX 2177" in cr and cr.count("POSE_XPV16_")>=24,"r36s 2.321.0 POSE_XPV16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==150,f"blend PV {_blend}==150")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
