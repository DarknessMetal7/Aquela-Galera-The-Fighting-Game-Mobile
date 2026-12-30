#!/usr/bin/env python3
"""Teste host triplo20 Alex 2026-12-28 (Mobile 0.495.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a20_{p}"')==1,f"a20_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a20_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a20_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 145->121")
ok("TRIPLO20_ALEX_2026_12_28" in KT and '"0.495.0"' in KT,"versao 0.495.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 558" in g and 'versionName = "0.495.0"' in g,"gradle 558")
m=re.search(r"private fun fatorPoseA2020261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA20 24 entradas")
ok("fatorPoseN2020261228(pose) ?:\n        fatorPoseA2020261228(pose) ?:\n        1f" in KT,"fatorPoseA20 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO20_ALEX\b",KT))==2,"preload triplo20 alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a20_*.png")))==24,"alex 24 a20_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a20_*.png")),"sombra sem duplicar a20_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 110" in wf and "esperado: 10171" in wf and "Alex 996 PNGs" in wf,"workflow 110/10171 alex 996")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==110 and total==10171,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.470.0"' in c3 and "FR_XA13_23 3361" in c3 and "EXTRA_EQ[3056]" in c3 and "extraAlex13=carregarAtlas(extra_alex13_t3x," in c3 and "atlasResidente[5]&&!extraAlex13" in c3 and "frame<3338?extraNuscas12:extraAlex13" in c3 and "quem==5&&extraAlex13" in c3,"3ds 0.470.0 atlas extra_alex13 dono 5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.358.0"' in cr and "#define NPOSE 2742" in cr and "#define TEX_MAX 3161" in cr and cr.count("POSE_XA20_")>=24,"r36s 2.358.0 POSE_XA20")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==121,f"blend Alex {_blend}==121")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==893,f"blend total 11 {_total}==893 (triplo20 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
