#!/usr/bin/env python3
"""Teste host triplo16 Alex 2026-12-28 (Mobile 0.451.0 local)."""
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
 ok(KT.count(f'QuadroAnim("a16_{p}"')==1,f"a16_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("a16_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"a16_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 241->217")
ok("TRIPLO16_ALEX_2026_12_28" in KT and '"0.451.0"' in KT,"versao 0.451.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 514" in g and 'versionName = "0.451.0"' in g,"gradle 514")
m=re.search(r"private fun fatorPoseA1620261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseA16 24 entradas")
ok("fatorPoseN1620261228(pose) ?:\n        fatorPoseA1620261228(pose) ?:\n        1f" in KT,"fatorPoseA16 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO16_ALEX\b",KT))==2,"preload triplo16 alex")
copia=BASE/"mobile/app/src/main/assets/sprites/alex/skin1"
ok(len(list(copia.glob("a16_*.png")))==24,"alex 24 a16_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("a16_*.png")),"sombra sem duplicar a16_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 99" in wf and "esperado: 9115" in wf and "Alex 900 PNGs" in wf,"workflow 99/9115 alex 900")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==99 and total==9115,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.426.0"' in c3 and "FR_XA9_23 2305" in c3 and "EXTRA_EQ[2000]" in c3 and "extraAlex9=carregarAtlas(extra_alex9_t3x," in c3 and "atlasResidente[5]&&!extraAlex9" in c3 and "frame<2138?extraRafael7:frame<2162?extraGil7:frame<2186?extraJao8:frame<2210?extraPv7:frame<2234?extraDarkness10:frame<2258?extraBatuta10:frame<2282?extraNuscas8:extraAlex9" in c3,"3ds 0.426.0 atlas extra_alex9 dono 5 + cadeia completa")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.314.0"' in cr and "#define NPOSE 1686" in cr and "#define TEX_MAX 2009" in cr and cr.count("POSE_XA16_")>=24,"r36s 2.314.0 POSE_XA16")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("a_b_')
ok(_blend==217,f"blend Alex {_blend}==217")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1855,f"blend total 11 {_total}==1855 (triplo16 Alex tirou 24)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
