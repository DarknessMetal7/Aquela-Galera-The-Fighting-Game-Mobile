#!/usr/bin/env python3
"""Teste host triplo24 Alex 2026-12-29 (Mobile 0.539.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a24_{p}"')==1,f"a24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 49->25")
ok("TRIPLO24_ALEX_2026_12_29" in KT and '"0.539.0"' in KT,"versao 0.539.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 602" in g and 'versionName = "0.539.0"' in g,"gradle 602")
m=re.search(r"private fun fatorPoseA2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA24 24 entradas")
ok("fatorPoseN2420261229(pose) ?:\n        fatorPoseA2420261229(pose) ?:\n        1f" in KT,"fatorPoseA24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_ALEX\b",KT))==2,"preload triplo24 alex")
ok("POSES_PRELOAD_TRIPLO23_ALEX +\n                        POSES_PRELOAD_TRIPLO24_ALEX +" in KT,"preload a24 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a24_*.png")))==24,"alex 24 a24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a24_*.png")),"sombra sem duplicar a24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11227" in wf and "Alex 1092 PNGs" in wf,"workflow 122/11227 alex 1092")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11227,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.514.0"' in c3 and "FR_XA17_23 4417" in c3 and "EXTRA_EQ[4112]" in c3 and "extraAlex17=carregarAtlas(extra_alex17_t3x," in c3 and "atlasResidente[5]&&!extraAlex17" in c3 and "frame<4394?extraNuscas16:extraAlex17" in c3,"3ds 0.514.0 atlas extra_alex17 dono 5")
ok("frame<4370?1:frame<4394?2:5" in c3 and "frame<4370?extraBatuta18:frame<4394?extraNuscas16:extraAlex17" in c3 and "frame<4370?frame-4346:frame<4394?frame-4370:frame-4394" in c3,"cadeias dono/atlas/indice alex17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.402.0"' in cr and "#define NPOSE 3798" in cr and "#define TEX_MAX 4313" in cr and cr.count("POSE_XA24_")>=24,"r36s 2.402.0 POSE_XA24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==25,f"blend Alex {_blend}==25")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==149,f"blend total 11 {_total}==149 (triplo24 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
