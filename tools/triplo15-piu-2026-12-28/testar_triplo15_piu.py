#!/usr/bin/env python3
"""Teste host triplo15 Piu 2026-12-28 (Mobile 0.441.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p15_{p}"')==1,f"p15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 210->186")
ok("TRIPLO15_PIU_2026_12_28" in KT and '"0.441.0"' in KT,"versao 0.441.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 504" in g and 'versionName = "0.441.0"' in g,"gradle 504")
m=re.search(r"private fun fatorPoseP1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP15 24 entradas")
ok("fatorPoseP1520261228(pose) ?:\n        1f" in KT,"fatorPoseP15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_PIU\b",KT))==2,"preload triplo15 piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p15_*.png")))==24,"piu 24 p15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p15_*.png")),"sombra sem duplicar p15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 94" in wf and "esperado: 8875" in wf,"workflow 94/8875")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==94 and total==8875,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.416.0"' in c3 and "FR_XP8_23 2065" in c3 and "EXTRA_EQ[1760]" in c3 and "extraPiu8=carregarAtlas(extra_piu8_t3x," in c3,"3ds 0.416.0 atlas extra_piu8")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.304.0"' in cr and "#define NPOSE 1446" in cr and cr.count("POSE_XP15_")>=24,"r36s 2.304.0 POSE_XP15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("p_b_',b)) for n,b in _clips if n.endswith("_PIU") or n.startswith("CLIP_PIU_"))
ok(_blend==186,f"blend Piu {_blend}==186")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
