#!/usr/bin/env python3
"""Teste host triplo23 Gil 2026-12-29 (Mobile 0.533.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl23_{p}"')==1,f"gl23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 27->20")
ok("TRIPLO23_GIL_2026_12_29" in KT and '"0.533.0"' in KT,"versao 0.533.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 596" in g and 'versionName = "0.533.0"' in g,"gradle 596")
m=re.search(r"private fun fatorPoseGl2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl23 24 entradas")
ok("fatorPoseRf2320261229(pose) ?:\n        fatorPoseGl2320261229(pose) ?:\n        1f" in KT,"fatorPoseGl23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_GIL\b",KT))==2,"preload triplo23 gil")
ok("POSES_PRELOAD_TRIPLO22_GIL +\n                        POSES_PRELOAD_TRIPLO23_GIL\n" in KT,"preload gl23 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl23_*.png")))==24,"gil 24 gl23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl23_*.png")),"sombra sem duplicar gl23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 121" in wf and "esperado: 11083" in wf and "Gil 850 PNGs" in wf,"workflow 121/11083 gil 850")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==121 and total==11083,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.508.0"' in c3 and "FR_XG15_23 4273" in c3 and "EXTRA_EQ[3968]" in c3 and "extraGil15=carregarAtlas(extra_gil15_t3x," in c3 and "atlasResidente[10]&&!extraGil15" in c3 and "frame<4250?extraRafael15:extraGil15" in c3 and "quem==9&&extraRafael15" in c3 and "quem==10&&extraGil15" in c3,"3ds 0.508.0 atlas extra_gil15 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.396.0"' in cr and "#define NPOSE 3654" in cr and "#define TEX_MAX 4145" in cr and cr.count("POSE_XGL23_")>=24,"r36s 2.396.0 POSE_XGL23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==20,f"blend Gil {_blend}==20")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==231,f"blend total 11 {_total}==231")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
