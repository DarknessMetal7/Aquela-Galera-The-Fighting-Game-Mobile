#!/usr/bin/env python3
"""Teste host triplo22 Jao 2026-12-29 (Mobile 0.523.0 local)."""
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
 ok(KT.count(f'QuadroAnim("j22_{p}"')==1,f"j22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("j22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"j22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 34->21")
ok("TRIPLO22_JAO_2026_12_29" in KT and '"0.523.0"' in KT,"versao 0.523.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 586" in g and 'versionName = "0.523.0"' in g,"gradle 586")
m=re.search(r"private fun fatorPoseJ2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ22 24 entradas")
ok("fatorPoseGl2220261229(pose) ?:\n        fatorPoseJ2220261229(pose) ?:\n        1f" in KT,"fatorPoseJ22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_JAO\b",KT))==2,"preload triplo22 jao")
ok("POSES_PRELOAD_TRIPLO21_JAO +\n                        POSES_PRELOAD_TRIPLO22_JAO\n" in KT,"preload j22 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j22_*.png")))==24,"joao 24 j22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j22_*.png")),"sombra sem duplicar j22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 116" in wf and "esperado: 10843" in wf and "Jao 826 PNGs" in wf,"workflow 116/10843 jao 826")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==116 and total==10843,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.498.0"' in c3 and "FR_XJ15_23 4033" in c3 and "EXTRA_EQ[3728]" in c3 and "extraJao15=carregarAtlas(extra_jao15_t3x," in c3 and "atlasResidente[7]&&!extraJao15" in c3 and "frame<4010?extraGil14:extraJao15" in c3 and "quem==10&&extraGil14" in c3 and "quem==7&&extraJao15" in c3,"3ds 0.498.0 atlas extra_jao15 dono 7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.386.0"' in cr and "#define NPOSE 3414" in cr and "#define TEX_MAX 3881" in cr and cr.count("POSE_XJ22_")>=24,"r36s 2.386.0 POSE_XJ22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("j2_b_')
ok(_blend==21,f"blend Jao {_blend}==21")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==385,f"blend total 11 {_total}==385")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
