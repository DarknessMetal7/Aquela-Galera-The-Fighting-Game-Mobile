#!/usr/bin/env python3
"""Teste host triplo25 PV 2026-12-29 (Mobile 0.557.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv25_{p}"')==1,f"pv25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 5->0")
ok("TRIPLO25_PV_2026_12_29" in KT and '"0.557.0"' in KT,"versao 0.557.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 620" in g and 'versionName = "0.557.0"' in g,"gradle 620")
m=re.search(r"private fun fatorPosePv2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv25 24 entradas")
ok("fatorPoseJ2520261229(pose) ?:\n        fatorPosePv2520261229(pose) ?:\n        1f" in KT,"fatorPosePv25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_PV\b",KT))==2,"preload triplo25 pv")
ok("POSES_PRELOAD_TRIPLO24_PV +\n                        POSES_PRELOAD_TRIPLO25_PV +\n                        POSES_PRELOAD_TRIPLO23 +\n" in KT,"preload pv25 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv25_*.png")))==24,"pv 24 pv25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv25_*.png")),"sombra sem duplicar pv25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11659" in wf and "PV 898 PNGs" in wf,"workflow 126/11659 pv 898")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11659,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.532.0"' in c3 and "FR_XPV17_23 4849" in c3 and "EXTRA_EQ[4544]" in c3 and "extraPv17=carregarAtlas(extra_pv17_t3x," in c3 and "atlasResidente[11]&&!extraPv17" in c3 and "frame<4826?extraJao18:extraPv17" in c3 and "quem==7&&extraJao18" in c3 and "quem==11&&extraPv17" in c3,"3ds 0.532.0 atlas extra_pv17 dono 11")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.420.0"' in cr and "#define NPOSE 4230" in cr and "#define TEX_MAX 4769" in cr and cr.count("POSE_XPV25_")>=24,"r36s 2.420.0 POSE_XPV25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==0,f"blend PV {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==14,f"blend total 11 {_total}==14")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
