#!/usr/bin/env python3
"""Teste host triplo27 Gil 2026-12-29 (Mobile 0.554.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl27_{p}"')==1,f"gl27_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl27_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl27_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 0")
ok("TRIPLO27_GIL_2026_12_29" in KT and '"0.569.0"' in KT,"versao 0.569.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 632" in g and 'versionName = "0.569.0"' in g,"gradle 632")
m=re.search(r"private fun fatorPoseGl2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl27 24 entradas")
ok("fatorPoseRf2720261229(pose) ?:\n        fatorPoseGl2720261229(pose) ?:\n        1f" in KT,"fatorPoseGl27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_GIL\b",KT))==2,"preload triplo27 gil")
ok("POSES_PRELOAD_TRIPLO25_GIL +\n                        POSES_PRELOAD_TRIPLO27_GIL\n" in KT,"preload gl27 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl27_*.png")))==24,"gil 24 gl27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl27_*.png")),"sombra sem duplicar gl27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 128" in wf and "esperado: 11947" in wf and "Gil 922 PNGs" in wf,"workflow 128/11947 gil 922")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==128 and total==11947,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.544.0"' in c3 and "FR_XG18_23 5137" in c3 and "EXTRA_EQ[4832]" in c3 and "extraGil18=carregarAtlas(extra_gil18_t3x," in c3 and "atlasResidente[10]&&!extraGil18" in c3 and "frame<5114?extraRafael19:extraGil18" in c3,"3ds 0.544.0 atlas extra_gil18 dono 10")
ok("frame<5114?9:10" in c3 and "frame<5114?extraRafael19:extraGil18" in c3 and "frame<5114?frame-5090:frame-5114" in c3,"cadeias dono/atlas/indice gil18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.432.0"' in cr and "#define NPOSE 4518" in cr and "#define TEX_MAX 5105" in cr and cr.count("POSE_XGL27_")>=24,"r36s 2.432.0 POSE_XGL27")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==0,f"blend Gil {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
