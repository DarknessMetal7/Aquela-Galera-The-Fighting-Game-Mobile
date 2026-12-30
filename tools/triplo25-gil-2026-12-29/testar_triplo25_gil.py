#!/usr/bin/env python3
"""Teste host triplo25 Gil 2026-12-29 (Mobile 0.555.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl25_{p}"')==1,f"gl25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 17->0")
ok("TRIPLO25_GIL_2026_12_29" in KT and '"0.555.0"' in KT,"versao 0.555.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 618" in g and 'versionName = "0.555.0"' in g,"gradle 618")
m=re.search(r"private fun fatorPoseGl2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl25 24 entradas")
ok("fatorPoseRf2520261229(pose) ?:\n        fatorPoseGl2520261229(pose) ?:\n        1f" in KT,"fatorPoseGl25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_GIL\b",KT))==2,"preload triplo25 gil")
ok("POSES_PRELOAD_TRIPLO24_GIL +\n                        POSES_PRELOAD_TRIPLO25_GIL\n" in KT,"preload gl25 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl25_*.png")))==24,"gil 24 gl25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl25_*.png")),"sombra sem duplicar gl25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 125" in wf and "esperado: 11611" in wf and "Gil 898 PNGs" in wf,"workflow 125/11611 gil 898")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==125 and total==11611,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.530.0"' in c3 and "FR_XG17_23 4801" in c3 and "EXTRA_EQ[4496]" in c3 and "extraGil17=carregarAtlas(extra_gil17_t3x," in c3 and "atlasResidente[10]&&!extraGil17" in c3 and "frame<4778?extraRafael17:extraGil17" in c3 and "quem==9&&extraRafael17" in c3 and "quem==10&&extraGil17" in c3,"3ds 0.530.0 atlas extra_gil17 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.418.0"' in cr and "#define NPOSE 4182" in cr and "#define TEX_MAX 4721" in cr and cr.count("POSE_XGL25_")>=24,"r36s 2.418.0 POSE_XGL25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==0,f"blend Gil {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==30,f"blend total 11 {_total}==30")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
