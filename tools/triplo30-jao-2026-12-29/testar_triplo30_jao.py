#!/usr/bin/env python3
"""Teste host triplo30 Jao 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("j30_{p}"')==1,f"j30_{p} 1x no clip")
 params=quadro_params(f"j30_{p}")
 ok(params is not None and "hit" not in params,f"j30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_JAO_2026_12_29" in KT and '"0.603.0"' in KT,"versao 0.603.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 666" in g and 'versionName = "0.603.0"' in g,"gradle 666")
m=re.search(r"private fun fatorPoseJ3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseJ30 24 entradas")
ok("fatorPoseGl3020261229(pose) ?:\n        fatorPoseJ3020261229(pose) ?:\n        1f" in KT,"fatorPoseJ30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_JAO\b",KT))==2,"preload triplo30 jao")
ok("POSES_PRELOAD_TRIPLO29_JAO +\n                        POSES_PRELOAD_TRIPLO30_JAO\n" in KT,"preload gl30 no ramo jao")
copia=BASE/"mobile/app/src/main/assets/sprites/joao/skin1"
ok(len(list(copia.glob("j30_*.png")))==24,"jao 24 j30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("j30_*.png")),"copia sem duplicar j30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12763" in wf and "Jao 994 PNGs" in wf,"workflow 136/12763 jao 994")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12763,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.578.0"' in c3 and "FR_XJ22_23 5953" in c3 and "EXTRA_EQ[5648]" in c3 and "extraJao22=carregarAtlas(extra_jao22_t3x," in c3 and "atlasResidente[7]&&!extraJao22" in c3,"3ds 0.578.0 atlas extra_jao22 dono 7")
ok("frame<5762?1:frame<5786?2:frame<5810?5:frame<5834?3:frame<5858?4:frame<5882?6:frame<5906?9:frame<5930?10:7" in c3 and "frame<5762?extraBatuta23:frame<5786?extraNuscas22:frame<5810?extraAlex23:frame<5834?extraPiu22:frame<5858?extraMushi21:frame<5882?extraSombra23:frame<5906?extraRafael22:frame<5930?extraGil21:extraJao22" in c3 and "frame<5762?frame-5738:frame<5786?frame-5762:frame<5810?frame-5786:frame<5834?frame-5810:frame<5858?frame-5834:frame<5882?frame-5858:frame<5906?frame-5882:frame<5930?frame-5906:frame-5930" in c3,"cadeias dono/atlas/indice jao21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.466.0"' in cr and "#define NPOSE 5334" in cr and "#define TEX_MAX 5993" in cr and cr.count("POSE_XJ30_")>=24,"r36s 2.466.0 POSE_XJ30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","j2_b_","j2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
