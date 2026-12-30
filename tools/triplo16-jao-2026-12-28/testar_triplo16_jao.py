#!/usr/bin/env python3
"""Teste host triplo16 Jao 2026-12-28 (Mobile 0.457.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j16_{p}"')==1,f"j16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 178->154")
ok("TRIPLO16_JAO_2026_12_28" in KT and '"0.457.0"' in KT,"versao 0.457.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 520" in g and 'versionName = "0.457.0"' in g,"gradle 520")
m=re.search(r"private fun fatorPoseJ1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ16 24 entradas")
ok("fatorPoseGl1620261228(pose) ?:\n        fatorPoseJ1620261228(pose) ?:\n        1f" in KT,"fatorPoseJ16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_JAO\b",KT))==2,"preload triplo16 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j16_*.png")))==24,"joao 24 j16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j16_*.png")),"sombra sem duplicar j16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9259" in wf and "Jao 682 PNGs" in wf,"workflow 99/9259 jao 682")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9259,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.432.0"' in c3 and "FR_XJ9_23 2449" in c3 and "EXTRA_EQ[2144]" in c3 and "extraJao9=carregarAtlas(extra_jao9_t3x," in c3 and "atlasResidente[7]&&!extraJao9" in c3,"3ds 0.432.0 atlas extra_jao9 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.320.0"' in cr and "#define NPOSE 1830" in cr and "#define TEX_MAX 2153" in cr and cr.count("POSE_XJ16_")>=24,"r36s 2.320.0 POSE_XJ16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==154,f"blend Jao {_blend}==154")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
