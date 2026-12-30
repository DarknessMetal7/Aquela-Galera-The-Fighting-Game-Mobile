#!/usr/bin/env python3
"""Teste host triplo17 Nuscas 2026-12-28 (Mobile 0.461.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n17_{p}"')==1,f"n17_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n17_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n17_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 225->201")
ok("TRIPLO17_NUSCAS_2026_12_28" in KT and '"0.461.0"' in KT,"versao 0.461.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 524" in g and 'versionName = "0.461.0"' in g,"gradle 524")
m=re.search(r"private fun fatorPoseN1720261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN17 24 entradas")
ok("fatorPoseBt1720261228(pose) ?:\n        fatorPoseN1720261228(pose) ?:\n        1f" in KT,"fatorPoseN17 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO17_NUSCAS\b",KT))==2,"preload triplo17 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n17_*.png")))==24,"nuscas 24 n17_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n17_*.png")),"sombra sem duplicar n17_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 100" in wf and "esperado: 9355" in wf and "Nuscas 918 PNGs" in wf,"workflow 100/9355 nuscas 918")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==100 and total==9355,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.436.0"' in c3 and "FR_XN9_23 2545" in c3 and "EXTRA_EQ[2240]" in c3 and "extraNuscas9=carregarAtlas(extra_nuscas9_t3x," in c3 and "atlasResidente[2]&&!extraNuscas9" in c3 and "frame<2474?extraPv8:frame<2498?extraDarkness11:frame<2522?extraBatuta11:extraNuscas9" in c3,"3ds 0.436.0 atlas extra_nuscas9 dono 2 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.324.0"' in cr and "#define NPOSE 1926" in cr and "#define TEX_MAX 2273" in cr and cr.count("POSE_XN17_")>=24,"r36s 2.324.0 POSE_XN17")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==201,f"blend Nuscas {_blend}==201")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1630,f"blend total 11 {_total}==1630 (triplo17 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
