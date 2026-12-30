#!/usr/bin/env python3
"""Teste host triplo24 Mushi 2026-12-29 (Mobile 0.541.0 local)."""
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
 ok(KT.count(f'QuadroAnim("mu24_{p}"')==1,f"mu24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("mu24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"mu24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO24_MUSHI_2026_12_29" in KT and '"0.541.0"' in KT,"versao 0.541.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 604" in g and 'versionName = "0.541.0"' in g,"gradle 604")
m=re.search(r"private fun fatorPoseMu2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseMu24 24 entradas")
ok("fatorPoseP2420261229(pose) ?:\n        fatorPoseMu2420261229(pose) ?:\n        1f" in KT,"fatorPoseMu24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_MUSHI\b",KT))==2,"preload triplo24 mushi")
ok("POSES_PRELOAD_TRIPLO23_MUSHI +\n                        POSES_PRELOAD_TRIPLO24_MUSHI +" in KT,"preload mu24 no ramo mushi")
copia=BASE/"mobile/app/src/main/assets/sprites/mushi/skin1"
ok(len(list(copia.glob("mu24_*.png")))==24,"mushi 24 mu24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("mu24_*.png")),"sombra sem duplicar mu24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11275" in wf and "Mushi 1086 PNGs" in wf,"workflow 122/11275 mushi 1086")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11275,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.516.0"' in c3 and "FR_XMU16_23 4465" in c3 and "EXTRA_EQ[4160]" in c3 and "extraMushi16=carregarAtlas(extra_mushi16_t3x," in c3 and "atlasResidente[4]&&!extraMushi16" in c3 and "frame<4442?extraPiu17:extraMushi16" in c3,"3ds 0.516.0 atlas extra_mushi16 dono 4")
ok("frame<4418?5:frame<4442?3:4" in c3 and "frame<4418?extraAlex17:frame<4442?extraPiu17:extraMushi16" in c3 and "frame<4418?frame-4394:frame<4442?frame-4418:frame-4442" in c3,"cadeias dono/atlas/indice mushi16")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.404.0"' in cr and "#define NPOSE 3846" in cr and "#define TEX_MAX 4361" in cr and cr.count("POSE_XMU24_")>=24,"r36s 2.404.0 POSE_XMU24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("m2_b_')
ok(_blend==0,f"blend Mushi {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==149,f"blend total 11 {_total}==149 (triplo24 Mushi referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
