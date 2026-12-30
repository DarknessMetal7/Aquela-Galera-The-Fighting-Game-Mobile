#!/usr/bin/env python3
"""Teste host triplo12 Piu 2026-12-28 (Mobile 0.408.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p12_{p}"')==1,f"p12_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p12_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p12_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 282->258")
ok("TRIPLO12_PIU_2026_12_28" in KT and '"0.408.0"' in KT,"versao 0.408.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 471" in g and 'versionName = "0.408.0"' in g,"gradle 471")
m=re.search(r"private fun fatorPoseP1220261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP12 24 entradas")
ok("fatorPoseP1220261228(pose) ?:\n        1f" in KT,"fatorPoseP12 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO12_PIU\b",KT))==2,"preload triplo12")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(not list(copia.glob("p12_*.png")),"sombra sem duplicar p12_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 86" in wf and "esperado: 8083" in wf,"workflow 86/8083")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==86 and total==8083,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.383.0"' in c3 and "FR_XP5_23 1273" in c3 and "EXTRA_EQ[968]" in c3 and "extraPiu5=carregarAtlas(extra_piu5_t3x," in c3,"3ds 0.383.0 atlas extra_piu5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.271.0"' in cr and "#define NPOSE 654" in cr and cr.count("POSE_XP12_")>=24,"r36s 2.271.0 POSE_XP12")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("p_b_',b)) for n,b in _clips if "PIU" in n)
ok(_blend==258,f"blend Piu {_blend}==258")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
