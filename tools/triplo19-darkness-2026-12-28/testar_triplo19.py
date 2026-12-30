#!/usr/bin/env python3
"""Teste host triplo19 Darkness 2026-12-28 (Mobile 0.481.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk19_{p}"')==1,f"dk19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 153->129")
ok("TRIPLO19_DARKNESS_2026_12_28" in KT and '"0.481.0"' in KT,"versao 0.481.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 544" in g and 'versionName = "0.481.0"' in g,"gradle 544")
m=re.search(r"private fun fatorPoseDk1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk19 24 entradas")
ok("fatorPosePv1820261228(pose) ?:\n        fatorPoseDk1920261228(pose) ?:\n        1f" in KT,"fatorPoseDk19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19\b",KT))==2,"preload triplo19 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk19_*.png")))==24,"guigo 24 dk19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk19_*.png")),"sombra sem duplicar dk19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 107" in wf and "esperado: 9835" in wf and "Darkness 994 PNGs" in wf,"workflow 107/9835 guigo 994")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==107 and total==9835,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.456.0"' in c3 and "FR_XD13_23 3025" in c3 and "EXTRA_EQ[2720]" in c3 and "extraDarkness13=carregarAtlas(extra_darkness13_t3x," in c3 and "atlasResidente[0]&&!extraDarkness13" in c3 and "frame<3002?extraPv10:extraDarkness13" in c3,"3ds 0.456.0 atlas extra_darkness13 dono 0")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.344.0"' in cr and "#define NPOSE 2406" in cr and "#define TEX_MAX 2777" in cr and cr.count("POSE_XD19_")>=24,"r36s 2.344.0 POSE_XD19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==129,f"blend Darkness {_blend}==129")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1198,f"blend total 11 {_total}==1198 (triplo19 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
