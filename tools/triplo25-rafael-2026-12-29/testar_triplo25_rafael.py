#!/usr/bin/env python3
"""Teste host triplo25 Rafael 2026-12-29 (Mobile 0.554.0 local)."""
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
 ok(KT.count(f'QuadroAnim("rf25_{p}"')==1,f"rf25_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("rf25_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"rf25_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 27->4")
ok("TRIPLO25_RAFAEL_2026_12_29" in KT and '"0.554.0"' in KT,"versao 0.554.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 617" in g and 'versionName = "0.554.0"' in g,"gradle 617")
m=re.search(r"private fun fatorPoseRf2520261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf25 24 entradas")
ok("fatorPoseSo2520261229(pose) ?:\n        fatorPoseRf2520261229(pose) ?:\n        1f" in KT,"fatorPoseRf25 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO25_RAFAEL\b",KT))==2,"preload triplo25 rafael")
ok("POSES_PRELOAD_TRIPLO24_RAFAEL +\n                        POSES_PRELOAD_TRIPLO25_RAFAEL\n" in KT,"preload rf25 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf25_*.png")))==24,"rafael 24 rf25_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf25_*.png")),"sombra sem duplicar rf25_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 125" in wf and "esperado: 11587" in wf and "Rafael 898 PNGs" in wf,"workflow 125/11587 rafael 898")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==125 and total==11587,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.529.0"' in c3 and "FR_XR17_23 4777" in c3 and "EXTRA_EQ[4472]" in c3 and "extraRafael17=carregarAtlas(extra_rafael17_t3x," in c3 and "atlasResidente[9]&&!extraRafael17" in c3 and "frame<4754?extraSombra19:extraRafael17" in c3,"3ds 0.529.0 atlas extra_rafael17 dono 9")
ok("frame<4754?6:9" in c3 and "frame<4754?extraSombra19:extraRafael17" in c3 and "frame<4754?frame-4730:frame-4754" in c3,"cadeias dono/atlas/indice rafael17")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.417.0"' in cr and "#define NPOSE 4158" in cr and "#define TEX_MAX 4697" in cr and cr.count("POSE_XRF25_")>=24,"r36s 2.417.0 POSE_XRF25")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("r2_b_')
ok(_blend==4,f"blend Rafael {_blend}==4")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==47,f"blend total 11 {_total}==47")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
