#!/usr/bin/env python3
"""Teste host triplo21 Darkness 2026-12-29 (Mobile 0.503.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk21_{p}"')==1,f"dk21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 105->81")
ok("TRIPLO21_DARKNESS_2026_12_29" in KT and '"0.503.0"' in KT,"versao 0.503.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 566" in g and 'versionName = "0.503.0"' in g,"gradle 566")
m=re.search(r"private fun fatorPoseDk2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk21 24 entradas")
ok("fatorPosePv2020261228(pose) ?:\n        fatorPoseDk2120261229(pose) ?:\n        1f" in KT,"fatorPoseDk21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21\b",KT))==2,"preload triplo21 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk21_*.png")))==24,"guigo 24 dk21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk21_*.png")),"sombra sem duplicar dk21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 111" in wf and "esperado: 10363" in wf and "Darkness 1042 PNGs" in wf,"workflow 111/10363 guigo 1042")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==111 and total==10363,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.478.0"' in c3 and "FR_XD15_23 3553" in c3 and "EXTRA_EQ[3248]" in c3 and "extraDarkness15=carregarAtlas(extra_darkness15_t3x," in c3 and "atlasResidente[0]&&!extraDarkness15" in c3 and "frame<3530?extraPv12:extraDarkness15" in c3,"3ds 0.478.0 atlas extra_darkness15 dono 0")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.366.0"' in cr and "#define NPOSE 2934" in cr and "#define TEX_MAX 3353" in cr and cr.count("POSE_XD21_")>=24,"r36s 2.366.0 POSE_XD21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==81,f"blend Darkness {_blend}==81")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==749,f"blend total 11 {_total}==749 (triplo21 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
