#!/usr/bin/env python3
"""Teste host triplo12 Mushi 2026-12-28 (Mobile 0.409.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu12_{p}"')==1,f"mu12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 185->161")
ok("TRIPLO12_MUSHI_2026_12_28" in KT and '"0.409.0"' in KT,"versao 0.409.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 472" in g and 'versionName = "0.409.0"' in g,"gradle 472")
m=re.search(r"private fun fatorPoseMu1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu12 24 entradas")
ok("fatorPoseMu1220261228(pose) ?:\n        1f" in KT,"fatorPoseMu12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_MUSHI\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("mu12_*.png")),"sombra sem duplicar mu12_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 86" in wf and "esperado: 8107" in wf,"workflow 86/8107")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==86 and total==8107,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.384.0"' in c3 and "FR_XM4_23 1297" in c3 and "EXTRA_EQ[992]" in c3 and "extraMushi4=carregarAtlas(extra_mushi4_t3x," in c3,"3ds 0.384.0 atlas extra_mushi4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.272.0"' in cr and "#define NPOSE 678" in cr and cr.count("POSE_XMU12_")>=24,"r36s 2.272.0 POSE_XMU12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("m2_b_',b)) for n,b in _clips if "MUSHI" in n)
ok(_blend==161,f"blend Mushi {_blend}==161")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
