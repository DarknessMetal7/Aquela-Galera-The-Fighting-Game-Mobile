#!/usr/bin/env python3
"""Teste host triplo19 Batuta 2026-12-28 (Mobile 0.482.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt19_{p}"')==1,f"bt19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 132->108")
ok("TRIPLO19_BATUTA_2026_12_28" in KT and '"0.482.0"' in KT,"versao 0.482.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 545" in g and 'versionName = "0.482.0"' in g,"gradle 545")
m=re.search(r"private fun fatorPoseBt1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt19 24 entradas")
ok("fatorPoseDk1920261228(pose) ?:\n        fatorPoseBt1920261228(pose) ?:\n        1f" in KT,"fatorPoseBt19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_BATUTA\b",KT))==2,"preload triplo19 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt19_*.png")))==24,"rodolpho 24 bt19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt19_*.png")),"sombra sem duplicar bt19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 107" in wf and "esperado: 9859" in wf and "Batuta 1011 PNGs" in wf,"workflow 107/9859 rodolpho 1011")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==107 and total==9859,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.457.0"' in c3 and "FR_XB13_23 3049" in c3 and "EXTRA_EQ[2744]" in c3 and "extraBatuta13=carregarAtlas(extra_batuta13_t3x," in c3 and "atlasResidente[1]&&!extraBatuta13" in c3 and "frame<3026?extraDarkness13:extraBatuta13" in c3,"3ds 0.457.0 atlas extra_batuta13 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.345.0"' in cr and "#define NPOSE 2430" in cr and "#define TEX_MAX 2825" in cr and cr.count("POSE_XB19_")>=24,"r36s 2.345.0 POSE_XB19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==108,f"blend Batuta {_blend}==108")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1174,f"blend total 11 {_total}==1174 (triplo19 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
