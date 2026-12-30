#!/usr/bin/env python3
"""Teste host triplo22 Nuscas 2026-12-29 (Mobile 0.516.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n22_{p}"')==1,f"n22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 105->81")
ok("TRIPLO22_NUSCAS_2026_12_29" in KT and '"0.516.0"' in KT,"versao 0.516.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 579" in g and 'versionName = "0.516.0"' in g,"gradle 579")
m=re.search(r"private fun fatorPoseN2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN22 24 entradas")
ok("fatorPoseBt2220261229(pose) ?:\n        fatorPoseN2220261229(pose) ?:\n        1f" in KT,"fatorPoseN22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_NUSCAS\b",KT))==2,"preload triplo22 nuscas")
ok("POSES_PRELOAD_TRIPLO21_NUSCAS +\n                        POSES_PRELOAD_TRIPLO22_NUSCAS +" in KT,"preload n22 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n22_*.png")))==24,"nuscas 24 n22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n22_*.png")),"sombra sem duplicar n22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 114" in wf and "esperado: 10675" in wf and "Nuscas 1038 PNGs" in wf,"workflow 114/10675 nuscas 1038")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==114 and total==10675,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.491.0"' in c3 and "FR_XN14_23 3865" in c3 and "EXTRA_EQ[3560]" in c3 and "extraNuscas14=carregarAtlas(extra_nuscas14_t3x," in c3 and "atlasResidente[2]&&!extraNuscas14" in c3 and "frame<3842?extraBatuta16:extraNuscas14" in c3 and "quem==1&&extraBatuta16" in c3 and "quem==2&&extraNuscas14" in c3,"3ds 0.491.0 atlas extra_nuscas14 dono 2")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.379.0"' in cr and "#define NPOSE 3246" in cr and "#define TEX_MAX 3713" in cr and cr.count("POSE_XN22_")>=24,"r36s 2.379.0 POSE_XN22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==81,f"blend Nuscas {_blend}==81")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==485,f"blend total 11 {_total}==485 (triplo22 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
