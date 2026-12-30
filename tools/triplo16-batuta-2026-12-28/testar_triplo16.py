#!/usr/bin/env python3
"""Teste host triplo16 Batuta 2026-12-28 (Mobile 0.449.0 local)."""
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
 ok(KT.count(f'QuadroAnim("bt16_{p}"')==1,f"bt16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("bt16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"bt16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 204->180")
ok("TRIPLO16_BATUTA_2026_12_28" in KT and '"0.449.0"' in KT,"versao 0.449.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 512" in g and 'versionName = "0.449.0"' in g,"gradle 512")
m=re.search(r"private fun fatorPoseBt1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseBt16 24 entradas")
ok("fatorPoseDk1620261228(pose) ?:\n        fatorPoseBt1620261228(pose) ?:\n        1f" in KT,"fatorPoseBt16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_BATUTA\b",KT))==2,"preload triplo16 batuta")
copia=BASE/"mobile/app/src/main/assets/sprites/rodolpho/skin1"
ok(len(list(copia.glob("bt16_*.png")))==24,"rodolpho 24 bt16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("bt16_*.png")),"sombra sem duplicar bt16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9067" in wf and "Batuta 939 PNGs" in wf,"workflow 99/9067 rodolpho 939")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9067,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.424.0"' in c3 and "FR_XB10_23 2257" in c3 and "EXTRA_EQ[1952]" in c3 and "extraBatuta10=carregarAtlas(extra_batuta10_t3x," in c3 and "atlasResidente[1]&&!extraBatuta10" in c3 and "frame<2138?extraRafael7:frame<2162?extraGil7:frame<2186?extraJao8:frame<2210?extraPv7:frame<2234?extraDarkness10:extraBatuta10" in c3,"3ds 0.424.0 atlas extra_batuta10 dono 1 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.312.0"' in cr and "#define NPOSE 1638" in cr and "#define TEX_MAX 1961" in cr and cr.count("POSE_XB16_")>=24,"r36s 2.312.0 POSE_XB16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("v_b_')
ok(_blend==180,f"blend Batuta {_blend}==180")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1903,f"blend total 11 {_total}==1903 (triplo16 Batuta tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
