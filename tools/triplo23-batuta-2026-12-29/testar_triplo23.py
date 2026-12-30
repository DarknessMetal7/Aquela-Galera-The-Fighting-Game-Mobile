#!/usr/bin/env python3
"""Teste host triplo23 Batuta 2026-12-29 (Mobile 0.526.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt23_{p}"')==1,f"bt23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 36->12")
ok("TRIPLO23_BATUTA_2026_12_29" in KT and '"0.526.0"' in KT,"versao 0.526.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 589" in g and 'versionName = "0.526.0"' in g,"gradle 589")
m=re.search(r"private fun fatorPoseBt2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt23 24 entradas")
ok("fatorPoseDk2320261229(pose) ?:\n        fatorPoseBt2320261229(pose) ?:\n        1f" in KT,"fatorPoseBt23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_BATUTA\b",KT))==2,"preload triplo23 batuta")
ok("POSES_PRELOAD_TRIPLO22_BATUTA +\n                        POSES_PRELOAD_TRIPLO23_BATUTA +" in KT,"preload bt23 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt23_*.png")))==24,"rodolpho 24 bt23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt23_*.png")),"sombra sem duplicar bt23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 116" in wf and "esperado: 10915" in wf and "Batuta 1107 PNGs" in wf,"workflow 116/10915 rodolpho 1107")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==116 and total==10915,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.501.0"' in c3 and "FR_XB17_23 4105" in c3 and "EXTRA_EQ[3800]" in c3 and "extraBatuta17=carregarAtlas(extra_batuta17_t3x," in c3 and "atlasResidente[1]&&!extraBatuta17" in c3 and "frame<4082?extraDarkness17:extraBatuta17" in c3,"3ds 0.501.0 atlas extra_batuta17 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.389.0"' in cr and "#define NPOSE 3486" in cr and "#define TEX_MAX 3977" in cr and cr.count("POSE_XB23_")>=24,"r36s 2.389.0 POSE_XB23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==12,f"blend Batuta {_blend}==12")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==313,f"blend total 11 {_total}==313 (triplo23 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
