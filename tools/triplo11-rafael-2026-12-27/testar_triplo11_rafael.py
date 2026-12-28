#!/usr/bin/env python3
"""Teste host triplo11 Rafael 2026-12-27 (Mobile 0.400.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf11_{p}"')==1,f"rf11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 330->306")
ok("TRIPLO11_RAFAEL_2026_12_27" in KT and '"0.400.0"' in KT,"versao 0.400.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 463" in g and 'versionName = "0.400.0"' in g,"gradle 463")
m=re.search(r"private fun fatorPoseRf1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf11 24 entradas")
ok("fatorPoseRf1120261227(pose) ?:\n        1f" in KT,"fatorPoseRf11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_RAFAEL\b",KT))==2,"preload triplo11 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(not list(copia.glob("rf11_*.png")),"guigo sem duplicar rf11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 83" in wf and "esperado: 7891" in wf and "Rafael 562 PNGs" in wf and "Sombra 742 PNGs" in wf,"workflow 83/7891")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==83 and total==7891,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.375.0"' in c3 and "FR_XR3_23 1081" in c3 and "EXTRA_EQ[776]" in c3 and "extraRafael3=carregarAtlas(extra_rafael3_t3x," in c3,"3ds 0.375.0 atlas extra_rafael3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.263.0"' in cr and "#define NPOSE 462" in cr and cr.count("POSE_XRF11_")>=24,"r36s 2.263.0 POSE_XRF11")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("r2_b_',b)) for n,b in _clips if "RAFAEL" in n)
ok(_blend==306,f"blend Rafael {_blend}==306")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
