#!/usr/bin/env python3
"""Teste host triplo23 Nuscas 2026-12-29 (Mobile 0.527.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n23_{p}"')==1,f"n23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 81->57")
ok("TRIPLO23_NUSCAS_2026_12_29" in KT and '"0.527.0"' in KT,"versao 0.527.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 590" in g and 'versionName = "0.527.0"' in g,"gradle 590")
m=re.search(r"private fun fatorPoseN2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN23 24 entradas")
ok("fatorPoseBt2320261229(pose) ?:\n        fatorPoseN2320261229(pose) ?:\n        1f" in KT,"fatorPoseN23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_NUSCAS\b",KT))==2,"preload triplo23 nuscas")
ok("POSES_PRELOAD_TRIPLO22_NUSCAS +\n                        POSES_PRELOAD_TRIPLO23_NUSCAS +" in KT,"preload n23 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n23_*.png")))==24,"nuscas 24 n23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n23_*.png")),"sombra sem duplicar n23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 117" in wf and "esperado: 10939" in wf and "Nuscas 1062 PNGs" in wf,"workflow 117/10939 nuscas 1062")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==117 and total==10939,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.502.0"' in c3 and "FR_XN15_23 4129" in c3 and "EXTRA_EQ[3824]" in c3 and "extraNuscas15=carregarAtlas(extra_nuscas15_t3x," in c3 and "atlasResidente[2]&&!extraNuscas15" in c3 and "frame<4106?extraBatuta17:extraNuscas15" in c3 and "quem==2&&extraNuscas15" in c3,"3ds 0.502.0 atlas extra_nuscas15 dono 2")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.390.0"' in cr and "#define NPOSE 3510" in cr and "#define TEX_MAX 4001" in cr and cr.count("POSE_XN23_")>=24,"r36s 2.390.0 POSE_XN23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==57,f"blend Nuscas {_blend}==57")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==289,f"blend total 11 {_total}==289 (triplo23 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
