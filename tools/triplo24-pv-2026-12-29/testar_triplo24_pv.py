#!/usr/bin/env python3
"""Teste host triplo24 PV 2026-12-29 (Mobile 0.546.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv24_{p}"')==1,f"pv24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 6->5")
ok("TRIPLO24_PV_2026_12_29" in KT and '"0.546.0"' in KT,"versao 0.546.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 609" in g and 'versionName = "0.546.0"' in g,"gradle 609")
m=re.search(r"private fun fatorPosePv2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv24 24 entradas")
ok("fatorPoseJ2420261229(pose) ?:\n        fatorPosePv2420261229(pose) ?:\n        1f" in KT,"fatorPosePv24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_PV\b",KT))==2,"preload triplo24 pv")
ok("POSES_PRELOAD_TRIPLO23_PV +\n                        POSES_PRELOAD_TRIPLO24_PV +\n                        POSES_PRELOAD_TRIPLO23 +\n" in KT,"preload j24 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv24_*.png")))==24,"pv 24 pv24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv24_*.png")),"sombra sem duplicar pv24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11395" in wf and "PV 874 PNGs" in wf,"workflow 122/11395 pv 874")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11395,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.521.0"' in c3 and "FR_XPV16_23 4585" in c3 and "EXTRA_EQ[4280]" in c3 and "extraPv16=carregarAtlas(extra_pv16_t3x," in c3 and "atlasResidente[11]&&!extraPv16" in c3 and "frame<4562?extraJao17:extraPv16" in c3 and "quem==7&&extraJao17" in c3 and "quem==11&&extraPv16" in c3,"3ds 0.521.0 atlas extra_pv16 dono 11")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.409.0"' in cr and "#define NPOSE 3966" in cr and "#define TEX_MAX 4481" in cr and cr.count("POSE_XPV24_")>=24,"r36s 2.409.0 POSE_XPV24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==5,f"blend PV {_blend}==5")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==137,f"blend total 11 {_total}==137")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
