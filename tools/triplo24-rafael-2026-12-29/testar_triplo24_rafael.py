#!/usr/bin/env python3
"""Teste host triplo24 Rafael 2026-12-29 (Mobile 0.542.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf24_{p}"')==1,f"rf24_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf24_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf24_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 33->27")
ok("TRIPLO24_RAFAEL_2026_12_29" in KT and '"0.543.0"' in KT,"versao 0.543.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 606" in g and 'versionName = "0.543.0"' in g,"gradle 606")
m=re.search(r"private fun fatorPoseRf2420261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf24 24 entradas")
ok("fatorPoseSo2420261229(pose) ?:\n        fatorPoseRf2420261229(pose) ?:\n        1f" in KT,"fatorPoseRf24 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO24_RAFAEL\b",KT))==2,"preload triplo24 rafael")
ok("POSES_PRELOAD_TRIPLO23_RAFAEL +\n                        POSES_PRELOAD_TRIPLO24_RAFAEL\n" in KT,"preload rf24 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf24_*.png")))==24,"rafael 24 rf24_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf24_*.png")),"sombra sem duplicar rf24_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 122" in wf and "esperado: 11323" in wf and "Rafael 874 PNGs" in wf,"workflow 122/11323 rafael 874")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==122 and total==11323,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.518.0"' in c3 and "FR_XR16_23 4513" in c3 and "EXTRA_EQ[4208]" in c3 and "extraRafael16=carregarAtlas(extra_rafael16_t3x," in c3 and "atlasResidente[9]&&!extraRafael16" in c3 and "frame<4490?extraSombra18:extraRafael16" in c3,"3ds 0.518.0 atlas extra_rafael16 dono 9")
ok("frame<4466?4:frame<4490?6:9" in c3 and "frame<4466?extraMushi16:frame<4490?extraSombra18:extraRafael16" in c3 and "frame<4466?frame-4442:frame<4490?frame-4466:frame-4490" in c3,"cadeias dono/atlas/indice rafael16")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.406.0"' in cr and "#define NPOSE 3894" in cr and "#define TEX_MAX 4409" in cr and cr.count("POSE_XRF24_")>=24,"r36s 2.406.0 POSE_XRF24")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==27,f"blend Rafael {_blend}==27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==143,f"blend total 11 {_total}==143")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
