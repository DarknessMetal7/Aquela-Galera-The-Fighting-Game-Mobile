#!/usr/bin/env python3
"""Teste host triplo22 Darkness 2026-12-29 (Mobile 0.514.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk22_{p}"')==1,f"dk22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 81->57")
ok("TRIPLO22_DARKNESS_2026_12_29" in KT and '"0.514.0"' in KT,"versao 0.514.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 577" in g and 'versionName = "0.514.0"' in g,"gradle 577")
m=re.search(r"private fun fatorPoseDk2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk22 24 entradas")
ok("fatorPosePv2120261229(pose) ?:\n        fatorPoseDk2220261229(pose) ?:\n        1f" in KT,"fatorPoseDk22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22\b",KT))==2,"preload triplo22 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk22_*.png")))==24,"guigo 24 dk22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk22_*.png")),"sombra sem duplicar dk22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 114" in wf and "esperado: 10627" in wf and "Darkness 1066 PNGs" in wf,"workflow 114/10627 guigo 1066")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==114 and total==10627,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.489.0"' in c3 and "FR_XD16_23 3817" in c3 and "EXTRA_EQ[3512]" in c3 and "extraDarkness16=carregarAtlas(extra_darkness16_t3x," in c3 and "atlasResidente[0]&&!extraDarkness16" in c3 and "frame<3794?extraPv13:extraDarkness16" in c3,"3ds 0.489.0 atlas extra_darkness16 dono 0 + cadeia Gil13")
ok("frame<3746?10:frame<3770?7:frame<3794?11:0" in c3 and "frame<3746?extraGil13:frame<3770?extraJao14" in c3 and "frame<3746?frame-3722" in c3,"cadeia Gil13 corrigida")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.377.0"' in cr and "#define NPOSE 3198" in cr and "#define TEX_MAX 3641" in cr and cr.count("POSE_XD22_")>=24,"r36s 2.377.0 POSE_XD22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==57,f"blend Darkness {_blend}==57")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==533,f"blend total 11 {_total}==533 (triplo22 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
