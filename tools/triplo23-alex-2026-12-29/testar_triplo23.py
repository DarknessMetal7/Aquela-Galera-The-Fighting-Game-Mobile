#!/usr/bin/env python3
"""Teste host triplo23 Alex 2026-12-29 (Mobile 0.528.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a23_{p}"')==1,f"a23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 73->49")
ok("TRIPLO23_ALEX_2026_12_29" in KT and '"0.528.0"' in KT,"versao 0.528.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 591" in g and 'versionName = "0.528.0"' in g,"gradle 591")
m=re.search(r"private fun fatorPoseA2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA23 24 entradas")
ok("fatorPoseN2320261229(pose) ?:\n        fatorPoseA2320261229(pose) ?:\n        1f" in KT,"fatorPoseA23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_ALEX\b",KT))==2,"preload triplo23 alex")
ok("POSES_PRELOAD_TRIPLO22_ALEX +\n                        POSES_PRELOAD_TRIPLO23_ALEX +" in KT,"preload a23 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a23_*.png")))==24,"alex 24 a23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a23_*.png")),"sombra sem duplicar a23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 117" in wf and "esperado: 10963" in wf and "Alex 1068 PNGs" in wf,"workflow 117/10963 alex 1068")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==117 and total==10963,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.503.0"' in c3 and "FR_XA16_23 4153" in c3 and "EXTRA_EQ[3848]" in c3 and "extraAlex16=carregarAtlas(extra_alex16_t3x," in c3 and "atlasResidente[5]&&!extraAlex16" in c3 and "frame<4130?extraNuscas15:extraAlex16" in c3 and "quem==5&&extraAlex16" in c3,"3ds 0.503.0 atlas extra_alex16 dono 5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.391.0"' in cr and "#define NPOSE 3534" in cr and "#define TEX_MAX 4025" in cr and cr.count("POSE_XA23_")>=24,"r36s 2.391.0 POSE_XA23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==49,f"blend Alex {_blend}==49")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==265,f"blend total 11 {_total}==265 (triplo23 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
