#!/usr/bin/env python3
"""Teste host triplo17 PV 2026-12-28 (Mobile 0.469.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv17_{p}"')==1,f"pv17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 150->126")
ok("TRIPLO17_PV_2026_12_28" in KT and '"0.469.0"' in KT,"versao 0.469.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 532" in g and 'versionName = "0.469.0"' in g,"gradle 532")
m=re.search(r"private fun fatorPosePv1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv17 24 entradas")
ok("fatorPoseJ1720261228(pose) ?:\n        fatorPosePv1720261228(pose) ?:\n        1f" in KT,"fatorPosePv17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_PV\b",KT))==2,"preload triplo17 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv17_*.png")))==24,"pv 24 pv17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv17_*.png")),"sombra sem duplicar pv17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9547" in wf and "PV 706 PNGs" in wf,"workflow 103/9547 pv 706")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9547,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.444.0"' in c3 and "FR_XPV9_23 2737" in c3 and "EXTRA_EQ[2432]" in c3 and "extraPv9=carregarAtlas(extra_pv9_t3x," in c3 and "atlasResidente[11]&&!extraPv9" in c3,"3ds 0.444.0 atlas extra_pv9 dono 11")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.332.0"' in cr and "#define NPOSE 2118" in cr and "#define TEX_MAX 2465" in cr and cr.count("POSE_XPV17_")>=24,"r36s 2.332.0 POSE_XPV17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==126,f"blend PV {_blend}==126")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
