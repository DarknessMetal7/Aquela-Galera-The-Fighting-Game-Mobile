#!/usr/bin/env python3
"""Teste host triplo26 Alex 2026-12-29 (Mobile 0.559.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a26_{p}"')==1,f"a26_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a26_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a26_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 1->0")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("a_b_"))==1,"1 slot blend substituido + 23 referencia repetida")
ok("TRIPLO26_ALEX_2026_12_29" in KT and '"0.559.0"' in KT,"versao 0.559.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 622" in g and 'versionName = "0.559.0"' in g,"gradle 622")
m=re.search(r"private fun fatorPoseA2620261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA26 24 entradas")
ok("fatorPoseN2620261229(pose) ?:\n        fatorPoseA2620261229(pose) ?:\n        1f" in KT,"fatorPoseA26 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO26_NUSCAS\b",KT))==2,"preload triplo26 alex")
ok("POSES_PRELOAD_TRIPLO25_ALEX +\n                        POSES_PRELOAD_TRIPLO26_ALEX +" in KT,"preload a26 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a26_*.png")))==24,"alex 24 a26_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a26_*.png")),"sombra sem duplicar a26_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11707" in wf and "Alex 1140 PNGs" in wf,"workflow 126/11707 alex 1140")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11707,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.534.0"' in c3 and "FR_XA19_23 4897" in c3 and "EXTRA_EQ[4592]" in c3 and "extraAlex19=carregarAtlas(extra_alex19_t3x," in c3 and "atlasResidente[5]&&!extraAlex19" in c3 and "frame<4874?extraNuscas18:extraAlex19" in c3,"3ds 0.534.0 atlas extra_alex19 dono 5")
ok("frame<4874?2:5;" in c3 and "frame<4874?extraNuscas18:extraAlex19;" in c3 and "frame<4874?frame-4850:frame-4874;" in c3,"cadeias dono/atlas/indice alex19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.422.0"' in cr and "#define NPOSE 4278" in cr and "#define TEX_MAX 4841" in cr and cr.count("POSE_XA26_")>=24,"r36s 2.422.0 POSE_XA26")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==0,f"blend Alex {_blend}==0 derivados zerados")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==4,f"blend total 11 {_total}==4 (triplo26 Alex tirou 1; resta Rafael 4)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
