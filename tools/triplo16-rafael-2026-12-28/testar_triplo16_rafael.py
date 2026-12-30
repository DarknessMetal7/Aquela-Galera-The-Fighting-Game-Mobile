#!/usr/bin/env python3
"""Teste host triplo16 Rafael 2026-12-28 (Mobile 0.455.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf16_{p}"')==1,f"rf16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 210->186")
ok("TRIPLO16_RAFAEL_2026_12_28" in KT and '"0.455.0"' in KT,"versao 0.455.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 518" in g and 'versionName = "0.455.0"' in g,"gradle 518")
m=re.search(r"private fun fatorPoseRf1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf16 24 entradas")
ok("fatorPoseSo1620261228(pose) ?:\n        fatorPoseRf1620261228(pose) ?:\n        1f" in KT,"fatorPoseRf16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_RAFAEL\b",KT))==2,"preload triplo16 rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf16_*.png")))==24,"rafael 24 rf16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf16_*.png")),"sombra sem duplicar rf16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9211" in wf and "Rafael 682 PNGs" in wf,"workflow 99/9211 rafael 682")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9211,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.430.0"' in c3 and "FR_XR8_23 2401" in c3 and "EXTRA_EQ[2096]" in c3 and "extraRafael8=carregarAtlas(extra_rafael8_t3x," in c3 and "atlasResidente[9]&&!extraRafael8" in c3,"3ds 0.430.0 atlas extra_rafael8 dono 9")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.318.0"' in cr and "#define NPOSE 1782" in cr and "#define TEX_MAX 2105" in cr and cr.count("POSE_XRF16_")>=24,"r36s 2.318.0 POSE_XRF16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==186,f"blend Rafael {_blend}==186")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
