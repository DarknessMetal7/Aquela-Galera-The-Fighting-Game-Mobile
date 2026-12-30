#!/usr/bin/env python3
"""Teste host triplo22 PV 2026-12-29 (Mobile 0.524.0 local)."""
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
 ok(KT.count(f'QuadroAnim("pv22_{p}"')==1,f"pv22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 30->6")
ok("TRIPLO22_JAO_2026_12_29" in KT and '"0.524.0"' in KT,"versao 0.524.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 587" in g and 'versionName = "0.524.0"' in g,"gradle 587")
m=re.search(r"private fun fatorPosePv2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv22 24 entradas")
ok("fatorPoseJ2220261229(pose) ?:\n        fatorPosePv2220261229(pose) ?:\n        1f" in KT,"fatorPosePv22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_PV\b",KT))==2,"preload triplo22 pv")
ok("POSES_PRELOAD_TRIPLO21_PV +\n                        POSES_PRELOAD_TRIPLO22_PV\n" in KT,"preload pv22 no ramo pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv22_*.png")))==24,"pv 24 pv22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv22_*.png")),"sombra sem duplicar pv22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 116" in wf and "esperado: 10867" in wf and "PV 826 PNGs" in wf,"workflow 116/10867 pv 826")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==116 and total==10867,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.499.0"' in c3 and "FR_XPV14_23 4057" in c3 and "EXTRA_EQ[3752]" in c3 and "extraPv14=carregarAtlas(extra_pv14_t3x," in c3 and "atlasResidente[11]&&!extraPv14" in c3 and "frame<4034?extraJao15:extraPv14" in c3 and "quem==7&&extraJao15" in c3 and "quem==11&&extraPv14" in c3,"3ds 0.499.0 atlas extra_pv14 dono 11")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.387.0"' in cr and "#define NPOSE 3438" in cr and "#define TEX_MAX 3905" in cr and cr.count("POSE_XPV22_")>=24,"r36s 2.387.0 POSE_XPV22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==6,f"blend PV {_blend}==6")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==361,f"blend total 11 {_total}==361")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
