#!/usr/bin/env python3
"""Teste host triplo23 Rafael 2026-12-29 (Mobile 0.532.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf23_{p}"')==1,f"rf23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 42->33")
ok("TRIPLO23_RAFAEL_2026_12_29" in KT and '"0.532.0"' in KT,"versao 0.532.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 595" in g and 'versionName = "0.532.0"' in g,"gradle 595")
m=re.search(r"private fun fatorPoseRf2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf23 24 entradas")
ok("fatorPoseSo2320261229(pose) ?:\n        fatorPoseRf2320261229(pose) ?:\n        1f" in KT,"fatorPoseRf23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_RAFAEL\b",KT))==2,"preload triplo23 rafael")
ok("POSES_PRELOAD_TRIPLO22_RAFAEL +\n                        POSES_PRELOAD_TRIPLO23_RAFAEL\n" in KT,"preload rf23 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf23_*.png")))==24,"rafael 24 rf23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf23_*.png")),"sombra sem duplicar rf23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 120" in wf and "esperado: 11059" in wf and "Rafael 850 PNGs" in wf,"workflow 120/11059 rafael 850")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==120 and total==11059,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.507.0"' in c3 and "FR_XR15_23 4249" in c3 and "EXTRA_EQ[3944]" in c3 and "extraRafael15=carregarAtlas(extra_rafael15_t3x," in c3 and "atlasResidente[9]&&!extraRafael15" in c3 and "frame<4226?extraSombra17:extraRafael15" in c3 and "quem==6&&extraSombra17" in c3 and "quem==9&&extraRafael15" in c3,"3ds 0.507.0 atlas extra_rafael15 dono 9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.395.0"' in cr and "#define NPOSE 3630" in cr and "#define TEX_MAX 4121" in cr and cr.count("POSE_XRF23_")>=24,"r36s 2.395.0 POSE_XRF23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==33,f"blend Rafael {_blend}==33")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==238,f"blend total 11 {_total}==238")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
