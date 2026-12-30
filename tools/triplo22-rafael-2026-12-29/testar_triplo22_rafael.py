#!/usr/bin/env python3
"""Teste host triplo22 Rafael 2026-12-29 (Mobile 0.521.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf22_{p}"')==1,f"rf22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 66->42")
ok("TRIPLO22_RAFAEL_2026_12_29" in KT and '"0.521.0"' in KT,"versao 0.521.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 584" in g and 'versionName = "0.521.0"' in g,"gradle 584")
m=re.search(r"private fun fatorPoseRf2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf22 24 entradas")
ok("fatorPoseSo2220261229(pose) ?:\n        fatorPoseRf2220261229(pose) ?:\n        1f" in KT,"fatorPoseRf22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_RAFAEL\b",KT))==2,"preload triplo22 rafael")
ok("POSES_PRELOAD_TRIPLO21_RAFAEL +\n                        POSES_PRELOAD_TRIPLO22_RAFAEL\n" in KT,"preload rf22 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf22_*.png")))==24,"rafael 24 rf22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf22_*.png")),"sombra sem duplicar rf22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 115" in wf and "esperado: 10795" in wf and "Rafael 826 PNGs" in wf,"workflow 115/10795 rafael 826")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==115 and total==10795,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.496.0"' in c3 and "FR_XR14_23 3985" in c3 and "EXTRA_EQ[3680]" in c3 and "extraRafael14=carregarAtlas(extra_rafael14_t3x," in c3 and "atlasResidente[9]&&!extraRafael14" in c3 and "frame<3962?extraSombra16:extraRafael14" in c3 and "quem==6&&extraSombra16" in c3 and "quem==9&&extraRafael14" in c3,"3ds 0.496.0 atlas extra_rafael14 dono 9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.384.0"' in cr and "#define NPOSE 3366" in cr and "#define TEX_MAX 3833" in cr and cr.count("POSE_XRF22_")>=24,"r36s 2.384.0 POSE_XRF22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==42,f"blend Rafael {_blend}==42")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==413,f"blend total 11 {_total}==413")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
