#!/usr/bin/env python3
"""Teste host triplo16 Mushi 2026-12-28 (Mobile 0.453.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu16_{p}"')==1,f"mu16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 89->65")
ok("TRIPLO16_MUSHI_2026_12_28" in KT and '"0.453.0"' in KT,"versao 0.453.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 516" in g and 'versionName = "0.453.0"' in g,"gradle 516")
m=re.search(r"private fun fatorPoseMu1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu16 24 entradas")
ok("fatorPoseMu1620261228(pose) ?:\n        1f" in KT,"fatorPoseMu16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_MUSHI\b",KT))==2,"preload triplo16 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu16_*.png")))==24,"mushi 24 mu16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu16_*.png")),"sombra sem duplicar mu16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9163" in wf,"workflow 99/9163")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9163,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.428.0"' in c3 and "FR_XM8_23 2353" in c3 and "EXTRA_EQ[2048]" in c3 and "extraMushi8=carregarAtlas(extra_mushi8_t3x," in c3,"3ds 0.428.0 atlas extra_mushi8")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.316.0"' in cr and "#define NPOSE 1734" in cr and cr.count("POSE_XMU16_")>=24,"r36s 2.316.0 POSE_XMU16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("m2_b_',b)) for n,b in _clips if n.endswith("_MUSHI") or n.startswith("CLIP_MUSHI_"))
ok(_blend==65,f"blend Mushi {_blend}==65")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
