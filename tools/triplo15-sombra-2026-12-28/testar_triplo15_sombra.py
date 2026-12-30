#!/usr/bin/env python3
"""Teste host triplo15 Sombra 2026-12-28 (Mobile 0.443.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so15_{p}"')==1,f"so15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 33->9")
ok("TRIPLO15_SOMBRA_2026_12_28" in KT and '"0.443.0"' in KT,"versao 0.443.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 506" in g and 'versionName = "0.443.0"' in g,"gradle 506")
m=re.search(r"private fun fatorPoseSo1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo15 24 entradas")
ok("fatorPoseMu1520261228(pose) ?:\n        fatorPoseSo1520261228(pose) ?:\n        1f" in KT,"fatorPoseSo15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_SOMBRA\b",KT))==2,"preload triplo15 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so15_*.png")))==24,"sombra 24 so15_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("so15_*.png")))==24,"sombra 24 so15_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 95" in wf and "esperado: 8923" in wf and "Sombra 838 PNGs" in wf,"workflow 95/8923 sombra 838")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==95 and total==8923,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.418.0"' in c3 and "FR_XS9_23 2113" in c3 and "EXTRA_EQ[1808]" in c3 and "extraSombra9=carregarAtlas(extra_sombra9_t3x," in c3 and "atlasResidente[6]&&!extraSombra9" in c3,"3ds 0.418.0 atlas extra_sombra9 dono 6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.306.0"' in cr and "#define NPOSE 1494" in cr and "#define TEX_MAX 1793" in cr and cr.count("POSE_XSO15_")>=24,"r36s 2.306.0 POSE_XSO15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==9,f"blend Sombra {_blend}==9")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
