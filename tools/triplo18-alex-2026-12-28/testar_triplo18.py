#!/usr/bin/env python3
"""Teste host triplo18 Alex 2026-12-28 (Mobile 0.473.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a18_{p}"')==1,f"a18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 193->169")
ok("TRIPLO18_ALEX_2026_12_28" in KT and '"0.473.0"' in KT,"versao 0.473.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 536" in g and 'versionName = "0.473.0"' in g,"gradle 536")
m=re.search(r"private fun fatorPoseA1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA18 24 entradas")
ok("fatorPoseN1820261228(pose) ?:\n        fatorPoseA1820261228(pose) ?:\n        1f" in KT,"fatorPoseA18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_ALEX\b",KT))==2,"preload triplo18 alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a18_*.png")))==24,"alex 24 a18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a18_*.png")),"sombra sem duplicar a18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9643" in wf and "Alex 948 PNGs" in wf,"workflow 103/9643 alex 948")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9643,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.448.0"' in c3 and "FR_XA11_23 2833" in c3 and "EXTRA_EQ[2528]" in c3 and "extraAlex11=carregarAtlas(extra_alex11_t3x," in c3 and "atlasResidente[5]&&!extraAlex11" in c3 and "frame<2810?extraNuscas10:extraAlex11" in c3,"3ds 0.448.0 atlas extra_alex11 dono 5 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.336.0"' in cr and "#define NPOSE 2214" in cr and "#define TEX_MAX 2585" in cr and cr.count("POSE_XA18_")>=24,"r36s 2.336.0 POSE_XA18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==169,f"blend Alex {_blend}==169")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1366,f"blend total 11 {_total}==1366 (triplo18 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
