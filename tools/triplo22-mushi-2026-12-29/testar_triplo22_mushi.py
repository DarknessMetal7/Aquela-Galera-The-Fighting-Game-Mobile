#!/usr/bin/env python3
"""Teste host triplo22 Mushi 2026-12-29 (Mobile 0.519.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu22_{p}"')==1,f"mu22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO22_MUSHI_2026_12_29" in KT and '"0.519.0"' in KT,"versao 0.519.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 582" in g and 'versionName = "0.519.0"' in g,"gradle 582")
m=re.search(r"private fun fatorPoseMu2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu22 24 entradas")
ok("fatorPoseP2220261229(pose) ?:\n        fatorPoseMu2220261229(pose) ?:\n        1f" in KT,"fatorPoseMu22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_MUSHI\b",KT))==2,"preload triplo22 mushi")
ok("POSES_PRELOAD_TRIPLO21_MUSHI +\n                        POSES_PRELOAD_TRIPLO22_MUSHI +" in KT,"preload mu22 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu22_*.png")))==24,"mushi 24 mu22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu22_*.png")),"sombra sem duplicar mu22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 115" in wf and "esperado: 10747" in wf and "Mushi 1038 PNGs" in wf,"workflow 115/10747 mushi 1038")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==115 and total==10747,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.494.0"' in c3 and "FR_XMU14_23 3937" in c3 and "EXTRA_EQ[3632]" in c3 and "extraMushi14=carregarAtlas(extra_mushi14_t3x," in c3 and "atlasResidente[4]&&!extraMushi14" in c3 and "frame<3914?extraPiu15:extraMushi14" in c3 and "quem==3&&extraPiu15" in c3 and "quem==4&&extraMushi14" in c3,"3ds 0.494.0 atlas extra_mushi14 dono 4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.382.0"' in cr and "#define NPOSE 3318" in cr and "#define TEX_MAX 3785" in cr and cr.count("POSE_XMU22_")>=24,"r36s 2.382.0 POSE_XMU22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==0,f"blend Mushi {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==437,f"blend total 11 {_total}==437 (triplo22 Mushi tirou 0, derivados zerados)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
