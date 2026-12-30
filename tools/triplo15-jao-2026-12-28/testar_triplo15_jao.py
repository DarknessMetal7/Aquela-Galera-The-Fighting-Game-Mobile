#!/usr/bin/env python3
"""Teste host triplo15 Jao 2026-12-28 (Mobile 0.446.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j15_{p}"')==1,f"j15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 202->178")
ok("TRIPLO15_JAO_2026_12_28" in KT and '"0.446.0"' in KT,"versao 0.446.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 509" in g and 'versionName = "0.446.0"' in g,"gradle 509")
m=re.search(r"private fun fatorPoseJ1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ15 24 entradas")
ok("fatorPoseGl1520261228(pose) ?:\n        fatorPoseJ1520261228(pose) ?:\n        1f" in KT,"fatorPoseJ15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_JAO\b",KT))==2,"preload triplo15 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j15_*.png")))==24,"joao 24 j15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j15_*.png")),"sombra sem duplicar j15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 97" in wf and "esperado: 8995" in wf and "Jao 658 PNGs" in wf,"workflow 97/8995 jao 658")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==97 and total==8995,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.421.0"' in c3 and "FR_XJ8_23 2185" in c3 and "EXTRA_EQ[1880]" in c3 and "extraJao8=carregarAtlas(extra_jao8_t3x," in c3 and "atlasResidente[7]&&!extraJao8" in c3 and "frame<2114?frame-2090:frame<2138?frame-2114:frame<2162?frame-2138:frame-2162" in c3,"3ds 0.421.0 atlas extra_jao8 dono 7 + cadeia offset")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.309.0"' in cr and "#define NPOSE 1566" in cr and "#define TEX_MAX 1865" in cr and cr.count("POSE_XJ15_")>=24,"r36s 2.309.0 POSE_XJ15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==178,f"blend Jao {_blend}==178")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
