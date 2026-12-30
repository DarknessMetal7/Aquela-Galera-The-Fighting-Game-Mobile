#!/usr/bin/env python3
"""Teste host triplo21 Rafael 2026-12-29 (Mobile 0.510.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf21_{p}"')==1,f"rf21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 90->66")
ok("TRIPLO21_RAFAEL_2026_12_29" in KT and '"0.510.0"' in KT,"versao 0.510.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 573" in g and 'versionName = "0.510.0"' in g,"gradle 573")
m=re.search(r"private fun fatorPoseRf2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf21 24 entradas")
ok("fatorPoseSo2120261229(pose) ?:\n        fatorPoseRf2120261229(pose) ?:\n        1f" in KT,"fatorPoseRf21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_RAFAEL\b",KT))==2,"preload triplo21 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf21_*.png")))==24,"rafael 24 rf21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf21_*.png")),"sombra sem duplicar rf21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 112" in wf and "esperado: 10531" in wf and "Rafael 802 PNGs" in wf,"workflow 112/10531 rafael 802")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==112 and total==10531,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.485.0"' in c3 and "FR_XR13_23 3721" in c3 and "EXTRA_EQ[3416]" in c3 and "extraRafael13=carregarAtlas(extra_rafael13_t3x," in c3 and "atlasResidente[9]&&!extraRafael13" in c3 and "frame<3698?extraSombra15:extraRafael13" in c3,"3ds 0.485.0 atlas extra_rafael13 dono 9 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.373.0"' in cr and "#define NPOSE 3102" in cr and "#define TEX_MAX 3545" in cr and cr.count("POSE_XRF21_")>=24,"r36s 2.373.0 POSE_XRF21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==66,f"blend Rafael {_blend}==66")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==629,f"blend total 11 {_total}==629")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
