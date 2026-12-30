#!/usr/bin/env python3
"""Teste host triplo17 Piu 2026-12-28 (Mobile 0.463.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p17_{p}"')==1,f"p17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 162->138")
ok("TRIPLO17_PIU_2026_12_28" in KT and '"0.463.0"' in KT,"versao 0.463.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 526" in g and 'versionName = "0.463.0"' in g,"gradle 526")
m=re.search(r"private fun fatorPoseP1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP17 24 entradas")
ok("fatorPoseP1720261228(pose) ?:\n        1f" in KT,"fatorPoseP17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_PIU\b",KT))==2,"preload triplo17 piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p17_*.png")))==24,"piu 24 p17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p17_*.png")),"sombra sem duplicar p17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 101" in wf and "esperado: 9403" in wf,"workflow 101/9403")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==101 and total==9403,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.438.0"' in c3 and "FR_XP10_23 2593" in c3 and "EXTRA_EQ[2288]" in c3 and "extraPiu10=carregarAtlas(extra_piu10_t3x," in c3,"3ds 0.438.0 atlas extra_piu10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.326.0"' in cr and "#define NPOSE 1974" in cr and cr.count("POSE_XP17_")>=24,"r36s 2.326.0 POSE_XP17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("p_b_',b)) for n,b in _clips if n.endswith("_PIU") or n.startswith("CLIP_PIU_"))
ok(_blend==138,f"blend Piu {_blend}==138")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
