#!/usr/bin/env python3
"""Teste host triplo12 Darkness 2026-12-27 (Mobile 0.404.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk12_{p}"')==1,f"dk12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 321->297")
ok("TRIPLO12_DARKNESS_2026_12_27" in KT and '"0.404.0"' in KT,"versao 0.404.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 467" in g and 'versionName = "0.404.0"' in g,"gradle 467")
m=re.search(r"private fun fatorPoseDk1220261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk12 24 entradas")
ok("fatorPoseDk1220261227(pose) ?:\n        1f" in KT,"fatorPoseDk12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("dk12_*.png")),"sombra sem duplicar dk12_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 85" in wf and "esperado: 7987" in wf,"workflow 85/7987")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==85 and total==7987,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.379.0"' in c3 and "FR_XD6_23 1177" in c3 and "EXTRA_EQ[872]" in c3 and "extraDarkness6=carregarAtlas(extra_darkness6_t3x," in c3,"3ds 0.379.0 atlas extra_darkness6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.267.0"' in cr and "#define NPOSE 558" in cr and cr.count("POSE_XD12_")>=24,"r36s 2.267.0 POSE_XD12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("w_b_',b)) for n,b in _clips if n.endswith("_DARKNESS") or n.startswith("CLIP_GARRA") or n=="CLIP_TELEPORTE_SOMBRIO")
ok(_blend==297,f"blend Darkness {_blend}==297")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
