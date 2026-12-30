#!/usr/bin/env python3
"""Teste host triplo25 Batuta 2026-12-29 (Mobile 0.548.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt25_{p}"')==1,f"bt25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 3->0")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("v_b_"))==3,"3 slots blend substituidos")
ok("TRIPLO25_BATUTA_2026_12_29" in KT and '"0.548.0"' in KT,"versao 0.548.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 611" in g and 'versionName = "0.548.0"' in g,"gradle 611")
m=re.search(r"private fun fatorPoseBt2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt25 24 entradas")
ok("fatorPoseDk2520261229(pose) ?:\n        fatorPoseBt2520261229(pose) ?:\n        1f" in KT,"fatorPoseBt25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_BATUTA\b",KT))==2,"preload triplo25 batuta")
ok("POSES_PRELOAD_TRIPLO24_BATUTA +\n                        POSES_PRELOAD_TRIPLO25_BATUTA +" in KT,"preload bt25 no ramo rodolpho")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt25_*.png")))==24,"rodolpho 24 bt25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt25_*.png")),"sombra sem duplicar bt25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 123" in wf and "esperado: 11443" in wf and "Batuta 1155 PNGs" in wf,"workflow 123/11443 rodolpho 1155")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==123 and total==11443,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.523.0"' in c3 and "FR_XB19_23 4633" in c3 and "EXTRA_EQ[4328]" in c3 and "extraBatuta19=carregarAtlas(extra_batuta19_t3x," in c3 and "atlasResidente[1]&&!extraBatuta19" in c3 and "frame<4610?extraDarkness19:extraBatuta19" in c3,"3ds 0.523.0 atlas extra_batuta19 dono 1")
ok("frame<4586?11:frame<4610?0:1" in c3 and "frame<4586?extraPv16:frame<4610?extraDarkness19:extraBatuta19" in c3 and "frame<4586?frame-4562:frame<4610?frame-4586:frame-4610" in c3,"cadeias dono/atlas/indice batuta19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.411.0"' in cr and "#define NPOSE 4014" in cr and "#define TEX_MAX 4553" in cr and cr.count("POSE_XB25_")>=24,"r36s 2.411.0 POSE_XB25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==0,f"blend Batuta {_blend}==0 zerado")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==118,f"blend total 11 {_total}==118 (triplo25 Batuta tirou 3)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
