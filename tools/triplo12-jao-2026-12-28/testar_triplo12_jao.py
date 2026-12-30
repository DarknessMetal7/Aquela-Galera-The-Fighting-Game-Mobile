#!/usr/bin/env python3
"""Teste host triplo12 Jao 2026-12-28 (Mobile 0.413.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j12_{p}"')==1,f"j12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 274->250")
ok("TRIPLO12_JAO_2026_12_28" in KT and '"0.413.0"' in KT,"versao 0.413.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 476" in g and 'versionName = "0.413.0"' in g,"gradle 476")
m=re.search(r"private fun fatorPoseJ1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ12 24 entradas")
ok("fatorPoseJ1220261228(pose) ?:\n        1f" in KT,"fatorPoseJ12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_JAO\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j12_*.png")))==24,"joao 24 j12_* proprias, Sombra sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 87" in wf and "esperado: 8203" in wf,"workflow 87/8203")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==87 and total==8203,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.388.0"' in c3 and "FR_XJ5_23 1393" in c3 and "EXTRA_EQ[1088]" in c3 and "extraJao5=carregarAtlas(extra_jao5_t3x," in c3,"3ds 0.388.0 atlas extra_jao5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.276.0"' in cr and "#define NPOSE 774" in cr and cr.count("POSE_XJ12_")>=24,"r36s 2.276.0 POSE_XJ12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("j2_b_',b)) for n,b in _clips if "JAO" in n)
ok(_blend==250,f"blend Jao {_blend}==250")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
