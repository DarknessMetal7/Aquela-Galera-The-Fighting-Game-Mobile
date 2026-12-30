#!/usr/bin/env python3
"""Teste host triplo18 Batuta 2026-12-28 (Mobile 0.471.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt18_{p}"')==1,f"bt18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 156->132")
ok("TRIPLO18_BATUTA_2026_12_28" in KT and '"0.471.0"' in KT,"versao 0.471.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 534" in g and 'versionName = "0.471.0"' in g,"gradle 534")
m=re.search(r"private fun fatorPoseBt1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt18 24 entradas")
ok("fatorPoseDk1820261228(pose) ?:\n        fatorPoseBt1820261228(pose) ?:\n        1f" in KT,"fatorPoseBt18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_BATUTA\b",KT))==2,"preload triplo18 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt18_*.png")))==24,"rodolpho 24 bt18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt18_*.png")),"sombra sem duplicar bt18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9595" in wf and "Batuta 987 PNGs" in wf,"workflow 103/9595 rodolpho 987")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9595,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.446.0"' in c3 and "FR_XB12_23 2785" in c3 and "EXTRA_EQ[2480]" in c3 and "extraBatuta12=carregarAtlas(extra_batuta12_t3x," in c3 and "atlasResidente[1]&&!extraBatuta12" in c3 and "frame<2762?extraDarkness12:extraBatuta12" in c3,"3ds 0.446.0 atlas extra_batuta12 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.334.0"' in cr and "#define NPOSE 2166" in cr and "#define TEX_MAX 2537" in cr and cr.count("POSE_XB18_")>=24,"r36s 2.334.0 POSE_XB18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==132,f"blend Batuta {_blend}==132")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1414,f"blend total 11 {_total}==1414 (triplo18 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
