#!/usr/bin/env python3
"""Teste host triplo22 Alex 2026-12-29 (Mobile 0.517.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a22_{p}"')==1,f"a22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 97->73")
ok("TRIPLO22_ALEX_2026_12_29" in KT and '"0.517.0"' in KT,"versao 0.517.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 580" in g and 'versionName = "0.517.0"' in g,"gradle 580")
m=re.search(r"private fun fatorPoseA2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA22 24 entradas")
ok("fatorPoseN2220261229(pose) ?:\n        fatorPoseA2220261229(pose) ?:\n        1f" in KT,"fatorPoseA22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_ALEX\b",KT))==2,"preload triplo22 alex")
ok("POSES_PRELOAD_TRIPLO21_ALEX +\n                        POSES_PRELOAD_TRIPLO22_ALEX +" in KT,"preload a22 no ramo alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a22_*.png")))==24,"alex 24 a22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a22_*.png")),"sombra sem duplicar a22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 114" in wf and "esperado: 10699" in wf and "Alex 1044 PNGs" in wf,"workflow 114/10699 alex 1044")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==114 and total==10699,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.492.0"' in c3 and "FR_XA15_23 3889" in c3 and "EXTRA_EQ[3584]" in c3 and "extraAlex15=carregarAtlas(extra_alex15_t3x," in c3 and "atlasResidente[5]&&!extraAlex15" in c3 and "frame<3866?extraNuscas14:extraAlex15" in c3 and "quem==2&&extraNuscas14" in c3 and "quem==5&&extraAlex15" in c3,"3ds 0.492.0 atlas extra_alex15 dono 5")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.380.0"' in cr and "#define NPOSE 3270" in cr and "#define TEX_MAX 3737" in cr and cr.count("POSE_XA22_")>=24,"r36s 2.380.0 POSE_XA22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==73,f"blend Alex {_blend}==73")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==461,f"blend total 11 {_total}==461 (triplo22 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
