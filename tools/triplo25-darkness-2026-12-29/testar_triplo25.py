#!/usr/bin/env python3
"""Teste host triplo25 Darkness 2026-12-29 (Mobile 0.547.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk25_{p}"')==1,f"dk25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 16->0")
ok(sum(1 for t in trocas if t["slot_antigo"].startswith("w_b_"))==16,"16 slots blend substituidos")
ok("TRIPLO25_DARKNESS_2026_12_29" in KT and '"0.547.0"' in KT,"versao 0.547.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 610" in g and 'versionName = "0.547.0"' in g,"gradle 610")
m=re.search(r"private fun fatorPoseDk2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk25 24 entradas")
ok("fatorPosePv2420261229(pose) ?:\n        fatorPoseDk2520261229(pose) ?:\n        1f" in KT,"fatorPoseDk25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25\b",KT))==2,"preload triplo25 darkness")
ok("POSES_PRELOAD_TRIPLO22 +\n                        POSES_PRELOAD_TRIPLO23 +\n                        POSES_PRELOAD_TRIPLO24 +\n                        POSES_PRELOAD_TRIPLO25 +\n                        POSES_PRELOAD_TRIPLO8 +" in KT,"preload 23/24/25 no ramo guigo")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk25_*.png")))==24,"guigo 24 dk25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk25_*.png")),"sombra sem duplicar dk25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11419" in wf and "Darkness 1138 PNGs" in wf,"workflow 122/11419 guigo 1138")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11419,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.522.0"' in c3 and "FR_XD19_23 4609" in c3 and "EXTRA_EQ[4304]" in c3 and "extraDarkness19=carregarAtlas(extra_darkness19_t3x," in c3 and "atlasResidente[0]&&!extraDarkness19" in c3 and "frame<4586?extraPv16:extraDarkness19" in c3,"3ds 0.522.0 atlas extra_darkness19 dono 0")
ok("frame<4562?7:frame<4586?11:0" in c3 and "frame<4562?frame-4538:frame<4586?frame-4562:frame-4586" in c3,"cadeias dono/indice darkness19")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.410.0"' in cr and "#define NPOSE 3990" in cr and "#define TEX_MAX 4505" in cr and cr.count("POSE_XD25_")>=24,"r36s 2.410.0 POSE_XD25")
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==0,f"blend Darkness {_blend}==0 zerado")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==121,f"blend total 11 {_total}==121 (triplo25 Darkness tirou 16)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
