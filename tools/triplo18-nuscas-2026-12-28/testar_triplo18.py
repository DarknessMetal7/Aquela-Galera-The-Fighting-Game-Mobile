#!/usr/bin/env python3
"""Teste host triplo18 Nuscas 2026-12-28 (Mobile 0.472.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n18_{p}"')==1,f"n18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 201->177")
ok("TRIPLO18_NUSCAS_2026_12_28" in KT and '"0.472.0"' in KT,"versao 0.472.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 535" in g and 'versionName = "0.472.0"' in g,"gradle 535")
m=re.search(r"private fun fatorPoseN1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN18 24 entradas")
ok("fatorPoseBt1820261228(pose) ?:\n        fatorPoseN1820261228(pose) ?:\n        1f" in KT,"fatorPoseN18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_NUSCAS\b",KT))==2,"preload triplo18 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n18_*.png")))==24,"nuscas 24 n18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n18_*.png")),"sombra sem duplicar n18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9619" in wf and "Nuscas 942 PNGs" in wf,"workflow 103/9619 nuscas 942")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9619,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.447.0"' in c3 and "FR_XN10_23 2809" in c3 and "EXTRA_EQ[2504]" in c3 and "extraNuscas10=carregarAtlas(extra_nuscas10_t3x," in c3 and "atlasResidente[2]&&!extraNuscas10" in c3 and "frame<2786?extraBatuta12:extraNuscas10" in c3,"3ds 0.447.0 atlas extra_nuscas10 dono 2 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.335.0"' in cr and "#define NPOSE 2190" in cr and "#define TEX_MAX 2561" in cr and cr.count("POSE_XN18_")>=24,"r36s 2.335.0 POSE_XN18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==177,f"blend Nuscas {_blend}==177")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1390,f"blend total 11 {_total}==1390 (triplo18 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
