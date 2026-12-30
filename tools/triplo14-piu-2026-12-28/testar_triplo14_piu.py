#!/usr/bin/env python3
"""Teste host triplo14 Piu 2026-12-28 (Mobile 0.430.0 local)."""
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
 ok(KT.count(f'QuadroAnim("p14_{p}"')==1,f"p14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("p14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"p14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 234->210")
ok("TRIPLO14_PIU_2026_12_28" in KT and '"0.430.0"' in KT,"versao 0.430.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 493" in g and 'versionName = "0.430.0"' in g,"gradle 493")
m=re.search(r"private fun fatorPoseP1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP14 24 entradas")
ok("fatorPoseA1420261228(pose) ?:\n        fatorPoseP1420261228(pose) ?:\n        1f" in KT,"fatorPoseP14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_PIU\b",KT))==2,"preload triplo14")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p14_*.png")))==24,"piu 24 p14_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p14_*.png")),"sombra sem duplicar p14_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 92" in wf and "esperado: 8611" in wf,"workflow 92/8611")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==92 and total==8611,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.405.0"' in c3 and "FR_XP7_23 1801" in c3 and "EXTRA_EQ[1496]" in c3 and "extraPiu7=carregarAtlas(extra_piu7_t3x" in c3,"3ds 0.405.0 atlas extra_piu7")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.293.0"' in cr and "#define NPOSE 1182" in cr and cr.count("POSE_XP14_")>=24,"r36s 2.293.0 POSE_XP14")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=sum(len(re.findall(r'QuadroAnim\("p_b_',b)) for n,b in _clips if "PIU" in n)
ok(_blend==210,f"blend Piu {_blend}==210")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
