#!/usr/bin/env python3
"""Teste host triplo23 Jao 2026-12-29 (Mobile 0.534.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j23_{p}"')==1,f"j23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 21->13")
ok("TRIPLO23_JAO_2026_12_29" in KT and '"0.534.0"' in KT,"versao 0.534.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 597" in g and 'versionName = "0.534.0"' in g,"gradle 597")
m=re.search(r"private fun fatorPoseJ2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ23 24 entradas")
ok("fatorPoseGl2320261229(pose) ?:\n        fatorPoseJ2320261229(pose) ?:\n        1f" in KT,"fatorPoseJ23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_JAO\b",KT))==2,"preload triplo23 jao")
ok("POSES_PRELOAD_TRIPLO22_JAO +\n                        POSES_PRELOAD_TRIPLO23_JAO\n" in KT,"preload j23 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j23_*.png")))==24,"jao 24 j23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j23_*.png")),"sombra sem duplicar j23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 121" in wf and "esperado: 11107" in wf and "Jao 850 PNGs" in wf,"workflow 121/11107 jao 850")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==121 and total==11107,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.509.0"' in c3 and "FR_XJ16_23 4297" in c3 and "EXTRA_EQ[3992]" in c3 and "extraJao16=carregarAtlas(extra_jao16_t3x," in c3 and "atlasResidente[7]&&!extraJao16" in c3 and "frame<4274?extraGil15:extraJao16" in c3 and "quem==10&&extraGil15" in c3 and "quem==7&&extraJao16" in c3,"3ds 0.509.0 atlas extra_jao16 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.397.0"' in cr and "#define NPOSE 3678" in cr and "#define TEX_MAX 4169" in cr and cr.count("POSE_XJ23_")>=24,"r36s 2.397.0 POSE_XJ23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==13,f"blend Jao {_blend}==13")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==223,f"blend total 11 {_total}==223")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
