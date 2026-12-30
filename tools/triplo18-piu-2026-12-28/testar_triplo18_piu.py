#!/usr/bin/env python3
"""Teste host triplo18 Piu 2026-12-28 (Mobile 0.474.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p18_{p}"')==1,f"p18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 138->114")
ok("TRIPLO18_PIU_2026_12_28" in KT and '"0.474.0"' in KT,"versao 0.474.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 537" in g and 'versionName = "0.474.0"' in g,"gradle 537")
m=re.search(r"private fun fatorPoseP1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP18 24 entradas")
ok("fatorPoseA1820261228(pose) ?:\n        fatorPoseP1820261228(pose) ?:\n        1f" in KT,"fatorPoseP18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_PIU\b",KT))==2,"preload triplo18 piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p18_*.png")))==24,"piu 24 p18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p18_*.png")),"sombra sem duplicar p18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9667" in wf and "Piu 943 PNGs" in wf,"workflow 103/9667 piu 943")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9667,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.449.0"' in c3 and "FR_XP11_23 2857" in c3 and "EXTRA_EQ[2552]" in c3 and "extraPiu11=carregarAtlas(extra_piu11_t3x," in c3 and "atlasResidente[3]&&!extraPiu11" in c3 and "frame<2834?extraAlex11:extraPiu11" in c3,"3ds 0.449.0 atlas extra_piu11 dono 3 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.337.0"' in cr and "#define NPOSE 2238" in cr and "#define TEX_MAX 2609" in cr and cr.count("POSE_XP18_")>=24,"r36s 2.337.0 POSE_XP18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==114,f"blend Piu {_blend}==114")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1342,f"blend total 11 {_total}==1342 (triplo18 Piu tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
