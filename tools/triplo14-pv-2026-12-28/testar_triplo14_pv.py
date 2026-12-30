#!/usr/bin/env python3
"""Teste host triplo14 PV 2026-12-28 (Mobile 0.436.0 local)."""
import json, re, zipfile
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = (BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
falhas=[]
def ok(cond,msg):
 print(("OK " if cond else "FALHA ")+msg)
 if not cond: falhas.append(msg)
man=json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
poses=[i["pose"] for i in man["poses"]]
ok(len(poses)==24,"24 poses")
for p in poses:
 ok(KT.count(f'QuadroAnim("pv14_{p}"')==1,f"pv14_{p} 1x no clip")
 m=re.search(rf'QuadroAnim\("pv14_{p}", \d+([^)]*)\)',KT)
 ok(m and "hit" not in m.group(1),f"pv14_{p} sem hit")
trocas=json.loads((Path(__file__).parent/"trocas-clips.json").read_text())
ok(len(trocas)==24,"24 trocas blend 222->198")
ok("TRIPLO14_PV_2026_12_28" in KT and '"0.436.0"' in KT,"versao 0.436.0")
g=(BASE/"mobile/app/build.gradle.kts").read_text()
ok("versionCode = 499" in g and 'versionName = "0.436.0"' in g,"gradle 499")
m=re.search(r"private fun fatorPosePv1420261228.*?else -> null",KT,re.S)
ok(m and m.group(0).count("1.1818f")==24,"fatorPosePv14 24 entradas")
ok("fatorPoseJ1420261228(pose) ?:\n        fatorPosePv1420261228(pose) ?:\n        1f" in KT,"fatorPosePv14 na cadeia")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO14_PV\b",KT))==2,"preload triplo14 pv")
# defeito irmao: listas triplo14 nos ramos donos, nao no PV; sem duplicata Mushi no Piu
inicio=KT.index('val todas = when (def.pasta)'); fim=KT.index('else -> POSES_PRELOAD',inicio)
ramos={}
for mm in re.finditer(r'(?m)^                    "([a-z]+)" ->',KT[inicio:fim]):
    pass
ms=list(re.finditer(r'(?m)^                    "([a-z]+)" ->',KT[inicio:fim]))
for i,mm in enumerate(ms):
    ramos[mm.group(1)]=KT[inicio+mm.start():inicio+(ms[i+1].start() if i+1<len(ms) else fim-inicio)]
ok("POSES_PRELOAD_TRIPLO14 +" in ramos["guigo"],"preload triplo14 Darkness no ramo guigo")
ok("POSES_PRELOAD_TRIPLO14_BATUTA" in ramos["rodolpho"],"preload triplo14 Batuta no ramo rodolpho")
ok("POSES_PRELOAD_TRIPLO14_NUSCAS" in ramos["nuscas"],"preload triplo14 Nuscas no ramo nuscas")
ok("POSES_PRELOAD_TRIPLO14_ALEX" in ramos["alex"],"preload triplo14 Alex no ramo alex")
ok("POSES_PRELOAD_TRIPLO14_PV" in ramos["pv"] and "POSES_PRELOAD_TRIPLO14_BATUTA" not in ramos["pv"],"preload triplo14 PV so no ramo pv")
ok(ramos["piu"].count("POSES_PRELOAD_TRIPLO13_MUSHI")==0,"sem duplicata triplo13 Mushi no ramo piu")
copia=BASE/"mobile/app/src/main/assets/sprites/pv/skin1"
ok(len(list(copia.glob("pv14_*.png")))==24,"pv 24 pv14_* proprias sem duplicar")
wf=(BASE/"mobile/.github/workflows/build.yml").read_text()
ok("esperado: 93" in wf and "esperado: 8755" in wf and "PV 634 PNGs" in wf,"workflow 93/8755/PV634")
zips=sorted((BASE/"mobile/tools").glob("sprites-*-parte*.zip"))
total=sum(len(zipfile.ZipFile(z).namelist()) for z in zips)
ok(len(zips)==93 and total==8755,f"zips {len(zips)}/{total}")
c3=(BASE/"3ds/source/main.c").read_text()
ok('#define VERSAO_JOGO "0.411.0"' in c3 and "FR_XPV6_23 1945" in c3 and "EXTRA_EQ[1640]" in c3 and "extraPv6=carregarAtlas(extra_pv6_t3x," in c3,"3ds 0.411.0 atlas extra_pv6")
cr=(Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok('#define VERSAO "2.299.0"' in cr and "#define NPOSE 1326" in cr and cr.count("POSE_XPV14_")>=24,"r36s 2.299.0 POSE_XPV14")
_blend=KT.count('QuadroAnim("pv2_b_')
ok(_blend==198,f"blend PV {_blend}==198")
prefixos=["w_b_","v_b_","u_b_","a_b_","p_b_","m2_b_","s2_b_","r2_b_","g2_b_","j2_b_","pv2_b_"]
_total=sum(KT.count(f'QuadroAnim("{p}') for p in prefixos)
ok(_total==2215,f"blend total 11 {_total}==2215")
print("FALHAS",len(falhas))
raise SystemExit(1 if falhas else 0)
