#!/usr/bin/env python3
"""Teste host triplo11 Jao 2026-12-27 (Mobile 0.402.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j11_{p}"')==1,f"j11_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j11_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j11_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 298->274")
ok("TRIPLO11_JAO_2026_12_27" in KT and '"0.402.0"' in KT,"versao 0.402.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 465" in g and 'versionName = "0.402.0"' in g,"gradle 465")
m=re.search(r"private fun fatorPoseJ1120261227.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ11 24 entradas")
ok("fatorPoseJ1120261227(pose) ?:\n        1f" in KT,"fatorPoseJ11 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO11_JAO\b",KT))==2,"preload triplo11 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(not list(copia.glob("j11_*.png")),"guigo sem duplicar j11_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 84" in wf and "esperado: 7939" in wf and "Jao 562 PNGs" in wf and "Gil 562 PNGs" in wf and "Sombra 742 PNGs" in wf,"workflow 84/7939")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==84 and total==7939,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.377.0"' in c3 and "FR_XJ4_23 1129" in c3 and "EXTRA_EQ[824]" in c3 and "extraJao4=carregarAtlas(extra_jao4_t3x," in c3,"3ds 0.377.0 atlas extra_jao4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.265.0"' in cr and "#define NPOSE 510" in cr and cr.count("POSE_XJ11_")>=24,"r36s 2.265.0 POSE_XJ11")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("j2_b_',b)) for n,b in _clips if "_JAO" in n)
ok(_blend==274,f"blend Jao {_blend}==274")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
