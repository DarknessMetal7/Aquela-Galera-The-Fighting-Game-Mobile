#!/usr/bin/env python3
"""Teste host triplo17 Mushi 2026-12-28 (Mobile 0.464.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu17_{p}"')==1,f"mu17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 65->41")
ok("TRIPLO17_MUSHI_2026_12_28" in KT and '"0.464.0"' in KT,"versao 0.464.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 527" in g and 'versionName = "0.464.0"' in g,"gradle 527")
m=re.search(r"private fun fatorPoseMu1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu17 24 entradas")
ok("fatorPoseMu1720261228(pose) ?:\n        1f" in KT,"fatorPoseMu17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_MUSHI\b",KT))==2,"preload triplo17 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu17_*.png")))==24,"mushi 24 mu17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu17_*.png")),"sombra sem duplicar mu17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 102" in wf and "esperado: 9427" in wf,"workflow 102/9427")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==102 and total==9427,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.439.0"' in c3 and "FR_XM9_23 2617" in c3 and "EXTRA_EQ[2312]" in c3 and "extraMushi9=carregarAtlas(extra_mushi9_t3x," in c3,"3ds 0.439.0 atlas extra_mushi9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.327.0"' in cr and "#define NPOSE 1998" in cr and cr.count("POSE_XMU17_")>=24,"r36s 2.327.0 POSE_XMU17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("m2_b_',b)) for n,b in _clips if n.endswith("_MUSHI") or n.startswith("CLIP_MUSHI_"))
ok(_blend==41,f"blend Mushi {_blend}==41")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
