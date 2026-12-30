#!/usr/bin/env python3
"""Teste host triplo20 Nuscas 2026-12-28 (Mobile 0.494.0 local)."""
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
 ok(KT.count(f'QuadroAnim("n20_{p}"')==1,f"n20_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("n20_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"n20_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 153->129")
ok("TRIPLO20_NUSCAS_2026_12_28" in KT and '"0.494.0"' in KT,"versao 0.494.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 557" in g and 'versionName = "0.494.0"' in g,"gradle 557")
m=re.search(r"private fun fatorPoseN2020261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseN20 24 entradas")
ok("fatorPoseBt2020261228(pose) ?:\n        fatorPoseN2020261228(pose) ?:\n        1f" in KT,"fatorPoseN20 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO20_NUSCAS\b",KT))==2,"preload triplo20 nuscas")
copia=BASE/"mobile/app/src/main/assets/sprites/nuscas/skin1"
ok(len(list(copia.glob("n20_*.png")))==24,"nuscas 24 n20_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("n20_*.png")),"sombra sem duplicar n20_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 110" in wf and "esperado: 10147" in wf and "Nuscas 990 PNGs" in wf,"workflow 110/10147 nuscas 990")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==110 and total==10147,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.469.0"' in c3 and "FR_XN12_23 3337" in c3 and "EXTRA_EQ[3032]" in c3 and "extraNuscas12=carregarAtlas(extra_nuscas12_t3x," in c3 and "atlasResidente[2]&&!extraNuscas12" in c3 and "frame<3314?extraBatuta14:extraNuscas12" in c3 and c3.count("quem==0&&extraDarkness14")==1 and "quem==1&&extraBatuta14" in c3,"3ds 0.469.0 atlas extra_nuscas12 dono 2 free batuta14 corrigido")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.357.0"' in cr and "#define NPOSE 2718" in cr and "#define TEX_MAX 3137" in cr and cr.count("POSE_XN20_")>=24,"r36s 2.357.0 POSE_XN20")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("u_b_')
ok(_blend==129,f"blend Nuscas {_blend}==129")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==917,f"blend total 11 {_total}==917 (triplo20 Nuscas tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
