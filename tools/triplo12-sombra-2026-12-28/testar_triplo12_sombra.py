#!/usr/bin/env python3
"""Teste host triplo12 Sombra 2026-12-28 (Mobile 0.410.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so12_{p}"')==1,f"so12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 105->81")
ok("TRIPLO12_SOMBRA_2026_12_28" in KT and '"0.410.0"' in KT,"versao 0.410.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 473" in g and 'versionName = "0.410.0"' in g,"gradle 473")
m=re.search(r"private fun fatorPoseSo1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo12 24 entradas")
ok("fatorPoseSo1220261228(pose) ?:\n        1f" in KT,"fatorPoseSo12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_SOMBRA\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so12_*.png")))==24,"sombra 24 so12_* proprias, copia sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 87" in wf and "esperado: 8131" in wf,"workflow 87/8131")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==87 and total==8131,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.385.0"' in c3 and "FR_XS6_23 1321" in c3 and "EXTRA_EQ[1016]" in c3 and "extraSombra6=carregarAtlas(extra_sombra6_t3x," in c3,"3ds 0.385.0 atlas extra_sombra6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.273.0"' in cr and "#define NPOSE 702" in cr and cr.count("POSE_XSO12_")>=24,"r36s 2.273.0 POSE_XSO12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("s2_b_',b)) for n,b in _clips if "SOMBRA" in n)
ok(_blend==81,f"blend Sombra {_blend}==81")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
