#!/usr/bin/env python3
"""Teste host triplo14 Batuta 2026-12-28 (Mobile 0.427.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt14_{p}"')==1,f"bt14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 252->228")
ok("TRIPLO14_DARKNESS_2026_12_28" in KT and '"0.427.0"' in KT,"versao 0.427.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 490" in g and 'versionName = "0.427.0"' in g,"gradle 490")
m=re.search(r"private fun fatorPoseBt1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt14 24 entradas")
ok("fatorPoseBt1420261228(pose) ?:\n        1f" in KT,"fatorPoseBt14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_BATUTA\b",KT))==2,"preload triplo14")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt14_*.png")))==24,"rodolpho 24 bt14_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt14_*.png")),"sombra sem duplicar bt14_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 90" in wf and "esperado: 8539" in wf,"workflow 88/8251")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==90 and total==8539,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.402.0"' in c3 and "FR_XB8_23 1729" in c3 and "EXTRA_EQ[1424]" in c3 and "extraBatuta8=carregarAtlas(extra_batuta8_t3x," in c3,"3ds 0.402.0 atlas extra_batuta8")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.290.0"' in cr and "#define NPOSE 1110" in cr and cr.count("POSE_XB14_")>=24,"r36s 2.290.0 POSE_XB14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("v_b_',b)) for n,b in _clips if "BATUTA" in n)
ok(_blend==228,f"blend Batuta {_blend}==228")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
