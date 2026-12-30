#!/usr/bin/env python3
"""Teste host triplo22 Piu 2026-12-29 (Mobile 0.518.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p22_{p}"')==1,f"p22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 42->18")
ok("TRIPLO22_PIU_2026_12_29" in KT and '"0.518.0"' in KT,"versao 0.518.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 581" in g and 'versionName = "0.518.0"' in g,"gradle 581")
m=re.search(r"private fun fatorPoseP2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP22 24 entradas")
ok("fatorPoseA2220261229(pose) ?:\n        fatorPoseP2220261229(pose) ?:\n        1f" in KT,"fatorPoseP22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_PIU\b",KT))==2,"preload triplo22 piu")
ok("POSES_PRELOAD_TRIPLO21_PIU +\n                        POSES_PRELOAD_TRIPLO22_PIU +" in KT,"preload p22 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p22_*.png")))==24,"piu 24 p22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p22_*.png")),"sombra sem duplicar p22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 114" in wf and "esperado: 10723" in wf and "Piu 1039 PNGs" in wf,"workflow 114/10723 piu 1039")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==114 and total==10723,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.493.0"' in c3 and "FR_XP15_23 3913" in c3 and "EXTRA_EQ[3608]" in c3 and "extraPiu15=carregarAtlas(extra_piu15_t3x," in c3 and "atlasResidente[3]&&!extraPiu15" in c3 and "frame<3890?extraAlex15:extraPiu15" in c3 and "quem==5&&extraAlex15" in c3 and "quem==3&&extraPiu15" in c3,"3ds 0.493.0 atlas extra_piu15 dono 3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.381.0"' in cr and "#define NPOSE 3294" in cr and "#define TEX_MAX 3761" in cr and cr.count("POSE_XP22_")>=24,"r36s 2.381.0 POSE_XP22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==18,f"blend Piu {_blend}==18")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==437,f"blend total 11 {_total}==437 (triplo22 Piu tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
