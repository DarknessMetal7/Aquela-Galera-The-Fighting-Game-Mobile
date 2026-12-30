#!/usr/bin/env python3
"""Teste host triplo25 Sombra 2026-12-29 (Mobile 0.553.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so25_{p}"')==1,f"so25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO25_SOMBRA_2026_12_29" in KT and '"0.553.0"' in KT,"versao 0.553.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 616" in g and 'versionName = "0.553.0"' in g,"gradle 616")
m=re.search(r"private fun fatorPoseSo2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo25 24 entradas")
ok("fatorPoseMu2520261229(pose) ?:\n        fatorPoseSo2520261229(pose) ?:\n        1f" in KT,"fatorPoseSo25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_SOMBRA\b",KT))==2,"preload triplo25 sombra")
ok("POSES_PRELOAD_TRIPLO24_SOMBRA +\n                        POSES_PRELOAD_TRIPLO25_SOMBRA\n" in KT,"preload so25 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so25_*.png")))==24,"sombra 24 so25_* proprias")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 125" in wf and "esperado: 11563" in wf and "Sombra 1078 PNGs" in wf,"workflow 125/11563 sombra 1078")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==125 and total==11563,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.528.0"' in c3 and "FR_XS19_23 4753" in c3 and "EXTRA_EQ[4448]" in c3 and "extraSombra19=carregarAtlas(extra_sombra19_t3x," in c3 and "atlasResidente[6]&&!extraSombra19" in c3 and "frame<4730?extraMushi17:extraSombra19" in c3,"3ds 0.528.0 atlas extra_sombra19 dono 6")
ok("frame<4706?3:frame<4730?4:6" in c3 and "frame<4706?extraPiu18:frame<4730?extraMushi17:extraSombra19" in c3 and "frame<4706?frame-4682:frame<4730?frame-4706:frame-4730" in c3,"cadeias dono/atlas/indice sombra19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.416.0"' in cr and "#define NPOSE 4134" in cr and "#define TEX_MAX 4673" in cr and cr.count("POSE_XSO25_")>=24,"r36s 2.416.0 POSE_XSO25")
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==70,f"blend total 11 {_total}==70 (triplo25 Sombra referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
