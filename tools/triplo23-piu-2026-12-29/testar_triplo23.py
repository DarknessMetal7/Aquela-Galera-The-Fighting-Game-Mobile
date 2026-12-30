#!/usr/bin/env python3
"""Teste host triplo23 Piu 2026-12-29 (Mobile 0.529.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p23_{p}"')==1,f"p23_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p23_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p23_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 18->0")
ok("TRIPLO23_PIU_2026_12_29" in KT and '"0.529.0"' in KT,"versao 0.529.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 592" in g and 'versionName = "0.529.0"' in g,"gradle 592")
m=re.search(r"private fun fatorPoseP2320261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP23 24 entradas")
ok("fatorPoseA2320261229(pose) ?:\n        fatorPoseP2320261229(pose) ?:\n        1f" in KT,"fatorPoseP23 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO23_PIU\b",KT))==2,"preload triplo23 piu")
ok("POSES_PRELOAD_TRIPLO22_PIU +\n                        POSES_PRELOAD_TRIPLO23_PIU +" in KT,"preload p23 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p23_*.png")))==24,"piu 24 p23_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p23_*.png")),"sombra sem duplicar p23_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 118" in wf and "esperado: 10987" in wf and "Piu 1063 PNGs" in wf,"workflow 118/10987 piu 1063")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==118 and total==10987,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.504.0"' in c3 and "FR_XP16_23 4177" in c3 and "EXTRA_EQ[3872]" in c3 and "extraPiu16=carregarAtlas(extra_piu16_t3x," in c3 and "atlasResidente[3]&&!extraPiu16" in c3 and "frame<4154?extraAlex16:extraPiu16" in c3 and "quem==3&&extraPiu16" in c3,"3ds 0.504.0 atlas extra_piu16 dono 3")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.392.0"' in cr and "#define NPOSE 3558" in cr and "#define TEX_MAX 4049" in cr and cr.count("POSE_XP23_")>=24,"r36s 2.392.0 POSE_XP23")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==0,f"blend Piu {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==247,f"blend total 11 {_total}==247 (triplo23 Piu tirou 18)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
