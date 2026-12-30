#!/usr/bin/env python3
"""Teste host triplo30 Piu 2026-12-29 (local, sem subir)."""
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
# balanced parse for hit check
def quadro_params(token):
 m=re.search(r'QuadroAnim\("'+re.escape(token)+r'",\s*\d+',KT)
 if not m: return None
 k=m.end(); d=1
 while d and k<len(KT):
  if KT[k]=='(': d+=1
  elif KT[k]==')': d-=1
  k+=1
 return KT[m.end():k-1]
for p in poses:
 ok(KT.count(f'QuadroAnim("p30_{p}"')==1,f"p30_{p} 1x no clip")
 params=quadro_params(f"p30_{p}")
 ok(params is not None and "hit" not in params,f"p30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_PIU_2026_12_29" in KT and '"0.598.0"' in KT,"versao 0.598.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 661" in g and 'versionName = "0.598.0"' in g,"gradle 661")
m=re.search(r"private fun fatorPoseP3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseP30 24 entradas")
ok("fatorPoseA3020261229(pose) ?:\n        fatorPoseP3020261229(pose) ?:\n        1f" in KT,"fatorPoseP30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_PIU\b",KT))==2,"preload triplo30 piu")
ok("POSES_PRELOAD_TRIPLO29_PIU +\n                        POSES_PRELOAD_TRIPLO30_PIU +\n" in KT,"preload p30 no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/piu/skin1"
ok(len(list(copia.glob("p30_*.png")))==24,"piu 24 p30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("p30_*.png")),"sombra sem duplicar p30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12643" in wf and "Piu 1207 PNGs" in wf,"workflow 136/12643 piu 1207")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12643,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.573.0"' in c3 and "FR_XP22_23 5833" in c3 and "EXTRA_EQ[5528]" in c3 and "extraPiu22=carregarAtlas(extra_piu22_t3x," in c3 and "atlasResidente[3]&&!extraPiu22" in c3,"3ds 0.573.0 atlas extra_piu22 dono 3")
ok("frame<5810?5:3" in c3 and "frame<5810?extraAlex23:extraPiu22" in c3 and "frame<5810?frame-5786:frame-5810" in c3,"cadeias dono/atlas/indice piu22")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.461.0"' in cr and "#define NPOSE 5214" in cr and "#define TEX_MAX 5873" in cr and cr.count("POSE_XP30_")>=24,"r36s 2.461.0 POSE_XP30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
