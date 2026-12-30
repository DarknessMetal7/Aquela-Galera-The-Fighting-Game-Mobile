#!/usr/bin/env python3
"""Teste host triplo24 Gil 2026-12-29 (Mobile 0.544.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl24_{p}"')==1,f"gl24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 20->17")
ok("TRIPLO24_GIL_2026_12_29" in KT and '"0.544.0"' in KT,"versao 0.544.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 607" in g and 'versionName = "0.544.0"' in g,"gradle 607")
m=re.search(r"private fun fatorPoseGl2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl24 24 entradas")
ok("fatorPoseRf2420261229(pose) ?:\n        fatorPoseGl2420261229(pose) ?:\n        1f" in KT,"fatorPoseGl24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_GIL\b",KT))==2,"preload triplo24 gil")
ok("POSES_PRELOAD_TRIPLO23_GIL +\n                        POSES_PRELOAD_TRIPLO24_GIL\n" in KT,"preload gl24 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl24_*.png")))==24,"gil 24 gl24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl24_*.png")),"sombra sem duplicar gl24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11347" in wf and "Gil 874 PNGs" in wf,"workflow 122/11347 gil 874")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11347,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.519.0"' in c3 and "FR_XG16_23 4537" in c3 and "EXTRA_EQ[4232]" in c3 and "extraGil16=carregarAtlas(extra_gil16_t3x," in c3 and "atlasResidente[10]&&!extraGil16" in c3 and "frame<4514?extraRafael16:extraGil16" in c3 and "quem==9&&extraRafael16" in c3 and "quem==10&&extraGil16" in c3,"3ds 0.519.0 atlas extra_gil16 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.407.0"' in cr and "#define NPOSE 3918" in cr and "#define TEX_MAX 4433" in cr and cr.count("POSE_XGL24_")>=24,"r36s 2.407.0 POSE_XGL24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==17,f"blend Gil {_blend}==17")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==140,f"blend total 11 {_total}==140")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
