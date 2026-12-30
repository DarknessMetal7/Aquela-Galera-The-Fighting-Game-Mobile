#!/usr/bin/env python3
"""Teste host triplo27 Darkness 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("dk27_{p}"')==1,f"dk27_{p} 1x no clip")
 params=quadro_params(f"dk27_{p}")
 ok(params is not None and "hit" not in params,f"dk27_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida")
ok("TRIPLO27_DARKNESS_2026_12_29" in KT and '"0.561.0"' in KT,"versao 0.561.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 624" in g and 'versionName = "0.561.0"' in g,"gradle 624")
m=re.search(r"private fun fatorPoseDk2720261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseDk27 24 entradas")
ok("fatorPoseRf2620261229(pose) ?:\n        fatorPoseDk2720261229(pose) ?:\n        1f" in KT,"fatorPoseDk27 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO27\b",KT))==2,"preload triplo27")
ok("POSES_PRELOAD_TRIPLO25 +\n                        POSES_PRELOAD_TRIPLO27 +\n" in KT,"preload dk27 no ramo guigo")
copia=BASE/"mobile/app/src/main/assets/sprites/guigo/skin1"
ok(len(list(copia.glob("dk27_*.png")))==24,"guigo 24 dk27_* proprias")
ok(not list((BASE/"mobile/app/src/main/assets/sprites/sombra/skin1").glob("dk27_*.png")),"sombra sem duplicar dk27_*")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 126" in wf and "esperado: 11755" in wf and "Darkness 1162 PNGs" in wf,"workflow 126/11755 darkness 1162")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==126 and total==11755,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.536.0"' in c3 and "FR_XD20_23 4945" in c3 and "EXTRA_EQ[4640]" in c3 and "extraDarkness20=carregarAtlas(extra_darkness20_t3x," in c3 and "atlasResidente[0]&&!extraDarkness20" in c3,"3ds 0.536.0 atlas extra_darkness20 dono 0")
ok("frame<4922?9:0" in c3 and "frame<4922?extraRafael18:extraDarkness20" in c3 and "frame<4922?frame-4898:frame-4922" in c3,"cadeias dono/atlas/indice darkness20")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.424.0"' in cr and "#define NPOSE 4326" in cr and "#define TEX_MAX 4889" in cr and cr.count("POSE_XD27_")>=24,"r36s 2.424.0 POSE_XD27")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
