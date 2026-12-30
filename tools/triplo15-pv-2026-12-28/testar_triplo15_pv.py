#!/usr/bin/env python3
"""Teste host triplo15 PV 2026-12-28 (Mobile 0.447.0 local, fecha rodada nos 11)."""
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
 ok(KT.count(f'QuadroAnim("pv15_{p}"')==1,f"pv15_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv15_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv15_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 198->174")
ok("TRIPLO15_PV_2026_12_28" in KT and '"0.447.0"' in KT,"versao 0.447.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 510" in g and 'versionName = "0.447.0"' in g,"gradle 510")
m=re.search(r"private fun fatorPosePv1520261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv15 24 entradas")
ok("fatorPoseJ1520261228(pose) ?:\n        fatorPosePv1520261228(pose) ?:\n        1f" in KT,"fatorPosePv15 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO15_PV\b",KT))==2,"preload triplo15 pv")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv15_*.png")))==24,"pv 24 pv15_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("pv15_*.png")),"sombra sem duplicar pv15_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 97" in wf and "esperado: 9019" in wf and "PV 658 PNGs" in wf,"workflow 97/9019 pv 658")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==97 and total==9019,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.422.0"' in c3 and "FR_XPV7_23 2209" in c3 and "EXTRA_EQ[1904]" in c3 and "extraPv7=carregarAtlas(extra_pv7_t3x," in c3 and "atlasResidente[11]&&!extraPv7" in c3 and "frame<2138?frame-2114:frame<2162?frame-2138:frame<2186?frame-2162:frame-2186" in c3,"3ds 0.422.0 atlas extra_pv7 dono 11 + cadeia offset")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.310.0"' in cr and "#define NPOSE 1590" in cr and "#define TEX_MAX 1889" in cr and cr.count("POSE_XPV15_")>=24,"r36s 2.310.0 POSE_XPV15")
_clips=re.findall(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}',KT,re.S)
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==174,f"blend PV {_blend}==174")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==1951,f"blend total 11 {_total}==1951 (triplo15 tirou 264)")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
