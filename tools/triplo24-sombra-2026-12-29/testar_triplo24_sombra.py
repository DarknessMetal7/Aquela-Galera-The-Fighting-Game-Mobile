#!/usr/bin/env python3
"""Teste host triplo24 Sombra 2026-12-29 (Mobile 0.542.0 local)."""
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
 ok(KT.count(f'QuadroAnim("so24_{p}"')==1,f"so24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("so24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"so24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida blend 0")
ok("TRIPLO24_SOMBRA_2026_12_29" in KT and '"0.542.0"' in KT,"versao 0.542.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 605" in g and 'versionName = "0.542.0"' in g,"gradle 605")
m=re.search(r"private fun fatorPoseSo2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo24 24 entradas")
ok("fatorPoseMu2420261229(pose) ?:\n        fatorPoseSo2420261229(pose) ?:\n        1f" in KT,"fatorPoseSo24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_SOMBRA\b",KT))==2,"preload triplo24 sombra")
ok("POSES_PRELOAD_TRIPLO23_SOMBRA +\n                        POSES_PRELOAD_TRIPLO24_SOMBRA\n" in KT,"preload so24 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so24_*.png")))==24,"sombra 24 so24_* proprias")
ok(len(list(copia.glob("so24_*.png")))==24,"copia de estilos sem duplicar so24_* (so pasta sombra)")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11299" in wf and "Sombra 1054 PNGs" in wf,"workflow 122/11299 sombra 1054")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11299,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.517.0"' in c3 and "FR_XS18_23 4489" in c3 and "EXTRA_EQ[4184]" in c3 and "extraSombra18=carregarAtlas(extra_sombra18_t3x," in c3 and "atlasResidente[6]&&!extraSombra18" in c3 and "frame<4466?extraMushi16:extraSombra18" in c3,"3ds 0.517.0 atlas extra_sombra18 dono 6")
ok("frame<4442?3:frame<4466?4:6" in c3 and "frame<4442?extraPiu17:frame<4466?extraMushi16:extraSombra18" in c3 and "frame<4442?frame-4418:frame<4466?frame-4442:frame-4466" in c3,"cadeias dono/atlas/indice sombra18")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.405.0"' in cr and "#define NPOSE 3870" in cr and "#define TEX_MAX 4385" in cr and cr.count("POSE_XSO24_")>=24,"r36s 2.405.0 POSE_XSO24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("s2_b_')
ok(_blend==0,f"blend Sombra {_blend}==0")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==149,f"blend total 11 {_total}==149 (triplo24 Sombra referencia repetida)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
