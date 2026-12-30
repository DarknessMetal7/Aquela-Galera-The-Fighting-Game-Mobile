#!/usr/bin/env python3
"""Teste host triplo18 Rafael 2026-12-28 (Mobile 0.477.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf18_{p}"')==1,f"rf18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 162->138")
ok("TRIPLO18_RAFAEL_2026_12_28" in KT and '"0.477.0"' in KT,"versao 0.477.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 540" in g and 'versionName = "0.477.0"' in g,"gradle 540")
m=re.search(r"private fun fatorPoseRf1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf18 24 entradas")
ok("fatorPoseSo1820261228(pose) ?:\n        fatorPoseRf1820261228(pose) ?:\n        1f" in KT,"fatorPoseRf18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_RAFAEL\b",KT))==2,"preload triplo18 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf18_*.png")))==24,"rafael 24 rf18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf18_*.png")),"sombra sem duplicar rf18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 104" in wf and "esperado: 9739" in wf and "Rafael 730 PNGs" in wf,"workflow 104/9739 rafael 730")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==104 and total==9739,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.452.0"' in c3 and "FR_XR10_23 2929" in c3 and "EXTRA_EQ[2624]" in c3 and "extraRafael10=carregarAtlas(extra_rafael10_t3x," in c3 and "atlasResidente[9]&&!extraRafael10" in c3 and "frame<2906?extraSombra12:extraRafael10" in c3,"3ds 0.452.0 atlas extra_rafael10 dono 9 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.340.0"' in cr and "#define NPOSE 2310" in cr and "#define TEX_MAX 2681" in cr and cr.count("POSE_XRF18_")>=24,"r36s 2.340.0 POSE_XRF18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==138,f"blend Rafael {_blend}==138")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1294,f"blend total 11 {_total}==1294")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
