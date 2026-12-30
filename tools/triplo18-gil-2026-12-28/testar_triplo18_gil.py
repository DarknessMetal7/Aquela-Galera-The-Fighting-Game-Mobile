#!/usr/bin/env python3
"""Teste host triplo18 Gil 2026-12-28 (Mobile 0.478.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl18_{p}"')==1,f"gl18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 138->114")
ok("TRIPLO18_GIL_2026_12_28" in KT and '"0.478.0"' in KT,"versao 0.478.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 541" in g and 'versionName = "0.478.0"' in g,"gradle 541")
m=re.search(r"private fun fatorPoseGl1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl18 24 entradas")
ok("fatorPoseRf1820261228(pose) ?:\n        fatorPoseGl1820261228(pose) ?:\n        1f" in KT,"fatorPoseGl18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_GIL\b",KT))==2,"preload triplo18 gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl18_*.png")))==24,"gil 24 gl18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl18_*.png")),"sombra sem duplicar gl18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 105" in wf and "esperado: 9763" in wf and "Gil 730 PNGs" in wf,"workflow 105/9763 gil 730")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==105 and total==9763,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.453.0"' in c3 and "FR_XG10_23 2953" in c3 and "EXTRA_EQ[2648]" in c3 and "extraGil10=carregarAtlas(extra_gil10_t3x," in c3 and "atlasResidente[10]&&!extraGil10" in c3 and "frame<2930?extraRafael10:extraGil10" in c3,"3ds 0.453.0 atlas extra_gil10 dono 10 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.341.0"' in cr and "#define NPOSE 2334" in cr and "#define TEX_MAX 2705" in cr and cr.count("POSE_XGL18_")>=24,"r36s 2.341.0 POSE_XGL18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==114,f"blend Gil {_blend}==114")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1270,f"blend total 11 {_total}==1270")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
