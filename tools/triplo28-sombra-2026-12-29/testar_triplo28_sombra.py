#!/usr/bin/env python3
"""Teste host triplo28 Sombra 2026-12-29 (local, sem subir)."""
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
 ok(KT.count(f'QuadroAnim("so28_{p}"')==1,f"so28_{p} 1x no clip")
 params=quadro_params(f"so28_{p}")
 ok(params is not None and "hit" not in params,f"so28_{p} sem hit (balanceado)")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas referencia repetida/vizinho")
ok("TRIPLO28_SOMBRA_2026_12_29" in KT and '"0.578.0"' in KT,"versao 0.578.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 641" in g and 'versionName = "0.578.0"' in g,"gradle 641")
m=re.search(r"private fun fatorPoseSo2820261229.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPoseSo28 24 entradas")
ok("fatorPoseMu2820261229(pose) ?:\n        fatorPoseSo2820261229(pose) ?:\n        1f" in KT,"fatorPoseSo28 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO28_SOMBRA\b",KT))==2,"preload triplo28 sombra")
ok("POSES_PRELOAD_TRIPLO27_SOMBRA +\n                        POSES_PRELOAD_TRIPLO28_SOMBRA\n" in KT,"preload so28 no ramo sombra")
copia=BASE/"mobile/app/src/main/assets/sprites/sombra/skin1"
ok(len(list(copia.glob("so28_*.png")))==24,"sombra 24 so28_* proprias")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 132" in wf and "esperado: 12163" in wf and "Sombra 1126 PNGs" in wf,"workflow 132/12163 sombra 1126")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==132 and total==12163,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.553.0"' in c3 and "FR_XS21_23 5353" in c3 and "EXTRA_EQ[5048]" in c3 and "extraSombra21=carregarAtlas(extra_sombra21_t3x," in c3 and "atlasResidente[6]&&!extraSombra21" in c3,"3ds 0.553.0 atlas extra_sombra21 dono 6")
ok("frame<5330?4:6" in c3 and "frame<5330?extraMushi19:extraSombra21" in c3 and "frame<5330?frame-5306:frame-5330" in c3,"cadeias dono/atlas/indice sombra21")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.441.0"' in cr and "#define NPOSE 4734" in cr and "#define TEX_MAX 5345" in cr and cr.count("POSE_XSO28_")>=24,"r36s 2.441.0 POSE_XSO28")
_prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in _prefixos)
ok(_total==0,f"blend total 11 {_total}==0")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
