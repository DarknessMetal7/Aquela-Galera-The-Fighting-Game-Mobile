#!/usr/bin/env python3
"""Teste host triplo22 Gil 2026-12-29 (Mobile 0.522.0 local)."""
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
 ok(KT.count(f'QuadroAnim("gl22_{p}"')==1,f"gl22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("gl22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"gl22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 42->27")
ok("TRIPLO22_GIL_2026_12_29" in KT and '"0.522.0"' in KT,"versao 0.522.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 585" in g and 'versionName = "0.522.0"' in g,"gradle 585")
m=re.search(r"private fun fatorPoseGl2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseGl22 24 entradas")
ok("fatorPoseRf2220261229(pose) ?:\n        fatorPoseGl2220261229(pose) ?:\n        1f" in KT,"fatorPoseGl22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_GIL\b",KT))==2,"preload triplo22 gil")
ok("POSES_PRELOAD_TRIPLO21_GIL +\n                        POSES_PRELOAD_TRIPLO22_GIL\n" in KT,"preload gl22 no ramo gil")
copia=BASE/"mobile/app/src/main/assets/sprites/gil/skin1"
ok(len(list(copia.glob("gl22_*.png")))==24,"gil 24 gl22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("gl22_*.png")),"sombra sem duplicar gl22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 115" in wf and "esperado: 10819" in wf and "Gil 826 PNGs" in wf,"workflow 115/10819 gil 826")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==115 and total==10819,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.497.0"' in c3 and "FR_XG14_23 4009" in c3 and "EXTRA_EQ[3704]" in c3 and "extraGil14=carregarAtlas(extra_gil14_t3x," in c3 and "atlasResidente[10]&&!extraGil14" in c3 and "frame<3986?extraRafael14:extraGil14" in c3 and "quem==9&&extraRafael14" in c3 and "quem==10&&extraGil14" in c3,"3ds 0.497.0 atlas extra_gil14 dono 10")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.385.0"' in cr and "#define NPOSE 3390" in cr and "#define TEX_MAX 3857" in cr and cr.count("POSE_XGL22_")>=24,"r36s 2.385.0 POSE_XGL22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==27,f"blend Gil {_blend}==27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==398,f"blend total 11 {_total}==398")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
