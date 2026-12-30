#!/usr/bin/env python3
"""Teste host triplo25 Nuscas 2026-12-29 (Mobile 0.549.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n25_{p}"')==1,f"n25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 33->9")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("u_b_"))==24,"24 slots blend substituidos")
ok("TRIPLO25_NUSCAS_2026_12_29" in KT and '"0.549.0"' in KT,"versao 0.549.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 612" in g and 'versionName = "0.549.0"' in g,"gradle 612")
m=re.search(r"private fun fatorPoseN2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN25 24 entradas")
ok("fatorPoseBt2520261229(pose) ?:\n        fatorPoseN2520261229(pose) ?:\n        1f" in KT,"fatorPoseN25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_NUSCAS\b",KT))==2,"preload triplo25 nuscas")
ok("POSES_PRELOAD_TRIPLO24_NUSCAS +\n                        POSES_PRELOAD_TRIPLO25_NUSCAS +" in KT,"preload n25 no ramo nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n25_*.png")))==24,"nuscas 24 n25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n25_*.png")),"sombra sem duplicar n25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 123" in wf and "esperado: 11467" in wf and "Nuscas 1110 PNGs" in wf,"workflow 123/11467 nuscas 1110")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==123 and total==11467,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.524.0"' in c3 and "FR_XN17_23 4657" in c3 and "EXTRA_EQ[4352]" in c3 and "extraNuscas17=carregarAtlas(extra_nuscas17_t3x," in c3 and "atlasResidente[2]&&!extraNuscas17" in c3 and "frame<4634?extraBatuta19:extraNuscas17" in c3,"3ds 0.524.0 atlas extra_nuscas17 dono 2")
ok("frame<4610?0:frame<4634?1:2" in c3 and "frame<4610?extraDarkness19:frame<4634?extraBatuta19:extraNuscas17" in c3 and "frame<4610?frame-4586:frame<4634?frame-4610:frame-4634" in c3,"cadeias dono/atlas/indice nuscas17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.412.0"' in cr and "#define NPOSE 4038" in cr and "#define TEX_MAX 4577" in cr and cr.count("POSE_XN25_")>=24,"r36s 2.412.0 POSE_XN25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==9,f"blend Nuscas {_blend}==9")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==94,f"blend total 11 {_total}==94 (triplo25 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
