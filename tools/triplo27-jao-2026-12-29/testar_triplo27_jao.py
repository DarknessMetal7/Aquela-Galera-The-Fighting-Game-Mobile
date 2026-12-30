#!/usr/bin/env python3
"""Teste host triplo27 Jao 2026-12-29 (Mobile 0.554.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j27_{p}"')==1,f"j27_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j27_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j27_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 0")
ok("TRIPLO27_JAO_2026_12_29" in KT and '"0.570.0"' in KT,"versao 0.570.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 633" in g and 'versionName = "0.570.0"' in g,"gradle 633")
m=re.search(r"private fun fatorPoseJ2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ27 24 entradas")
ok("fatorPoseGl2720261229(pose) ?:\n        fatorPoseJ2720261229(pose) ?:\n        1f" in KT,"fatorPoseJ27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27_JAO\b",KT))==2,"preload triplo27 joao")
ok("POSES_PRELOAD_TRIPLO25_JAO +\n                        POSES_PRELOAD_TRIPLO27_JAO\n" in KT,"preload j27 no ramo joao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j27_*.png")))==24,"joao 24 j27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j27_*.png")),"sombra sem duplicar j27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 129" in wf and "esperado: 11971" in wf and "Jao 922 PNGs" in wf,"workflow 129/11971 joao 922")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==129 and total==11971,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.545.0"' in c3 and "FR_XJ19_23 5161" in c3 and "EXTRA_EQ[4856]" in c3 and "extraJao19=carregarAtlas(extra_jao19_t3x," in c3 and "atlasResidente[7]&&!extraJao19" in c3 and "frame<5138?extraGil18:extraJao19" in c3,"3ds 0.545.0 atlas extra_jao19 dono 7")
ok("frame<5138?10:7" in c3 and "frame<5138?extraGil18:extraJao19" in c3 and "frame<5138?frame-5114:frame-5138" in c3,"cadeias dono/atlas/indice jao19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.433.0"' in cr and "#define NPOSE 4542" in cr and "#define TEX_MAX 5129" in cr and cr.count("POSE_XJ27_")>=24,"r36s 2.433.0 POSE_XJ27")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==0,f"blend Jao {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
