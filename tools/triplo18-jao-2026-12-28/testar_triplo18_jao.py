#!/usr/bin/env python3
"""Teste host triplo18 Jao 2026-12-28 (Mobile 0.479.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j18_{p}"')==1,f"j18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 130->106")
ok("TRIPLO18_JAO_2026_12_28" in KT and '"0.479.0"' in KT,"versao 0.479.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 542" in g and 'versionName = "0.479.0"' in g,"gradle 542")
m=re.search(r"private fun fatorPoseJ1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ18 24 entradas")
ok("fatorPoseGl1820261228(pose) ?:\n        fatorPoseJ1820261228(pose) ?:\n        1f" in KT,"fatorPoseJ18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_JAO\b",KT))==2,"preload triplo18 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j18_*.png")))==24,"joao 24 j18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j18_*.png")),"sombra sem duplicar j18_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 106" in wf and "esperado: 9787" in wf and "Jao 730 PNGs" in wf,"workflow 106/9787 jao 730")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==106 and total==9787,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.454.0"' in c3 and "FR_XJ11_23 2977" in c3 and "EXTRA_EQ[2672]" in c3 and "extraJao11=carregarAtlas(extra_jao11_t3x," in c3 and "atlasResidente[7]&&!extraJao11" in c3 and "frame<2954?extraGil10:extraJao11" in c3,"3ds 0.454.0 atlas extra_jao11 dono 7 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.342.0"' in cr and "#define NPOSE 2358" in cr and "#define TEX_MAX 2729" in cr and cr.count("POSE_XJ18_")>=24,"r36s 2.342.0 POSE_XJ18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==106,f"blend Jao {_blend}==106")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1246,f"blend total 11 {_total}==1246")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
