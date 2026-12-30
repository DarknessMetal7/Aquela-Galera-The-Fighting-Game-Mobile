#!/usr/bin/env python3
"""Teste host triplo20 Batuta 2026-12-28 (Mobile 0.493.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt20_{p}"')==1,f"bt20_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt20_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt20_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 108->84")
ok("TRIPLO20_BATUTA_2026_12_28" in KT and '"0.493.0"' in KT,"versao 0.493.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 556" in g and 'versionName = "0.493.0"' in g,"gradle 556")
m=re.search(r"private fun fatorPoseBt2020261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk20 24 entradas")
ok("fatorPoseDk2020261228(pose) ?:\n        fatorPoseBt2020261228(pose) ?:\n        1f" in KT,"fatorPoseDk20 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO20_BATUTA\b",KT))==2,"preload triplo20 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt20_*.png")))==24,"rodolpho 24 bt20_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt20_*.png")),"sombra sem duplicar bt20_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 110" in wf and "esperado: 10123" in wf and "Batuta 1035 PNGs" in wf,"workflow 110/10123 rodolpho 1035")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==110 and total==10123,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.468.0"' in c3 and "FR_XB14_23 3313" in c3 and "EXTRA_EQ[3008]" in c3 and "extraBatuta14=carregarAtlas(extra_batuta14_t3x," in c3 and "atlasResidente[1]&&!extraBatuta14" in c3 and "frame<3290?extraDarkness14:extraBatuta14" in c3,"3ds 0.468.0 atlas extra_batuta14 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.356.0"' in cr and "#define NPOSE 2694" in cr and "#define TEX_MAX 3113" in cr and cr.count("POSE_XB20_")>=24,"r36s 2.356.0 POSE_XB20")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==84,f"blend Batuta {_blend}==84")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==941,f"blend total 11 {_total}==941 (triplo20 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
