#!/usr/bin/env python3
"""Teste host triplo27 PV 2026-12-29 (Mobile 0.571.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv27_{p}"')==1,f"pv27_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv27_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv27_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 0")
ok("TRIPLO27_PV_2026_12_29" in KT and '"0.571.0"' in KT,"versao 0.571.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 634" in g and 'versionName = "0.571.0"' in g,"gradle 634")
m=re.search(r"private fun fatorPosePv2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ27 24 entradas")
ok("fatorPoseJ2720261229(pose) ?:\n        fatorPosePv2720261229(pose) ?:\n        1f" in KT,"fatorPosePv27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_PV\b",KT))==2,"preload triplo27 pv")
ok("POSES_PRELOAD_TRIPLO25_PV +\n                        POSES_PRELOAD_TRIPLO27_PV +\n" in KT,"preload pv27 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv27_*.png")))==24,"pv 24 pv27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv27_*.png")),"sombra sem duplicar pv27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 129" in wf and "esperado: 11995" in wf and "PV 922 PNGs" in wf,"workflow 129/11995 pv 922")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==129 and total==11995,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.546.0"' in c3 and "FR_XPV18_23 5185" in c3 and "EXTRA_EQ[4880]" in c3 and "extraPv18=carregarAtlas(extra_pv18_t3x," in c3 and "atlasResidente[11]&&!extraPv18" in c3 and "frame<5162?extraJao19:extraPv18" in c3,"3ds 0.546.0 atlas extra_pv18 dono 11")
ok("frame<5162?7:11" in c3 and "frame<5162?extraJao19:extraPv18" in c3 and "frame<5162?frame-5138:frame-5162" in c3,"cadeias dono/atlas/indice pv18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.434.0"' in cr and "#define NPOSE 4566" in cr and "#define TEX_MAX 5153" in cr and cr.count("POSE_XPV27_")>=24,"r36s 2.434.0 POSE_XPV27")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==0,f"blend PV {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
