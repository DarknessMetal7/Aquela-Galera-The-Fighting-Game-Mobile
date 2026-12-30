#!/usr/bin/env python3
"""Teste host triplo21 Jao 2026-12-29 (Mobile 0.512.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j21_{p}"')==1,f"j21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 58->34")
ok("TRIPLO21_JAO_2026_12_29" in KT and '"0.512.0"' in KT,"versao 0.512.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 575" in g and 'versionName = "0.512.0"' in g,"gradle 575")
m=re.search(r"private fun fatorPoseJ2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ21 24 entradas")
ok("fatorPoseGl2120261229(pose) ?:\n        fatorPoseJ2120261229(pose) ?:\n        1f" in KT,"fatorPoseJ21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_JAO\b",KT))==2,"preload triplo21 jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j21_*.png")))==24,"joao 24 j21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j21_*.png")),"sombra sem duplicar j21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 112" in wf and "esperado: 10579" in wf and "Jao 802 PNGs" in wf,"workflow 112/10579 jao 802")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==112 and total==10579,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.487.0"' in c3 and "FR_XJ14_23 3769" in c3 and "EXTRA_EQ[3464]" in c3 and "extraJao14=carregarAtlas(extra_jao14_t3x," in c3 and "atlasResidente[7]&&!extraJao14" in c3 and "frame<3746?extraGil13:extraJao14" in c3,"3ds 0.487.0 atlas extra_jao14 dono 7 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.375.0"' in cr and "#define NPOSE 3150" in cr and "#define TEX_MAX 3593" in cr and cr.count("POSE_XJ21_")>=24,"r36s 2.375.0 POSE_XJ21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==34,f"blend Jao {_blend}==34")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==581,f"blend total 11 {_total}==581")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
