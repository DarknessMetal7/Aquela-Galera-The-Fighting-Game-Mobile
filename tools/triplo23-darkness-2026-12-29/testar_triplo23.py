#!/usr/bin/env python3
"""Teste host triplo23 Darkness 2026-12-29 (Mobile 0.525.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk23_{p}"')==1,f"dk23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 57->33")
ok("TRIPLO23_DARKNESS_2026_12_29" in KT and '"0.525.0"' in KT,"versao 0.525.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 588" in g and 'versionName = "0.525.0"' in g,"gradle 588")
m=re.search(r"private fun fatorPoseDk2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk23 24 entradas")
ok("fatorPosePv2220261229(pose) ?:\n        fatorPoseDk2320261229(pose) ?:\n        1f" in KT,"fatorPoseDk23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23\b",KT))==2,"preload triplo23 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk23_*.png")))==24,"guigo 24 dk23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk23_*.png")),"sombra sem duplicar dk23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 116" in wf and "esperado: 10891" in wf and "Darkness 1090 PNGs" in wf,"workflow 116/10891 guigo 1090")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==116 and total==10891,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.500.0"' in c3 and "FR_XD17_23 4081" in c3 and "EXTRA_EQ[3776]" in c3 and "extraDarkness17=carregarAtlas(extra_darkness17_t3x," in c3 and "atlasResidente[0]&&!extraDarkness17" in c3 and "frame<4058?extraPv14:extraDarkness17" in c3,"3ds 0.500.0 atlas extra_darkness17 dono 0")
ok("frame<4034?7:frame<4058?11:0" in c3 and "frame<4034?extraJao15:frame<4058?extraPv14:extraDarkness17" in c3 and "frame<4034?frame-4010:frame<4058?frame-4034:frame-4058" in c3,"cadeias dono/atlas/indice darkness17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.388.0"' in cr and "#define NPOSE 3462" in cr and "#define TEX_MAX 3929" in cr and cr.count("POSE_XD23_")>=24,"r36s 2.388.0 POSE_XD23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==33,f"blend Darkness {_blend}==33")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==337,f"blend total 11 {_total}==337 (triplo23 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
