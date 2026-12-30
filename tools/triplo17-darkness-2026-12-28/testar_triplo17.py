#!/usr/bin/env python3
"""Teste host triplo17 Darkness 2026-12-28 (Mobile 0.448.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk17_{p}"')==1,f"dk17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 201->177")
ok("TRIPLO17_DARKNESS_2026_12_28" in KT and '"0.459.0"' in KT,"versao 0.459.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 522" in g and 'versionName = "0.459.0"' in g,"gradle 522")
m=re.search(r"private fun fatorPoseDk1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk17 24 entradas")
ok("fatorPosePv1620261228(pose) ?:\n        fatorPoseDk1720261228(pose) ?:\n        1f" in KT,"fatorPoseDk17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17\b",KT))==2,"preload triplo17 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk17_*.png")))==24,"guigo 24 dk17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk17_*.png")),"sombra sem duplicar dk17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 100" in wf and "esperado: 9307" in wf and "Darkness 946 PNGs" in wf,"workflow 100/9307 guigo 946")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==100 and total==9307,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.434.0"' in c3 and "FR_XD11_23 2497" in c3 and "EXTRA_EQ[2192]" in c3 and "extraDarkness11=carregarAtlas(extra_darkness11_t3x," in c3 and "atlasResidente[0]&&!extraDarkness11" in c3 and "frame<2474?extraPv8:extraDarkness11" in c3,"3ds 0.434.0 atlas extra_darkness11 dono 0")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.322.0"' in cr and "#define NPOSE 1878" in cr and "#define TEX_MAX 2201" in cr and cr.count("POSE_XD17_")>=24,"r36s 2.322.0 POSE_XD17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==177,f"blend Darkness {_blend}==177")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1678,f"blend total 11 {_total}==1678 (triplo17 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
