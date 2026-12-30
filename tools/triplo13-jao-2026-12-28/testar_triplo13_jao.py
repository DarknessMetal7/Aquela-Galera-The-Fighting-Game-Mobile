#!/usr/bin/env python3
"""Teste host triplo13 Jao 2026-12-28 (Mobile 0.424.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j13_{p}"')==1,f"j13_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j13_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j13_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 250->226")
ok("TRIPLO13_JAO_2026_12_28" in KT and '"0.424.0"' in KT,"versao 0.424.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 487" in g and 'versionName = "0.424.0"' in g,"gradle 487")
m=re.search(r"private fun fatorPoseJ1320261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ13 24 entradas")
ok("fatorPoseGl1320261228(pose) ?:\n        fatorPoseJ1320261228(pose) ?:\n        1f" in KT,"fatorPoseJ13 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO13_JAO\b",KT))==2,"preload triplo13 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j13_*.png")))==24,"joao 24 j13_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/joao/skin1").glob("j13_*.png")))==24,"joao 24 j13_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 89" in wf and "esperado: 8467" in wf,"workflow 89/8467")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==89 and total==8467,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.399.0"' in c3 and "FR_XJ6_23 1657" in c3 and "EXTRA_EQ[1352]" in c3 and "extraJao6=carregarAtlas(extra_jao6_t3x," in c3,"3ds 0.399.0 atlas extra_jao6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.287.0"' in cr and "#define NPOSE 1038" in cr and cr.count("POSE_XJ13_")>=24,"r36s 2.287.0 POSE_XJ13")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==226,f"blend Jao {_blend}==226")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
