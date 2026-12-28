#!/usr/bin/env python3
"""Teste host triplo11 Sombra 2026-12-27 (Mobile 0.399.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so11_{p}"')==1,f"so11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 129->105")
ok("TRIPLO11_SOMBRA_2026_12_27" in KT and '"0.399.0"' in KT,"versao 0.398.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 462" in g and 'versionName = "0.399.0"' in g,"gradle 462")
m=re.search(r"private fun fatorPoseSo1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo11 24 entradas")
ok("fatorPoseSo1120261227(pose) ?:\n        1f" in KT,"fatorPoseSo11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_SOMBRA\b",KT))==2,"preload triplo11 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(not list(copia.glob("so11_*.png")),"guigo sem duplicar so11_*")
ok("POSES_PRELOAD_TRIPLO11_PIU +\n                        POSES_PRELOAD_HISTORIA_PIU" in KT and "POSES_PRELOAD_TRIPLO11_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI" in KT,"preload piu/mushi nos ramos certos")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 82" in wf and "esperado: 7867" in wf,"workflow 82/7867")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==82 and total==7867,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.374.0"' in c3 and "FR_XS5_23 1057" in c3 and "EXTRA_EQ[752]" in c3 and "extraSombra5=carregarAtlas(extra_sombra5_t3x," in c3,"3ds 0.374.0 atlas extra_sombra5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.262.0"' in cr and "#define NPOSE 438" in cr and cr.count("POSE_XSO11_")>=24,"r36s 2.262.0 POSE_XSO11")
import re as _re
_clips=_re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,_re.S)
_blend=sum(_re.findall(r'QuadroAnim\("(s2_b_[^"]+)"',b).__len__() for n,b in _clips if "SOMBRA" in n)
ok(_blend==105,f"blend Sombra {_blend}==105")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
