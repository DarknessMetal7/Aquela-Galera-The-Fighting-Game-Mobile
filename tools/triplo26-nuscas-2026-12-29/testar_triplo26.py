#!/usr/bin/env python3
"""Teste host triplo26 Nuscas 2026-12-29 (Mobile 0.558.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n26_{p}"')==1,f"n26_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n26_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n26_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 9->0")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("u_b_"))==9,"9 slots blend substituidos + 15 referencia repetida")
ok("TRIPLO26_NUSCAS_2026_12_29" in KT and '"0.558.0"' in KT,"versao 0.558.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 621" in g and 'versionName = "0.558.0"' in g,"gradle 621")
m=re.search(r"private fun fatorPoseN2620261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN26 24 entradas")
ok("fatorPosePv2520261229(pose) ?:\n        fatorPoseN2620261229(pose) ?:\n        1f" in KT,"fatorPoseN26 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO26_NUSCAS\b",KT))==2,"preload triplo26 nuscas")
ok("POSES_PRELOAD_TRIPLO25_NUSCAS +\n                        POSES_PRELOAD_TRIPLO26_NUSCAS +" in KT,"preload n26 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n26_*.png")))==24,"nuscas 24 n26_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n26_*.png")),"sombra sem duplicar n26_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11683" in wf and "Nuscas 1134 PNGs" in wf,"workflow 126/11683 nuscas 1134")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11683,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.533.0"' in c3 and "FR_XN18_23 4873" in c3 and "EXTRA_EQ[4568]" in c3 and "extraNuscas18=carregarAtlas(extra_nuscas18_t3x," in c3 and "atlasResidente[2]&&!extraNuscas18" in c3 and "frame<4850?extraPv17:extraNuscas18" in c3,"3ds 0.533.0 atlas extra_nuscas18 dono 2")
ok("frame<4826?7:frame<4850?11:2;" in c3 and "frame<4826?extraJao18:frame<4850?extraPv17:extraNuscas18;" in c3 and "frame<4826?frame-4802:frame<4850?frame-4826:frame-4850;" in c3,"cadeias dono/atlas/indice nuscas18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.421.0"' in cr and "#define NPOSE 4254" in cr and "#define TEX_MAX 4817" in cr and cr.count("POSE_XN26_")>=24,"r36s 2.421.0 POSE_XN26")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==0,f"blend Nuscas {_blend}==0 derivados zerados")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==5,f"blend total 11 {_total}==5 (triplo26 Nuscas tirou 9; restam Alex 1 Rafael 4)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
