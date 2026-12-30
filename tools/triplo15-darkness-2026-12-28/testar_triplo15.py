#!/usr/bin/env python3
"""Teste host triplo15 Darkness 2026-12-28 (Mobile 0.437.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk15_{p}"')==1,f"dk15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 249->225")
ok("TRIPLO15_DARKNESS_2026_12_28" in KT and '"0.437.0"' in KT,"versao 0.437.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 500" in g and 'versionName = "0.437.0"' in g,"gradle 500")
m=re.search(r"private fun fatorPoseDk1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk14 24 entradas")
ok("fatorPoseDk1520261228(pose) ?:\n        1f" in KT,"fatorPoseDk14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15\b",KT))==2,"preload triplo15")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk15_*.png")))==24,"guigo 24 dk15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk15_*.png")),"sombra sem duplicar dk15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 93" in wf and "esperado: 8779" in wf,"workflow 93/8779")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==93 and total==8779,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.412.0"' in c3 and "FR_XD9_23 1969" in c3 and "EXTRA_EQ[1664]" in c3 and "extraDarkness9=carregarAtlas(extra_darkness9_t3x," in c3,"3ds 0.412.0 atlas extra_darkness9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.300.0"' in cr and "#define NPOSE 1350" in cr and cr.count("POSE_XD15_")>=24,"r36s 2.300.0 POSE_XD15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("w_b_',b)) for n,b in _clips if n.endswith("_DARKNESS") or n.startswith("CLIP_GARRA") or n=="CLIP_TELEPORTE_SOMBRIO")
ok(_blend==225,f"blend Darkness {_blend}==225")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
