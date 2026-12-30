#!/usr/bin/env python3
"""Teste host triplo21 Piu 2026-12-29 (Mobile 0.507.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p21_{p}"')==1,f"p21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 66->42")
ok("TRIPLO21_PIU_2026_12_29" in KT and '"0.507.0"' in KT,"versao 0.507.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 570" in g and 'versionName = "0.507.0"' in g,"gradle 570")
m=re.search(r"private fun fatorPoseP2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP21 24 entradas")
ok("fatorPoseA2120261229(pose) ?:\n        fatorPoseP2120261229(pose) ?:\n        1f" in KT,"fatorPoseP21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_PIU\b",KT))==2,"preload triplo21 piu")
ok("POSES_PRELOAD_TRIPLO20_PIU +\n                        POSES_PRELOAD_TRIPLO21_PIU +" in KT,"preload a21 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p21_*.png")))==24,"piu 24 p21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p21_*.png")),"sombra sem duplicar p21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 112" in wf and "esperado: 10459" in wf and "Piu 1015 PNGs" in wf,"workflow 112/10459 piu 1015")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==112 and total==10459,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.482.0"' in c3 and "FR_XP14_23 3649" in c3 and "EXTRA_EQ[3344]" in c3 and "extraPiu14=carregarAtlas(extra_piu14_t3x," in c3 and "atlasResidente[3]&&!extraPiu14" in c3 and "frame<3626?extraAlex14:extraPiu14" in c3,"3ds 0.482.0 atlas extra_piu14 dono 3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.370.0"' in cr and "#define NPOSE 3030" in cr and "#define TEX_MAX 3473" in cr and cr.count("POSE_XP21_")>=24,"r36s 2.370.0 POSE_XP21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==42,f"blend Piu {_blend}==42")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==653,f"blend total 11 {_total}==653 (triplo21 Piu tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
