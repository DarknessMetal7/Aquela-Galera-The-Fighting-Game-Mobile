#!/usr/bin/env python3
"""Teste host triplo16 Darkness 2026-12-28 (Mobile 0.448.0 local)."""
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
 ok(KT.count(f'QuadroAnim("dk16_{p}"')==1,f"dk16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("dk16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"dk16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 225->201")
ok("TRIPLO16_DARKNESS_2026_12_28" in KT and '"0.448.0"' in KT,"versao 0.448.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 511" in g and 'versionName = "0.448.0"' in g,"gradle 511")
m=re.search(r"private fun fatorPoseDk1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk16 24 entradas")
ok("fatorPosePv1520261228(pose) ?:\n        fatorPoseDk1620261228(pose) ?:\n        1f" in KT,"fatorPoseDk16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16\b",KT))==2,"preload triplo16 darkness")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk16_*.png")))==24,"guigo 24 dk16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk16_*.png")),"sombra sem duplicar dk16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 98" in wf and "esperado: 9043" in wf and "Darkness 922 PNGs" in wf,"workflow 98/9043 guigo 922")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==98 and total==9043,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.423.0"' in c3 and "FR_XD10_23 2233" in c3 and "EXTRA_EQ[1928]" in c3 and "extraDarkness10=carregarAtlas(extra_darkness10_t3x," in c3 and "atlasResidente[0]&&!extraDarkness10" in c3 and "frame<2138?extraRafael7:frame<2162?extraGil7:frame<2186?extraJao8:frame<2210?extraPv7:extraDarkness10" in c3,"3ds 0.423.0 atlas extra_darkness10 dono 0 + cadeia Rafael restaurada")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.311.0"' in cr and "#define NPOSE 1614" in cr and "#define TEX_MAX 1913" in cr and cr.count("POSE_XD16_")>=24,"r36s 2.311.0 POSE_XD16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("w_b_')
ok(_blend==201,f"blend Darkness {_blend}==201")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1927,f"blend total 11 {_total}==1927 (triplo16 Darkness tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
