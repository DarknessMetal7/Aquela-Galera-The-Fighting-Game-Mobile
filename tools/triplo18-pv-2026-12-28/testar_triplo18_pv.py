#!/usr/bin/env python3
"""Teste host triplo18 PV 2026-12-28 (Mobile 0.480.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv18_{p}"')==1,f"pv18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 126->102")
ok("TRIPLO18_PV_2026_12_28" in KT and '"0.480.0"' in KT,"versao 0.480.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 543" in g and 'versionName = "0.480.0"' in g,"gradle 543")
m=re.search(r"private fun fatorPosePv1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv18 24 entradas")
ok("fatorPoseJ1820261228(pose) ?:\n        fatorPosePv1820261228(pose) ?:\n        1f" in KT,"fatorPosePv18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_PV\b",KT))==2,"preload triplo18 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv18_*.png")))==24,"pv 24 pv18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv18_*.png")),"sombra sem duplicar pv18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 106" in wf and "esperado: 9811" in wf and "PV 730 PNGs" in wf,"workflow 106/9811 pv 730")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==106 and total==9811,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.455.0"' in c3 and "FR_XPV10_23 3001" in c3 and "EXTRA_EQ[2696]" in c3 and "extraPv10=carregarAtlas(extra_pv10_t3x," in c3 and "atlasResidente[11]&&!extraPv10" in c3 and "frame<2978?extraJao11:extraPv10" in c3,"3ds 0.455.0 atlas extra_pv10 dono 11 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.343.0"' in cr and "#define NPOSE 2382" in cr and "#define TEX_MAX 2753" in cr and cr.count("POSE_XPV18_")>=24,"r36s 2.343.0 POSE_XPV18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==102,f"blend PV {_blend}==102")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1222,f"blend total 11 {_total}==1222")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
