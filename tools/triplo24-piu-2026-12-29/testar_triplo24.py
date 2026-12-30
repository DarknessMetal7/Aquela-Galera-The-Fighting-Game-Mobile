#!/usr/bin/env python3
"""Teste host triplo24 Piu 2026-12-29 (Mobile 0.540.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p24_{p}"')==1,f"p24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO24_PIU_2026_12_29" in KT and '"0.540.0"' in KT,"versao 0.540.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 603" in g and 'versionName = "0.540.0"' in g,"gradle 603")
m=re.search(r"private fun fatorPoseP2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP24 24 entradas")
ok("fatorPoseA2420261229(pose) ?:\n        fatorPoseP2420261229(pose) ?:\n        1f" in KT,"fatorPoseP24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_PIU\b",KT))==2,"preload triplo24 piu")
ok("POSES_PRELOAD_TRIPLO23_PIU +\n                        POSES_PRELOAD_TRIPLO24_PIU +" in KT,"preload a24 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p24_*.png")))==24,"piu 24 p24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p24_*.png")),"sombra sem duplicar p24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11251" in wf and "Piu 1087 PNGs" in wf,"workflow 122/11251 piu 1087")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11251,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.515.0"' in c3 and "FR_XP17_23 4441" in c3 and "EXTRA_EQ[4136]" in c3 and "extraPiu17=carregarAtlas(extra_piu17_t3x," in c3 and "atlasResidente[3]&&!extraPiu17" in c3 and "frame<4418?extraAlex17:extraPiu17" in c3,"3ds 0.515.0 atlas extra_piu17 dono 3")
ok("frame<4394?2:frame<4418?5:3" in c3 and "frame<4394?extraNuscas16:frame<4418?extraAlex17:extraPiu17" in c3 and "frame<4394?frame-4370:frame<4418?frame-4394:frame-4418" in c3,"cadeias dono/atlas/indice piu17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.403.0"' in cr and "#define NPOSE 3822" in cr and "#define TEX_MAX 4337" in cr and cr.count("POSE_XP24_")>=24,"r36s 2.403.0 POSE_XP24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("p_b_')
ok(_blend==0,f"blend Piu {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==149,f"blend total 11 {_total}==149 (triplo24 Piu referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
