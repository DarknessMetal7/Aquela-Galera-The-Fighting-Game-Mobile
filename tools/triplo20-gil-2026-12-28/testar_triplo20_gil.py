#!/usr/bin/env python3
"""Teste host triplo20 Gil 2026-12-28 (Mobile 0.500.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl20_{p}"')==1,f"gl20_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl20_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl20_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 90->66")
ok("TRIPLO20_GIL_2026_12_28" in KT and '"0.500.0"' in KT,"versao 0.500.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 563" in g and 'versionName = "0.500.0"' in g,"gradle 563")
m=re.search(r"private fun fatorPoseGl2020261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl20 24 entradas")
ok("fatorPoseRf2020261228(pose) ?:\n        fatorPoseGl2020261228(pose) ?:\n        1f" in KT,"fatorPoseGl20 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO20_GIL\b",KT))==2,"preload triplo20 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl20_*.png")))==24,"gil 24 gl20_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl20_*.png")),"sombra sem duplicar gl20_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 111" in wf and "esperado: 10291" in wf and "Gil 778 PNGs" in wf,"workflow 111/10291 gil 778")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==111 and total==10291,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.475.0"' in c3 and "FR_XG12_23 3481" in c3 and "EXTRA_EQ[3176]" in c3 and "extraGil12=carregarAtlas(extra_gil12_t3x," in c3 and "atlasResidente[10]&&!extraGil12" in c3 and "frame<3458?extraRafael12:extraGil12" in c3,"3ds 0.475.0 atlas extra_gil12 dono 10 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.363.0"' in cr and "#define NPOSE 2862" in cr and "#define TEX_MAX 3281" in cr and cr.count("POSE_XGL20_")>=24,"r36s 2.363.0 POSE_XGL20")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==66,f"blend Gil {_blend}==66")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==821,f"blend total 11 {_total}==821")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
