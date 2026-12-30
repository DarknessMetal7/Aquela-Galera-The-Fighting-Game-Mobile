#!/usr/bin/env python3
"""Teste host triplo12 Alex 2026-12-28 (Mobile 0.407.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a12_{p}"')==1,f"a12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 337->313")
ok("TRIPLO12_ALEX_2026_12_28" in KT and '"0.407.0"' in KT,"versao 0.407.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 470" in g and 'versionName = "0.407.0"' in g,"gradle 470")
m=re.search(r"private fun fatorPoseA1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA12 24 entradas")
ok("fatorPoseA1220261228(pose) ?:\n        1f" in KT,"fatorPoseA12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_ALEX\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("a12_*.png")),"sombra sem duplicar a12_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 86" in wf and "esperado: 8059" in wf,"workflow 86/8035")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==86 and total==8059,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.382.0"' in c3 and "FR_XA5_23 1249" in c3 and "EXTRA_EQ[944]" in c3 and "extraAlex5=carregarAtlas(extra_alex5_t3x," in c3,"3ds 0.382.0 atlas extra_alex5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.270.0"' in cr and "#define NPOSE 630" in cr and cr.count("POSE_XA12_")>=24,"r36s 2.270.0 POSE_XA12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("a_b_',b)) for n,b in _clips if "ALEX" in n)
ok(_blend==313,f"blend Alex {_blend}==313")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
