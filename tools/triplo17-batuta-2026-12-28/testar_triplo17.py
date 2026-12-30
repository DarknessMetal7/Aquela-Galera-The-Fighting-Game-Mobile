#!/usr/bin/env python3
"""Teste host triplo17 Batuta 2026-12-28 (Mobile 0.460.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt17_{p}"')==1,f"bt17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 180->156")
ok("TRIPLO17_BATUTA_2026_12_28" in KT and '"0.460.0"' in KT,"versao 0.460.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 523" in g and 'versionName = "0.460.0"' in g,"gradle 523")
m=re.search(r"private fun fatorPoseBt1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt17 24 entradas")
ok("fatorPoseDk1720261228(pose) ?:\n        fatorPoseBt1720261228(pose) ?:\n        1f" in KT,"fatorPoseBt17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_BATUTA\b",KT))==2,"preload triplo17 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt17_*.png")))==24,"rodolpho 24 bt17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt17_*.png")),"sombra sem duplicar bt17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 100" in wf and "esperado: 9331" in wf and "Batuta 963 PNGs" in wf,"workflow 100/9331 rodolpho 963")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==100 and total==9331,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.435.0"' in c3 and "FR_XB11_23 2521" in c3 and "EXTRA_EQ[2216]" in c3 and "extraBatuta11=carregarAtlas(extra_batuta11_t3x," in c3 and "atlasResidente[1]&&!extraBatuta11" in c3 and "frame<2474?extraPv8:frame<2498?extraDarkness11:extraBatuta11" in c3,"3ds 0.435.0 atlas extra_batuta11 dono 1 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.323.0"' in cr and "#define NPOSE 1902" in cr and "#define TEX_MAX 2249" in cr and cr.count("POSE_XB17_")>=24,"r36s 2.323.0 POSE_XB17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==156,f"blend Batuta {_blend}==156")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1654,f"blend total 11 {_total}==1654 (triplo17 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
