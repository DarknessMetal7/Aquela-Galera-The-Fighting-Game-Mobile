#!/usr/bin/env python3
"""Teste host triplo21 Batuta 2026-12-29 (Mobile 0.504.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt21_{p}"')==1,f"bt21_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt21_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt21_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 84->60")
ok("TRIPLO21_BATUTA_2026_12_29" in KT and '"0.504.0"' in KT,"versao 0.504.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 567" in g and 'versionName = "0.504.0"' in g,"gradle 567")
m=re.search(r"private fun fatorPoseBt2120261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt21 24 entradas")
ok("fatorPoseDk2120261229(pose) ?:\n        fatorPoseBt2120261229(pose) ?:\n        1f" in KT,"fatorPoseBt21 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO21_BATUTA\b",KT))==2,"preload triplo21 batuta")
ok("POSES_PRELOAD_TRIPLO19_BATUTA +\n                        POSES_PRELOAD_TRIPLO20_BATUTA +\n                        POSES_PRELOAD_TRIPLO21_BATUTA +" in KT,"preload bt20/bt21 no ramo rodolpho (defeito irmao corrigido)")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt21_*.png")))==24,"rodolpho 24 bt21_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt21_*.png")),"sombra sem duplicar bt21_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 111" in wf and "esperado: 10387" in wf and "Batuta 1059 PNGs" in wf,"workflow 111/10387 rodolpho 1059")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==111 and total==10387,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.479.0"' in c3 and "FR_XB15_23 3577" in c3 and "EXTRA_EQ[3272]" in c3 and "extraBatuta15=carregarAtlas(extra_batuta15_t3x," in c3 and "atlasResidente[1]&&!extraBatuta15" in c3 and "frame<3554?extraDarkness15:extraBatuta15" in c3,"3ds 0.479.0 atlas extra_batuta15 dono 1")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.367.0"' in cr and "#define NPOSE 2958" in cr and "#define TEX_MAX 3401" in cr and cr.count("POSE_XB21_")>=24,"r36s 2.367.0 POSE_XB21")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==60,f"blend Batuta {_blend}==60")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==725,f"blend total 11 {_total}==725 (triplo21 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
