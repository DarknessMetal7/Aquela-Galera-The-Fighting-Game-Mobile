#!/usr/bin/env python3
"""Teste host triplo30 Sombra 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("so30_{p}"')==1,f"so30_{p} 1x no clip")
 params=quadro_params(f"so30_{p}")
 ok(params is not None and "hit" not in params,f"so30_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO30_SOMBRA_2026_12_29" in KT and '"0.600.0"' in KT,"versao 0.600.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 663" in g and 'versionName = "0.600.0"' in g,"gradle 663")
m=re.search(r"private fun fatorPoseSo3020261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo30 24 entradas")
ok("fatorPoseMu3020261229(pose) ?:\n        fatorPoseSo3020261229(pose) ?:\n        1f" in KT,"fatorPoseSo30 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO30_SOMBRA\b",KT))==2,"preload triplo30 sombra")
ok("POSES_PRELOAD_TRIPLO29_SOMBRA +\n                        POSES_PRELOAD_TRIPLO30_SOMBRA\n" in KT,"preload so30 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so30_*.png")))==24,"sombra 24 so30_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/guigo/skin1").glob("so30_*.png")),"copia sem duplicar so30_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 136" in wf and "esperado: 12691" in wf and "Sombra 1174 PNGs" in wf,"workflow 136/12691 sombra 1174")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==136 and total==12691,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.575.0"' in c3 and "FR_XS23_23 5881" in c3 and "EXTRA_EQ[5576]" in c3 and "extraSombra23=carregarAtlas(extra_sombra23_t3x," in c3 and "atlasResidente[6]&&!extraSombra23" in c3,"3ds 0.575.0 atlas extra_sombra23 dono 6")
ok("frame<5762?1:frame<5786?2:frame<5810?5:frame<5834?3:frame<5858?4:6" in c3 and "frame<5762?extraBatuta23:frame<5786?extraNuscas22:frame<5810?extraAlex23:frame<5834?extraPiu22:frame<5858?extraMushi21:extraSombra23" in c3 and "frame<5762?frame-5738:frame<5786?frame-5762:frame<5810?frame-5786:frame<5834?frame-5810:frame<5858?frame-5834:frame-5858" in c3,"cadeias dono/atlas/indice sombra23")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.463.0"' in cr and "#define NPOSE 5262" in cr and "#define TEX_MAX 5921" in cr and cr.count("POSE_XSO30_")>=24,"r36s 2.463.0 POSE_XSO30")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
