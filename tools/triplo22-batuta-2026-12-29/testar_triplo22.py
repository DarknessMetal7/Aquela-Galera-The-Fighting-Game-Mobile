#!/usr/bin/env python3
"""Teste host triplo22 Batuta 2026-12-29 (Mobile 0.515.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt22_{p}"')==1,f"bt22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 60->36")
ok("TRIPLO22_BATUTA_2026_12_29" in KT and '"0.515.0"' in KT,"versao 0.515.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 578" in g and 'versionName = "0.515.0"' in g,"gradle 578")
m=re.search(r"private fun fatorPoseBt2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt22 24 entradas")
ok("fatorPoseDk2220261229(pose) ?:\n        fatorPoseBt2220261229(pose) ?:\n        1f" in KT,"fatorPoseBt22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_BATUTA\b",KT))==2,"preload triplo21 batuta")
ok("POSES_PRELOAD_TRIPLO21_BATUTA +\n                        POSES_PRELOAD_TRIPLO22_BATUTA +" in KT,"preload bt22 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt22_*.png")))==24,"rodolpho 24 bt22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt22_*.png")),"sombra sem duplicar bt22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 114" in wf and "esperado: 10651" in wf and "Batuta 1083 PNGs" in wf,"workflow 114/10651 rodolpho 1083")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==114 and total==10651,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.490.0"' in c3 and "FR_XB16_23 3841" in c3 and "EXTRA_EQ[3536]" in c3 and "extraBatuta16=carregarAtlas(extra_batuta16_t3x," in c3 and "atlasResidente[1]&&!extraBatuta16" in c3 and "frame<3818?extraDarkness16:extraBatuta16" in c3,"3ds 0.490.0 atlas extra_batuta16 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.378.0"' in cr and "#define NPOSE 3222" in cr and "#define TEX_MAX 3689" in cr and cr.count("POSE_XB22_")>=24,"r36s 2.378.0 POSE_XB22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==36,f"blend Batuta {_blend}==36")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==509,f"blend total 11 {_total}==509 (triplo22 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
