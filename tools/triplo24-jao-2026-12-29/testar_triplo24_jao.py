#!/usr/bin/env python3
"""Teste host triplo24 Jao 2026-12-29 (Mobile 0.545.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j24_{p}"')==1,f"j24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 13->11")
ok("TRIPLO24_JAO_2026_12_29" in KT and '"0.545.0"' in KT,"versao 0.545.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 608" in g and 'versionName = "0.545.0"' in g,"gradle 608")
m=re.search(r"private fun fatorPoseJ2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ24 24 entradas")
ok("fatorPoseGl2420261229(pose) ?:\n        fatorPoseJ2420261229(pose) ?:\n        1f" in KT,"fatorPoseJ24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_JAO\b",KT))==2,"preload triplo24 jao")
ok("POSES_PRELOAD_TRIPLO23_JAO +\n                        POSES_PRELOAD_TRIPLO24_JAO\n" in KT,"preload j24 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j24_*.png")))==24,"jao 24 j24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j24_*.png")),"sombra sem duplicar j24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11371" in wf and "Jao 874 PNGs" in wf,"workflow 122/11371 jao 874")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11371,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.520.0"' in c3 and "FR_XJ17_23 4561" in c3 and "EXTRA_EQ[4256]" in c3 and "extraJao17=carregarAtlas(extra_jao17_t3x," in c3 and "atlasResidente[7]&&!extraJao17" in c3 and "frame<4538?extraGil16:extraJao17" in c3 and "quem==10&&extraGil16" in c3 and "quem==7&&extraJao17" in c3,"3ds 0.520.0 atlas extra_jao17 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.408.0"' in cr and "#define NPOSE 3942" in cr and "#define TEX_MAX 4457" in cr and cr.count("POSE_XJ24_")>=24,"r36s 2.408.0 POSE_XJ24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==11,f"blend Jao {_blend}==11")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==138,f"blend total 11 {_total}==138")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
