#!/usr/bin/env python3
"""Teste host triplo25 Mushi 2026-12-29 (Mobile 0.552.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu25_{p}"')==1,f"mu25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO25_MUSHI_2026_12_29" in KT and '"0.552.0"' in KT,"versao 0.552.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 615" in g and 'versionName = "0.552.0"' in g,"gradle 615")
m=re.search(r"private fun fatorPoseMu2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu25 24 entradas")
ok("fatorPoseP2520261229(pose) ?:\n        fatorPoseMu2520261229(pose) ?:\n        1f" in KT,"fatorPoseMu25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_MUSHI\b",KT))==2,"preload triplo25 mushi")
ok("POSES_PRELOAD_TRIPLO24_MUSHI +\n                        POSES_PRELOAD_TRIPLO25_MUSHI +" in KT,"preload mu25 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu25_*.png")))==24,"mushi 24 mu25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu25_*.png")),"sombra sem duplicar mu25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 124" in wf and "esperado: 11539" in wf and "Mushi 1110 PNGs" in wf,"workflow 124/11539 mushi 1110")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==124 and total==11539,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.527.0"' in c3 and "FR_XMU17_23 4729" in c3 and "EXTRA_EQ[4424]" in c3 and "extraMushi17=carregarAtlas(extra_mushi17_t3x," in c3 and "atlasResidente[4]&&!extraMushi17" in c3 and "frame<4706?extraPiu18:extraMushi17" in c3,"3ds 0.527.0 atlas extra_mushi17 dono 4")
ok("frame<4682?5:frame<4706?3:4" in c3 and "frame<4682?extraAlex18:frame<4706?extraPiu18:extraMushi17" in c3 and "frame<4682?frame-4658:frame<4706?frame-4682:frame-4706" in c3,"cadeias dono/atlas/indice mushi17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.415.0"' in cr and "#define NPOSE 4110" in cr and "#define TEX_MAX 4649" in cr and cr.count("POSE_XMU25_")>=24,"r36s 2.415.0 POSE_XMU25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==0,f"blend Mushi {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==70,f"blend total 11 {_total}==70 (triplo25 Mushi referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
