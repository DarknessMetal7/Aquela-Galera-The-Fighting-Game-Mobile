#!/usr/bin/env python3
"""Teste host triplo24 Nuscas 2026-12-29 (Mobile 0.538.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n24_{p}"')==1,f"n24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 57->33")
ok("TRIPLO24_NUSCAS_2026_12_29" in KT and '"0.538.0"' in KT,"versao 0.538.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 601" in g and 'versionName = "0.538.0"' in g,"gradle 601")
m=re.search(r"private fun fatorPoseN2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN24 24 entradas")
ok("fatorPoseBt2420261229(pose) ?:\n        fatorPoseN2420261229(pose) ?:\n        1f" in KT,"fatorPoseN24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_NUSCAS\b",KT))==2,"preload triplo24 nuscas")
ok("POSES_PRELOAD_TRIPLO23_NUSCAS +\n                        POSES_PRELOAD_TRIPLO24_NUSCAS +" in KT,"preload n24 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n24_*.png")))==24,"nuscas 24 n24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n24_*.png")),"sombra sem duplicar n24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11203" in wf and "Nuscas 1086 PNGs" in wf,"workflow 122/11203 nuscas 1086")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11203,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.513.0"' in c3 and "FR_XN16_23 4393" in c3 and "EXTRA_EQ[4088]" in c3 and "extraNuscas16=carregarAtlas(extra_nuscas16_t3x," in c3 and "atlasResidente[2]&&!extraNuscas16" in c3 and "frame<4370?extraBatuta18:extraNuscas16" in c3,"3ds 0.513.0 atlas extra_nuscas16 dono 2")
ok("frame<4346?0:frame<4370?1:2" in c3 and "frame<4346?extraDarkness18:frame<4370?extraBatuta18:extraNuscas16" in c3 and "frame<4346?frame-4322:frame<4370?frame-4346:frame-4370" in c3,"cadeias dono/atlas/indice nuscas16")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.401.0"' in cr and "#define NPOSE 3774" in cr and "#define TEX_MAX 4289" in cr and cr.count("POSE_XN24_")>=24,"r36s 2.401.0 POSE_XN24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==33,f"blend Nuscas {_blend}==33")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==173,f"blend total 11 {_total}==173 (triplo24 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
