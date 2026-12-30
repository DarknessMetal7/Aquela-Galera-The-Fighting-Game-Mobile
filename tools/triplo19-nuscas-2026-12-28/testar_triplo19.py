#!/usr/bin/env python3
"""Teste host triplo19 Nuscas 2026-12-28 (Mobile 0.483.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n19_{p}"')==1,f"n19_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n19_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n19_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 177->153")
ok("TRIPLO19_NUSCAS_2026_12_28" in KT and '"0.483.0"' in KT,"versao 0.483.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 546" in g and 'versionName = "0.483.0"' in g,"gradle 546")
m=re.search(r"private fun fatorPoseN1920261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN19 24 entradas")
ok("fatorPoseBt1920261228(pose) ?:\n        fatorPoseN1920261228(pose) ?:\n        1f" in KT,"fatorPoseN19 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO19_NUSCAS\b",KT))==2,"preload triplo19 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n19_*.png")))==24,"nuscas 24 n19_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n19_*.png")),"sombra sem duplicar n19_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 108" in wf and "esperado: 9883" in wf and "Nuscas 966 PNGs" in wf,"workflow 108/9883 nuscas 966")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==108 and total==9883,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.458.0"' in c3 and "FR_XN11_23 3073" in c3 and "EXTRA_EQ[2768]" in c3 and "extraNuscas11=carregarAtlas(extra_nuscas11_t3x," in c3 and "atlasResidente[2]&&!extraNuscas11" in c3 and "frame<3050?extraBatuta13:extraNuscas11" in c3,"3ds 0.458.0 atlas extra_nuscas11 dono 2")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.346.0"' in cr and "#define NPOSE 2454" in cr and "#define TEX_MAX 2849" in cr and cr.count("POSE_XN19_")>=24,"r36s 2.346.0 POSE_XN19")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==153,f"blend Nuscas {_blend}==153")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1150,f"blend total 11 {_total}==1150 (triplo19 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
