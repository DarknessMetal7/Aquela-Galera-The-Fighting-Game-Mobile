#!/usr/bin/env python3
"""Teste host triplo14 Sombra 2026-12-28 (Mobile 0.432.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so14_{p}"')==1,f"so14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 57->33")
ok("TRIPLO14_SOMBRA_2026_12_28" in KT and '"0.432.0"' in KT,"versao 0.432.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 495" in g and 'versionName = "0.432.0"' in g,"gradle 495")
m=re.search(r"private fun fatorPoseSo1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo14 24 entradas")
ok("fatorPoseMu1420261228(pose) ?:\n        fatorPoseSo1420261228(pose) ?:\n        1f" in KT,"fatorPoseSo14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_SOMBRA\b",KT))==2,"preload triplo14")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so14_*.png")))==24,"sombra 24 so14_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("so14_*.png")))==24,"sombra 24 so14_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 92" in wf and "esperado: 8659" in wf,"workflow 92/8659")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==92 and total==8659,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.407.0"' in c3 and "FR_XS8_23 1849" in c3 and "EXTRA_EQ[1544]" in c3 and "extraSombra8=carregarAtlas(extra_sombra8_t3x" in c3,"3ds 0.407.0 atlas extra_sombra8")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.294.0"' in cr and "#define NPOSE 1230" in cr and cr.count("POSE_XSO14_")>=24,"r36s 2.295.0 POSE_XSO14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==33,f"blend Sombra {_blend}==33")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
