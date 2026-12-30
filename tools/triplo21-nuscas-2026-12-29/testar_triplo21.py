#!/usr/bin/env python3
"""Teste host triplo21 Nuscas 2026-12-29 (Mobile 0.505.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n21_{p}"')==1,f"n21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 129->105")
ok("TRIPLO21_NUSCAS_2026_12_29" in KT and '"0.505.0"' in KT,"versao 0.505.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 568" in g and 'versionName = "0.505.0"' in g,"gradle 568")
m=re.search(r"private fun fatorPoseN2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN21 24 entradas")
ok("fatorPoseBt2120261229(pose) ?:\n        fatorPoseN2120261229(pose) ?:\n        1f" in KT,"fatorPoseN21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_NUSCAS\b",KT))==2,"preload triplo21 nuscas")
ok("POSES_PRELOAD_TRIPLO20_NUSCAS +\n                        POSES_PRELOAD_TRIPLO21_NUSCAS +" in KT,"preload n21 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n21_*.png")))==24,"nuscas 24 n21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n21_*.png")),"sombra sem duplicar n21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 111" in wf and "esperado: 10411" in wf and "Nuscas 1014 PNGs" in wf,"workflow 111/10411 nuscas 1014")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==111 and total==10411,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.480.0"' in c3 and "FR_XN13_23 3601" in c3 and "EXTRA_EQ[3296]" in c3 and "extraNuscas13=carregarAtlas(extra_nuscas13_t3x," in c3 and "atlasResidente[2]&&!extraNuscas13" in c3 and "frame<3578?extraBatuta15:extraNuscas13" in c3,"3ds 0.480.0 atlas extra_nuscas13 dono 2")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.368.0"' in cr and "#define NPOSE 2982" in cr and "#define TEX_MAX 3425" in cr and cr.count("POSE_XN21_")>=24,"r36s 2.368.0 POSE_XN21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==105,f"blend Nuscas {_blend}==105")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==701,f"blend total 11 {_total}==701 (triplo21 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
