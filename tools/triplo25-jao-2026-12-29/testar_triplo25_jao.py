#!/usr/bin/env python3
"""Teste host triplo25 Jao 2026-12-29 (Mobile 0.556.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j25_{p}"')==1,f"j25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 11->0")
ok("TRIPLO25_JAO_2026_12_29" in KT and '"0.556.0"' in KT,"versao 0.556.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 619" in g and 'versionName = "0.556.0"' in g,"gradle 619")
m=re.search(r"private fun fatorPoseJ2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ25 24 entradas")
ok("fatorPoseGl2520261229(pose) ?:\n        fatorPoseJ2520261229(pose) ?:\n        1f" in KT,"fatorPoseJ25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_JAO\b",KT))==2,"preload triplo25 jao")
ok("POSES_PRELOAD_TRIPLO24_JAO +\n                        POSES_PRELOAD_TRIPLO25_JAO\n" in KT,"preload j25 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j25_*.png")))==24,"jao 24 j25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j25_*.png")),"sombra sem duplicar j25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 125" in wf and "esperado: 11635" in wf and "Jao 898 PNGs" in wf,"workflow 125/11635 jao 898")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==125 and total==11635,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.531.0"' in c3 and "FR_XJ18_23 4825" in c3 and "EXTRA_EQ[4520]" in c3 and "extraJao18=carregarAtlas(extra_jao18_t3x," in c3 and "atlasResidente[7]&&!extraJao18" in c3 and "frame<4802?extraGil17:extraJao18" in c3 and "quem==10&&extraGil17" in c3 and "quem==7&&extraJao18" in c3,"3ds 0.531.0 atlas extra_jao18 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.419.0"' in cr and "#define NPOSE 4206" in cr and "#define TEX_MAX 4745" in cr and cr.count("POSE_XJ25_")>=24,"r36s 2.419.0 POSE_XJ25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("g2_b_')
ok(_blend==0,f"blend Jao {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==19,f"blend total 11 {_total}==19")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
