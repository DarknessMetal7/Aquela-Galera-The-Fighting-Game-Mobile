#!/usr/bin/env python3
"""Teste host triplo19 Alex 2026-12-28 (Mobile 0.484.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a19_{p}"')==1,f"a19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 169->145")
ok("TRIPLO19_ALEX_2026_12_28" in KT and '"0.484.0"' in KT,"versao 0.484.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 547" in g and 'versionName = "0.484.0"' in g,"gradle 547")
m=re.search(r"private fun fatorPoseA1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA19 24 entradas")
ok("fatorPoseN1920261228(pose) ?:\n        fatorPoseA1920261228(pose) ?:\n        1f" in KT,"fatorPoseA19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_ALEX\b",KT))==2,"preload triplo19 alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a19_*.png")))==24,"alex 24 a19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a19_*.png")),"sombra sem duplicar a19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 108" in wf and "esperado: 9907" in wf and "Alex 972 PNGs" in wf,"workflow 108/9907 alex 972")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==108 and total==9907,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.459.0"' in c3 and "FR_XA12_23 3097" in c3 and "EXTRA_EQ[2792]" in c3 and "extraAlex12=carregarAtlas(extra_alex12_t3x," in c3 and "atlasResidente[5]&&!extraAlex12" in c3 and "frame<3074?extraNuscas11:extraAlex12" in c3,"3ds 0.459.0 atlas extra_alex12 dono 5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.347.0"' in cr and "#define NPOSE 2478" in cr and "#define TEX_MAX 2873" in cr and cr.count("POSE_XA19_")>=24,"r36s 2.347.0 POSE_XA19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==145,f"blend Alex {_blend}==145")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1126,f"blend total 11 {_total}==1126 (triplo19 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
