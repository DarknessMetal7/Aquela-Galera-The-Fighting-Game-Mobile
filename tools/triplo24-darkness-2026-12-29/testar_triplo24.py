#!/usr/bin/env python3
"""Teste host triplo24 Darkness 2026-12-29 (Mobile 0.536.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk24_{p}"')==1,f"dk24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 33->16")
ok("TRIPLO24_DARKNESS_2026_12_29" in KT and '"0.536.0"' in KT,"versao 0.536.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 599" in g and 'versionName = "0.536.0"' in g,"gradle 599")
m=re.search(r"private fun fatorPoseDk2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk24 24 entradas")
ok("fatorPosePv2320261229(pose) ?:\n        fatorPoseDk2420261229(pose) ?:\n        1f" in KT,"fatorPoseDk24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24\b",KT))==2,"preload triplo24 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk24_*.png")))==24,"guigo 24 dk24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk24_*.png")),"sombra sem duplicar dk24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11155" in wf and "Darkness 1114 PNGs" in wf,"workflow 122/11155 guigo 1114")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11155,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.511.0"' in c3 and "FR_XD18_23 4345" in c3 and "EXTRA_EQ[4040]" in c3 and "extraDarkness18=carregarAtlas(extra_darkness18_t3x," in c3 and "atlasResidente[0]&&!extraDarkness18" in c3 and "frame<4322?extraPv15:extraDarkness18" in c3,"3ds 0.511.0 atlas extra_darkness18 dono 0")
ok("frame<4298?7:frame<4322?11:0" in c3 and "frame<4298?extraJao16:frame<4322?extraPv15:extraDarkness18" in c3 and "frame<4298?frame-4274:frame<4322?frame-4298:frame-4322" in c3,"cadeias dono/atlas/indice darkness18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.399.0"' in cr and "#define NPOSE 3726" in cr and "#define TEX_MAX 4217" in cr and cr.count("POSE_XD24_")>=24,"r36s 2.399.0 POSE_XD24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==16,f"blend Darkness {_blend}==16")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==206,f"blend total 11 {_total}==206 (triplo24 Darkness tirou 17)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
