#!/usr/bin/env python3
"""Teste host triplo21 Alex 2026-12-29 (Mobile 0.506.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a21_{p}"')==1,f"a21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 121->97")
ok("TRIPLO21_ALEX_2026_12_29" in KT and '"0.506.0"' in KT,"versao 0.506.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 569" in g and 'versionName = "0.506.0"' in g,"gradle 569")
m=re.search(r"private fun fatorPoseA2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA21 24 entradas")
ok("fatorPoseN2120261229(pose) ?:\n        fatorPoseA2120261229(pose) ?:\n        1f" in KT,"fatorPoseA21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_ALEX\b",KT))==2,"preload triplo21 alex")
ok("POSES_PRELOAD_TRIPLO20_ALEX +\n                        POSES_PRELOAD_TRIPLO21_ALEX +" in KT,"preload a21 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a21_*.png")))==24,"alex 24 a21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a21_*.png")),"sombra sem duplicar a21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 112" in wf and "esperado: 10435" in wf and "Alex 1020 PNGs" in wf,"workflow 112/10435 alex 1020")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==112 and total==10435,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.481.0"' in c3 and "FR_XA14_23 3625" in c3 and "EXTRA_EQ[3320]" in c3 and "extraAlex14=carregarAtlas(extra_alex14_t3x," in c3 and "atlasResidente[5]&&!extraAlex14" in c3 and "frame<3602?extraNuscas13:extraAlex14" in c3,"3ds 0.481.0 atlas extra_alex14 dono 5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.369.0"' in cr and "#define NPOSE 3006" in cr and "#define TEX_MAX 3449" in cr and cr.count("POSE_XA21_")>=24,"r36s 2.369.0 POSE_XA21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==97,f"blend Alex {_blend}==97")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==677,f"blend total 11 {_total}==677 (triplo21 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
