#!/usr/bin/env python3
"""Teste host triplo12 PV 2026-12-28 (Mobile 0.414.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv12_{p}"')==1,f"pv12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 270->246")
ok("TRIPLO12_PV_2026_12_28" in KT and '"0.414.0"' in KT,"versao 0.414.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 477" in g and 'versionName = "0.414.0"' in g,"gradle 477")
m=re.search(r"private fun fatorPosePv1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv12 24 entradas")
ok("fatorPosePv1220261228(pose) ?:\n        1f" in KT,"fatorPosePv12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_PV\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv12_*.png")))==24,"pv 24 pv12_* proprias, Sombra sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 88" in wf and "esperado: 8227" in wf,"workflow 88/8227")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==88 and total==8227,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.389.0"' in c3 and "FR_XPV4_23 1417" in c3 and "EXTRA_EQ[1112]" in c3 and "extraPv4=carregarAtlas(extra_pv4_t3x," in c3,"3ds 0.389.0 atlas extra_pv4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.277.0"' in cr and "#define NPOSE 798" in cr and cr.count("POSE_XPV12_")>=24,"r36s 2.277.0 POSE_XPV12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("pv2_b_',b)) for n,b in _clips if "_PV" in n)
ok(_blend==246,f"blend PV {_blend}==246")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
