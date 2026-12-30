#!/usr/bin/env python3
"""Teste host triplo19 Gil 2026-12-28 (Mobile 0.489.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl19_{p}"')==1,f"gl19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 114->90")
ok("TRIPLO19_GIL_2026_12_28" in KT and '"0.489.0"' in KT,"versao 0.489.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 552" in g and 'versionName = "0.489.0"' in g,"gradle 552")
m=re.search(r"private fun fatorPoseGl1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl19 24 entradas")
ok("fatorPoseRf1920261228(pose) ?:\n        fatorPoseGl1920261228(pose) ?:\n        1f" in KT,"fatorPoseGl19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_GIL\b",KT))==2,"preload triplo19 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl19_*.png")))==24,"gil 24 gl19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl19_*.png")),"sombra sem duplicar gl19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 109" in wf and "esperado: 10027" in wf and "Gil 754 PNGs" in wf,"workflow 109/10027 gil 754")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==109 and total==10027,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.464.0"' in c3 and "FR_XG11_23 3217" in c3 and "EXTRA_EQ[2912]" in c3 and "extraGil11=carregarAtlas(extra_gil11_t3x," in c3 and "atlasResidente[10]&&!extraGil11" in c3 and "frame<3194?extraRafael11:extraGil11" in c3,"3ds 0.464.0 atlas extra_gil11 dono 10 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.352.0"' in cr and "#define NPOSE 2598" in cr and "#define TEX_MAX 2993" in cr and cr.count("POSE_XGL19_")>=24,"r36s 2.352.0 POSE_XGL19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==90,f"blend Gil {_blend}==90")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1037,f"blend total 11 {_total}==1037")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
