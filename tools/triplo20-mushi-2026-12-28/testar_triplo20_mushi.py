#!/usr/bin/env python3
"""Teste host triplo20 Mushi 2026-12-28 (Mobile 0.497.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu20_{p}"')==1,f"mu20_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu20_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu20_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO20_MUSHI_2026_12_28" in KT and '"0.497.0"' in KT,"versao 0.497.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 560" in g and 'versionName = "0.497.0"' in g,"gradle 560")
m=re.search(r"private fun fatorPoseMu2020261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu20 24 entradas")
ok("fatorPoseP2020261228(pose) ?:\n        fatorPoseMu2020261228(pose) ?:\n        1f" in KT,"fatorPoseMu20 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO20_MUSHI\b",KT))==2,"preload triplo20 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu20_*.png")))==24,"mushi 24 mu20_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu20_*.png")),"sombra sem duplicar mu20_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 110" in wf and "esperado: 10219" in wf and "Mushi 990 PNGs" in wf,"workflow 110/10219 mushi 990")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==110 and total==10219,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.472.0"' in c3 and "FR_XMU12_23 3409" in c3 and "EXTRA_EQ[3104]" in c3 and "extraMushi12=carregarAtlas(extra_mushi12_t3x," in c3 and "atlasResidente[4]&&!extraMushi12" in c3 and "frame<3386?extraPiu13:extraMushi12" in c3,"3ds 0.472.0 atlas extra_mushi12 dono 4")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.360.0"' in cr and "#define NPOSE 2790" in cr and "#define TEX_MAX 3209" in cr and cr.count("POSE_XMU20_")>=24,"r36s 2.360.0 POSE_XMU20")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==0,f"blend Mushi {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==869,f"blend total 11 {_total}==869 (triplo20 Mushi tirou 0, derivados zerados)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
