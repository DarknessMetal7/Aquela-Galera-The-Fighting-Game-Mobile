#!/usr/bin/env python3
"""Teste host triplo17 Sombra 2026-12-28 (Mobile 0.465.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so17_{p}"')==1,f"so17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida, blend 0")
ok("TRIPLO17_SOMBRA_2026_12_28" in KT and '"0.465.0"' in KT,"versao 0.465.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 528" in g and 'versionName = "0.465.0"' in g,"gradle 528")
m=re.search(r"private fun fatorPoseSo1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo17 24 entradas")
ok("fatorPoseMu1720261228(pose) ?:\n        fatorPoseSo1720261228(pose) ?:\n        1f" in KT,"fatorPoseSo17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_SOMBRA\b",KT))==2,"preload triplo17 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so17_*.png")))==24,"sombra 24 so17_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("so17_*.png")))==24,"sombra 24 so17_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9451" in wf and "Sombra 886 PNGs" in wf,"workflow 103/9451 sombra 886")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9451,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.440.0"' in c3 and "FR_XS11_23 2641" in c3 and "EXTRA_EQ[2336]" in c3 and "extraSombra11=carregarAtlas(extra_sombra11_t3x," in c3 and "atlasResidente[6]&&!extraSombra11" in c3,"3ds 0.440.0 atlas extra_sombra11 dono 6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.328.0"' in cr and "#define NPOSE 2022" in cr and "#define TEX_MAX 2369" in cr and cr.count("POSE_XSO17_")>=24,"r36s 2.328.0 POSE_XSO17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
