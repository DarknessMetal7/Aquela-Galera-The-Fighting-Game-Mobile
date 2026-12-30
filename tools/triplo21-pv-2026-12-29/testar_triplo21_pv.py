#!/usr/bin/env python3
"""Teste host triplo21 PV 2026-12-29 (Mobile 0.513.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv21_{p}"')==1,f"pv21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 54->30")
ok("TRIPLO21_PV_2026_12_29" in KT and '"0.513.0"' in KT,"versao 0.513.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 576" in g and 'versionName = "0.513.0"' in g,"gradle 576")
m=re.search(r"private fun fatorPosePv2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv21 24 entradas")
ok("fatorPoseJ2120261229(pose) ?:\n        fatorPosePv2120261229(pose) ?:\n        1f" in KT,"fatorPosePv21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_PV\b",KT))==2,"preload triplo21 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv21_*.png")))==24,"pv 24 pv21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv21_*.png")),"sombra sem duplicar pv21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 113" in wf and "esperado: 10603" in wf and "PV 802 PNGs" in wf,"workflow 113/10603 pv 802")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==113 and total==10603,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.488.0"' in c3 and "FR_XPV13_23 3793" in c3 and "EXTRA_EQ[3488]" in c3 and "extraPv13=carregarAtlas(extra_pv13_t3x," in c3 and "atlasResidente[11]&&!extraPv13" in c3 and "frame<3770?extraJao14:extraPv13" in c3,"3ds 0.488.0 atlas extra_pv13 dono 11 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.376.0"' in cr and "#define NPOSE 3174" in cr and "#define TEX_MAX 3617" in cr and cr.count("POSE_XPV21_")>=24,"r36s 2.376.0 POSE_XPV21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==30,f"blend PV {_blend}==30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==557,f"blend total 11 {_total}==557")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
