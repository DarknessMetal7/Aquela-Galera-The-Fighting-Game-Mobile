#!/usr/bin/env python3
"""Teste host triplo16 Sombra 2026-12-28 (Mobile 0.454.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so16_{p}"')==1,f"so16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 9->0 + repetidas")
ok("TRIPLO15_SOMBRA_2026_12_28" in KT and '"0.454.0"' in KT,"versao 0.454.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 517" in g and 'versionName = "0.454.0"' in g,"gradle 517")
m=re.search(r"private fun fatorPoseSo1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo16 24 entradas")
ok("fatorPoseMu1620261228(pose) ?:\n        fatorPoseSo1620261228(pose) ?:\n        1f" in KT,"fatorPoseSo16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_SOMBRA\b",KT))==2,"preload triplo16 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so16_*.png")))==24,"sombra 24 so16_* proprias")
ok(len(list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("so16_*.png")))==24,"sombra 24 so16_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9187" in wf and "Sombra 862 PNGs" in wf,"workflow 99/9187 sombra 862")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9187,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.429.0"' in c3 and "FR_XS10_23 2377" in c3 and "EXTRA_EQ[2072]" in c3 and "extraSombra10=carregarAtlas(extra_sombra10_t3x," in c3 and "atlasResidente[6]&&!extraSombra10" in c3,"3ds 0.429.0 atlas extra_sombra10 dono 6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.317.0"' in cr and "#define NPOSE 1758" in cr and "#define TEX_MAX 2081" in cr and cr.count("POSE_XSO16_")>=24,"r36s 2.317.0 POSE_XSO16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
