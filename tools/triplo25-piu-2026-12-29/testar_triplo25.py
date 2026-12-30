#!/usr/bin/env python3
"""Teste host triplo25 Piu 2026-12-29 (Mobile 0.551.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p25_{p}"')==1,f"p25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("p_b_"))==0,"0 slots blend (derivados zerados)")
ok("TRIPLO25_PIU_2026_12_29" in KT and '"0.551.0"' in KT,"versao 0.551.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 614" in g and 'versionName = "0.551.0"' in g,"gradle 614")
m=re.search(r"private fun fatorPoseP2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP25 24 entradas")
ok("fatorPoseA2520261229(pose) ?:\n        fatorPoseP2520261229(pose) ?:\n        1f" in KT,"fatorPoseP25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_PIU\b",KT))==2,"preload triplo25 piu")
ok("POSES_PRELOAD_TRIPLO24_PIU +\n                        POSES_PRELOAD_TRIPLO25_PIU +" in KT,"preload p25 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p25_*.png")))==24,"piu 24 p25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p25_*.png")),"sombra sem duplicar p25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 124" in wf and "esperado: 11515" in wf and "Piu 1111 PNGs" in wf,"workflow 124/11515 piu 1111")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==124 and total==11515,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.526.0"' in c3 and "FR_XP18_23 4705" in c3 and "EXTRA_EQ[4400]" in c3 and "extraPiu18=carregarAtlas(extra_piu18_t3x," in c3 and "atlasResidente[3]&&!extraPiu18" in c3 and "frame<4682?extraAlex18:extraPiu18" in c3,"3ds 0.526.0 atlas extra_piu18 dono 3")
ok("frame<4658?2:frame<4682?5:3" in c3 and "frame<4658?extraNuscas17:frame<4682?extraAlex18:extraPiu18" in c3 and "frame<4658?frame-4634:frame<4682?frame-4658:frame-4682" in c3,"cadeias dono/atlas/indice piu18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.414.0"' in cr and "#define NPOSE 4086" in cr and "#define TEX_MAX 4625" in cr and cr.count("POSE_XP25_")>=24,"r36s 2.414.0 POSE_XP25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==0,f"blend Piu {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==70,f"blend total 11 {_total}==70 (triplo25 Piu referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
