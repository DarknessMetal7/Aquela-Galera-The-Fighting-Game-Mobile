#!/usr/bin/env python3
"""Teste host triplo18 Darkness 2026-12-28 (Mobile 0.470.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk18_{p}"')==1,f"dk18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 177->153")
ok("TRIPLO18_DARKNESS_2026_12_28" in KT and '"0.470.0"' in KT,"versao 0.470.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 533" in g and 'versionName = "0.470.0"' in g,"gradle 533")
m=re.search(r"private fun fatorPoseDk1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk18 24 entradas")
ok("fatorPosePv1720261228(pose) ?:\n        fatorPoseDk1820261228(pose) ?:\n        1f" in KT,"fatorPoseDk18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18\b",KT))==2,"preload triplo18 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk18_*.png")))==24,"guigo 24 dk18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk18_*.png")),"sombra sem duplicar dk18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9571" in wf and "Darkness 970 PNGs" in wf,"workflow 103/9571 guigo 970")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9571,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.445.0"' in c3 and "FR_XD12_23 2761" in c3 and "EXTRA_EQ[2456]" in c3 and "extraDarkness12=carregarAtlas(extra_darkness12_t3x," in c3 and "atlasResidente[0]&&!extraDarkness12" in c3 and "frame<2738?extraPv9:extraDarkness12" in c3,"3ds 0.445.0 atlas extra_darkness12 dono 0")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.333.0"' in cr and "#define NPOSE 2142" in cr and "#define TEX_MAX 2489" in cr and cr.count("POSE_XD18_")>=24,"r36s 2.333.0 POSE_XD18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==153,f"blend Darkness {_blend}==153")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1438,f"blend total 11 {_total}==1438 (triplo18 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
