#!/usr/bin/env python3
"""Teste host triplo24 Batuta 2026-12-29 (Mobile 0.537.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt24_{p}"')==1,f"bt24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 12->3")
ok("TRIPLO24_BATUTA_2026_12_29" in KT and '"0.537.0"' in KT,"versao 0.537.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 600" in g and 'versionName = "0.537.0"' in g,"gradle 600")
m=re.search(r"private fun fatorPoseBt2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt24 24 entradas")
ok("fatorPoseDk2420261229(pose) ?:\n        fatorPoseBt2420261229(pose) ?:\n        1f" in KT,"fatorPoseBt24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_BATUTA\b",KT))==2,"preload triplo24 batuta")
ok("POSES_PRELOAD_TRIPLO23_BATUTA +\n                        POSES_PRELOAD_TRIPLO24_BATUTA +" in KT,"preload bt24 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt24_*.png")))==24,"rodolpho 24 bt24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt24_*.png")),"sombra sem duplicar bt24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11179" in wf and "Batuta 1131 PNGs" in wf,"workflow 122/11179 rodolpho 1131")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11179,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.512.0"' in c3 and "FR_XB18_23 4369" in c3 and "EXTRA_EQ[4064]" in c3 and "extraBatuta18=carregarAtlas(extra_batuta18_t3x," in c3 and "atlasResidente[1]&&!extraBatuta18" in c3 and "frame<4346?extraDarkness18:extraBatuta18" in c3,"3ds 0.512.0 atlas extra_batuta18 dono 1")
ok("frame<4322?11:frame<4346?0:1" in c3 and "frame<4322?extraPv15:frame<4346?extraDarkness18:extraBatuta18" in c3 and "frame<4322?frame-4298:frame<4346?frame-4322:frame-4346" in c3,"cadeias dono/atlas/indice batuta18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.400.0"' in cr and "#define NPOSE 3750" in cr and "#define TEX_MAX 4265" in cr and cr.count("POSE_XB24_")>=24,"r36s 2.400.0 POSE_XB24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==3,f"blend Batuta {_blend}==3")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==197,f"blend total 11 {_total}==197 (triplo24 Batuta tirou 9)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
