#!/usr/bin/env python3
"""Teste host triplo25 Alex 2026-12-29 (Mobile 0.550.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a25_{p}"')==1,f"a25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 25->1")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("a_b_"))==24,"24 slots blend substituidos")
ok("TRIPLO25_ALEX_2026_12_29" in KT and '"0.550.0"' in KT,"versao 0.550.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 613" in g and 'versionName = "0.550.0"' in g,"gradle 613")
m=re.search(r"private fun fatorPoseA2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA25 24 entradas")
ok("fatorPoseN2520261229(pose) ?:\n        fatorPoseA2520261229(pose) ?:\n        1f" in KT,"fatorPoseA25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_ALEX\b",KT))==2,"preload triplo25 alex")
ok("POSES_PRELOAD_TRIPLO24_ALEX +\n                        POSES_PRELOAD_TRIPLO25_ALEX +" in KT,"preload a25 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a25_*.png")))==24,"alex 24 a25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a25_*.png")),"sombra sem duplicar a25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 124" in wf and "esperado: 11491" in wf and "Alex 1116 PNGs" in wf,"workflow 124/11491 alex 1116")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==124 and total==11491,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.525.0"' in c3 and "FR_XA18_23 4681" in c3 and "EXTRA_EQ[4376]" in c3 and "extraAlex18=carregarAtlas(extra_alex18_t3x," in c3 and "atlasResidente[5]&&!extraAlex18" in c3 and "frame<4658?extraNuscas17:extraAlex18" in c3,"3ds 0.525.0 atlas extra_alex18 dono 5")
ok("frame<4634?1:frame<4658?2:5" in c3 and "frame<4634?extraBatuta19:frame<4658?extraNuscas17:extraAlex18" in c3 and "frame<4634?frame-4610:frame<4658?frame-4634:frame-4658" in c3,"cadeias dono/atlas/indice alex18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.413.0"' in cr and "#define NPOSE 4062" in cr and "#define TEX_MAX 4601" in cr and cr.count("POSE_XA25_")>=24,"r36s 2.413.0 POSE_XA25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==1,f"blend Alex {_blend}==1")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==70,f"blend total 11 {_total}==70 (triplo25 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
