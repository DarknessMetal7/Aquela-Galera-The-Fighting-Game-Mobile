#!/usr/bin/env python3
"""Teste host triplo18 Sombra 2026-12-28 (Mobile 0.476.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so18_{p}"')==1,f"so18_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so18_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so18_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 0 zerado")
ok("TRIPLO18_SOMBRA_2026_12_28" in KT and '"0.476.0"' in KT,"versao 0.476.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 539" in g and 'versionName = "0.476.0"' in g,"gradle 539")
m=re.search(r"private fun fatorPoseSo1820261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo18 24 entradas")
ok("fatorPoseMu1820261228(pose) ?:\n        fatorPoseSo1820261228(pose) ?:\n        1f" in KT,"fatorPoseSo18 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO18_SOMBRA\b",KT))==2,"preload triplo18 sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so18_*.png")))==24,"sombra 24 so18_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/mushi/skin1").glob("so18_*.png")),"copia sem duplicar so18_* no mushi")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 103" in wf and "esperado: 9715" in wf and "Sombra 910 PNGs" in wf,"workflow 103/9715 sombra 910")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==103 and total==9715,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.451.0"' in c3 and "FR_XS12_23 2905" in c3 and "EXTRA_EQ[2600]" in c3 and "extraSombra12=carregarAtlas(extra_sombra12_t3x," in c3 and "atlasResidente[6]&&!extraSombra12" in c3 and "frame<2882?extraMushi10:extraSombra12" in c3,"3ds 0.451.0 atlas extra_sombra12 dono 6 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.339.0"' in cr and "#define NPOSE 2286" in cr and "#define TEX_MAX 2657" in cr and cr.count("POSE_XSO18_")>=24,"r36s 2.339.0 POSE_XSO18")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1318,f"blend total 11 {_total}==1318 (Sombra ja zerado)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
