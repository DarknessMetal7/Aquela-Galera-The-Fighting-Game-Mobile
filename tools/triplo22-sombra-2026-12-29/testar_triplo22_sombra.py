#!/usr/bin/env python3
"""Teste host triplo22 Sombra 2026-12-29 (Mobile 0.520.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so22_{p}"')==1,f"so22_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so22_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so22_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO22_SOMBRA_2026_12_29" in KT and '"0.520.0"' in KT,"versao 0.520.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 583" in g and 'versionName = "0.520.0"' in g,"gradle 583")
m=re.search(r"private fun fatorPoseSo2220261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo22 24 entradas")
ok("fatorPoseMu2220261229(pose) ?:\n        fatorPoseSo2220261229(pose) ?:\n        1f" in KT,"fatorPoseSo22 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO22_SOMBRA\b",KT))==2,"preload triplo22 sombra")
ok("POSES_PRELOAD_TRIPLO21_SOMBRA +\n                        POSES_PRELOAD_TRIPLO22_SOMBRA\n" in KT,"preload so22 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so22_*.png")))==24,"sombra 24 so22_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/mushi/skin1").glob("so22_*.png")),"copia sem duplicar so22_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 115" in wf and "esperado: 10771" in wf and "Sombra 1006 PNGs" in wf,"workflow 115/10771 sombra 1006")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==115 and total==10771,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.495.0"' in c3 and "FR_XS16_23 3961" in c3 and "EXTRA_EQ[3656]" in c3 and "extraSombra16=carregarAtlas(extra_sombra16_t3x," in c3 and "atlasResidente[6]&&!extraSombra16" in c3 and "frame<3938?extraMushi14:extraSombra16" in c3 and "quem==4&&extraMushi14" in c3 and "quem==6&&extraSombra16" in c3,"3ds 0.495.0 atlas extra_sombra16 dono 6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.383.0"' in cr and "#define NPOSE 3342" in cr and "#define TEX_MAX 3809" in cr and cr.count("POSE_XSO22_")>=24,"r36s 2.383.0 POSE_XSO22")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==437,f"blend total 11 {_total}==437 (triplo22 Sombra tirou 0, derivados zerados)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
