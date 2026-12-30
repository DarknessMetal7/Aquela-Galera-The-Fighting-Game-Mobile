#!/usr/bin/env python3
"""Teste host triplo26 Rafael 2026-12-29 (Mobile 0.554.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf26_{p}"')==1,f"rf26_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf26_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf26_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 4->0")
ok("TRIPLO26_RAFAEL_2026_12_29" in KT and '"0.560.0"' in KT,"versao 0.560.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 623" in g and 'versionName = "0.560.0"' in g,"gradle 623")
m=re.search(r"private fun fatorPoseRf2620261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf26 24 entradas")
ok("fatorPoseA2620261229(pose) ?:\n        fatorPoseRf2620261229(pose) ?:\n        1f" in KT,"fatorPoseRf26 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO26_RAFAEL\b",KT))==2,"preload triplo26 rafael")
ok("POSES_PRELOAD_TRIPLO25_RAFAEL +\n                        POSES_PRELOAD_TRIPLO26_RAFAEL\n" in KT,"preload rf26 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf26_*.png")))==24,"rafael 24 rf26_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf26_*.png")),"sombra sem duplicar rf26_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11731" in wf and "Rafael 922 PNGs" in wf,"workflow 126/11731 rafael 922")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11731,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.535.0"' in c3 and "FR_XR18_23 4921" in c3 and "EXTRA_EQ[4616]" in c3 and "extraRafael18=carregarAtlas(extra_rafael18_t3x," in c3 and "atlasResidente[9]&&!extraRafael18" in c3 and "frame<4898?extraAlex19:extraRafael18" in c3,"3ds 0.535.0 atlas extra_rafael18 dono 9")
ok("frame<4898?5:9" in c3 and "frame<4898?extraAlex19:extraRafael18" in c3 and "frame<4898?frame-4874:frame-4898" in c3,"cadeias dono/atlas/indice rafael18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.423.0"' in cr and "#define NPOSE 4302" in cr and "#define TEX_MAX 4865" in cr and cr.count("POSE_XRF26_")>=24,"r36s 2.423.0 POSE_XRF26")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==0,f"blend Rafael {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
