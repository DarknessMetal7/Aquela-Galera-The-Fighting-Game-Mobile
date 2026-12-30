#!/usr/bin/env python3
"""Teste host triplo19 Piu 2026-12-28 (Mobile 0.485.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p19_{p}"')==1,f"p19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 114->90")
ok("TRIPLO19_PIU_2026_12_28" in KT and '"0.485.0"' in KT,"versao 0.485.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 548" in g and 'versionName = "0.485.0"' in g,"gradle 548")
m=re.search(r"private fun fatorPoseP1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP19 24 entradas")
ok("fatorPoseA1920261228(pose) ?:\n        fatorPoseP1920261228(pose) ?:\n        1f" in KT,"fatorPoseP19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_PIU\b",KT))==2,"preload triplo19 piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p19_*.png")))==24,"piu 24 p19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p19_*.png")),"sombra sem duplicar p19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 109" in wf and "esperado: 9931" in wf and "Piu 967 PNGs" in wf,"workflow 109/9931 piu 967")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==109 and total==9931,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.460.0"' in c3 and "FR_XP12_23 3121" in c3 and "EXTRA_EQ[2816]" in c3 and "extraPiu12=carregarAtlas(extra_piu12_t3x," in c3 and "atlasResidente[3]&&!extraPiu12" in c3 and "frame<3098?extraAlex12:extraPiu12" in c3,"3ds 0.460.0 atlas extra_piu12 dono 3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.348.0"' in cr and "#define NPOSE 2502" in cr and "#define TEX_MAX 2897" in cr and cr.count("POSE_XP19_")>=24,"r36s 2.348.0 POSE_XP19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==90,f"blend Piu {_blend}==90")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1102,f"blend total 11 {_total}==1102 (triplo19 Piu tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
