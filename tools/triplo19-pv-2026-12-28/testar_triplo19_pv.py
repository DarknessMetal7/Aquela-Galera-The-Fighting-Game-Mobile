#!/usr/bin/env python3
"""Teste host triplo19 PV 2026-12-28 (Mobile 0.491.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv19_{p}"')==1,f"pv19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 102->78")
ok("TRIPLO19_PV_2026_12_28" in KT and '"0.491.0"' in KT,"versao 0.491.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 554" in g and 'versionName = "0.491.0"' in g,"gradle 554")
m=re.search(r"private fun fatorPosePv1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv19 24 entradas")
ok("fatorPoseJ1920261228(pose) ?:\n        fatorPosePv1920261228(pose) ?:\n        1f" in KT,"fatorPosePv19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_PV\b",KT))==2,"preload triplo19 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv19_*.png")))==24,"pv 24 pv19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv19_*.png")),"sombra sem duplicar pv19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 109" in wf and "esperado: 10075" in wf and "PV 754 PNGs" in wf,"workflow 109/10075 pv 754")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==109 and total==10075,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.466.0"' in c3 and "FR_XPV11_23 3265" in c3 and "EXTRA_EQ[2960]" in c3 and "extraPv11=carregarAtlas(extra_pv11_t3x," in c3 and "atlasResidente[11]&&!extraPv11" in c3 and "frame<3242?extraJao12:extraPv11" in c3,"3ds 0.466.0 atlas extra_pv11 dono 11 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.354.0"' in cr and "#define NPOSE 2646" in cr and "#define TEX_MAX 3041" in cr and cr.count("POSE_XPV19_")>=24,"r36s 2.354.0 POSE_XPV19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==78,f"blend PV {_blend}==78")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==989,f"blend total 11 {_total}==989")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
