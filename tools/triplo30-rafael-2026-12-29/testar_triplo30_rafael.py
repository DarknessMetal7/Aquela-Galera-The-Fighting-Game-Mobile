#!/usr/bin/env python3
"""Teste host triplo30 Rafael 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("rf30_{p}"')==1,f"rf30_{p} 1x no clip")
 params=quadro_params(f"rf30_{p}")
 ok(params is not None and "hit" not in params,f"rf30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_RAFAEL_2026_12_29" in KT and '"0.601.0"' in KT,"versao 0.601.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 664" in g and 'versionName = "0.601.0"' in g,"gradle 664")
m=re.search(r"private fun fatorPoseRf3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseRf30 24 entradas")
ok("fatorPoseSo3020261229(pose) ?:\n        fatorPoseRf3020261229(pose) ?:\n        1f" in KT,"fatorPoseRf30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_RAFAEL\b",KT))==2,"preload triplo30 rafael")
ok("POSES_PRELOAD_TRIPLO29_RAFAEL +\n                        POSES_PRELOAD_TRIPLO30_RAFAEL\n" in KT,"preload rf30 no ramo rafael")
copia=BASE/"mobile/app/src/main/assets/sprites/rafael/skin1"
ok(len(list(copia.glob("rf30_*.png")))==24,"rafael 24 rf30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("rf30_*.png")),"copia sem duplicar rf30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12715" in wf and "Rafael 1018 PNGs" in wf,"workflow 136/12715 rafael 1018")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12715,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.576.0"' in c3 and "FR_XR22_23 5905" in c3 and "EXTRA_EQ[5600]" in c3 and "extraRafael22=carregarAtlas(extra_rafael22_t3x," in c3 and "atlasResidente[9]&&!extraRafael22" in c3,"3ds 0.576.0 atlas extra_rafael22 dono 9")
ok("frame<5762?1:frame<5786?2:frame<5810?5:frame<5834?3:frame<5858?4:frame<5882?6:9" in c3 and "frame<5762?extraBatuta23:frame<5786?extraNuscas22:frame<5810?extraAlex23:frame<5834?extraPiu22:frame<5858?extraMushi21:frame<5882?extraSombra23:extraRafael22" in c3 and "frame<5762?frame-5738:frame<5786?frame-5762:frame<5810?frame-5786:frame<5834?frame-5810:frame<5858?frame-5834:frame<5882?frame-5858:frame-5882" in c3,"cadeias dono/atlas/indice rafael22")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.464.0"' in cr and "#define NPOSE 5286" in cr and "#define TEX_MAX 5945" in cr and cr.count("POSE_XRF30_")>=24,"r36s 2.464.0 POSE_XRF30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
