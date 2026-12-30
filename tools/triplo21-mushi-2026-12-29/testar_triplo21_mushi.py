#!/usr/bin/env python3
"""Teste host triplo21 Mushi 2026-12-29 (Mobile 0.508.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu21_{p}"')==1,f"mu21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO21_MUSHI_2026_12_29" in KT and '"0.508.0"' in KT,"versao 0.508.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 571" in g and 'versionName = "0.508.0"' in g,"gradle 571")
m=re.search(r"private fun fatorPoseMu2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu21 24 entradas")
ok("fatorPoseP2120261229(pose) ?:\n        fatorPoseMu2120261229(pose) ?:\n        1f" in KT,"fatorPoseMu21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_MUSHI\b",KT))==2,"preload triplo21 mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu21_*.png")))==24,"mushi 24 mu21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu21_*.png")),"sombra sem duplicar mu21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 112" in wf and "esperado: 10483" in wf and "Mushi 1014 PNGs" in wf,"workflow 112/10483 mushi 1014")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==112 and total==10483,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.483.0"' in c3 and "FR_XMU13_23 3673" in c3 and "EXTRA_EQ[3368]" in c3 and "extraMushi13=carregarAtlas(extra_mushi13_t3x," in c3 and "atlasResidente[4]&&!extraMushi13" in c3 and "frame<3650?extraPiu14:extraMushi13" in c3 and "atlasResidente[5]&&!extraAlex14" in c3,"3ds 0.483.0 atlas extra_mushi13 dono 4 + residente Alex corrigido")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.371.0"' in cr and "#define NPOSE 3054" in cr and "#define TEX_MAX 3497" in cr and cr.count("POSE_XMU21_")>=24,"r36s 2.371.0 POSE_XMU21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==0,f"blend Mushi {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==653,f"blend total 11 {_total}==653 (triplo21 Mushi tirou 0, derivados zerados)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
