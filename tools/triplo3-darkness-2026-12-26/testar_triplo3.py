#!/usr/bin/env python3
"""Teste host triplo3 Darkness 2026-12-26 (Mobile 0.258.0 local).
Trava: 24 y_* nos assets do guigo (canvas 520, pes na base, sem
chroma residual forte), cada y_* em >=1 clip do Darkness, blend
w_b_* nos clips dele 558 -> 534 de 952, fatorPoseY20261226 com 24
entradas 1.1818f ligado na cadeia depois do XB, preload so no
guigo (sem y_* na pasta sombra, prova def do copiado +
sombraProprio=false), versao 0.258.0/321, ticks/quadros/hit de
todos os clips intactos vs backup pre-remapeamento, y_* nos zips
byte a byte, workflow 55 partes/5563 sprites, Darkness 586,
Jhonatan fora, levas t_*/x_* intactas nos clips."""
import hashlib, json, re, zipfile
from pathlib import Path
from PIL import Image
import numpy as np

BASE = Path(__file__).resolve().parents[3]
MOB = BASE / "mobile"
KT = (MOB / "app/src/main/java/br/com/darknessmetal7/guigofighters"
      / "MainActivity.kt").read_text()
MAN = json.loads((Path(__file__).parent
                  / "manifesto-assets.json").read_text())
TROCAS = json.loads((Path(__file__).parent
                     / "trocas-clips.json").read_text())
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


clip_re = re.compile(
    r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", '
    r'listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
clips = {m.group(1): m.group(2) for m in clip_re.finditer(KT)}
DONO = r"DARKNESS|GARRA|REKKA|TELEPORTE|MAX_DARKNESS"
pasta = MOB / "app/src/main/assets/sprites/guigo/skin1"
usados = 0
for item in MAN["poses"]:
    f = pasta / f"y_{item['pose']}.png"
    if not f.exists():
        ok(False, f"falta {f.name}")
        continue
    im = Image.open(f).convert("RGBA")
    if im.height != 520:
        ok(False, f"{f.name} canvas {im.size}")
    a = np.asarray(im).astype(int)
    opaco = a[..., 3] > 96
    if opaco.sum() < 3000:
        ok(False, f"{f.name} quase vazio")
    ys = np.nonzero(opaco.any(axis=1))[0]
    if len(ys) and ys.max() < 500:
        ok(False, f"{f.name} flutuando (base {ys.max()})")
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    magenta = opaco & (r > 235) & (g < 35) & (b > 235)
    verde = opaco & (g > 235) & (r < 35) & (b < 35)
    if magenta.sum() > 200 or verde.sum() > 200:
        ok(False, f"{f.name} chroma residual mag={magenta.sum()} "
                  f"verde={verde.sum()}")
    token = f'"y_{item["pose"]}"'
    if any(token in corpo for cn, corpo in clips.items()
           if re.search(DONO, cn)):
        usados += 1
    else:
        ok(False, f"y_{item['pose']} fora dos clips do Darkness")
ok(len(MAN["poses"]) == 24, "24 poses no manifesto")
ok(usados == 24, f"24/24 y_* nos clips (usados={usados})")
ok(len(TROCAS) == 24
   and len({(t["clip"], t["quadro"]) for t in TROCAS}) == 24,
   "24 trocas em slots distintos")
ok(all(t["slot_antigo"].startswith("w_b_") for t in TROCAS),
   "slots antigos todos w_b_*")

vb = sum(corpo.count('"w_b_') for corpo in clips.values())
ok(vb == 510, f"blend w_b_* nos clips do Darkness 558->534->510 triplo4 (={vb})")
# levas anteriores intactas: t_* e x_* seguem nos clips
ok(sum(corpo.count('"t_') for corpo in clips.values()) >= 264,
   "t_* das 264 seguem nos clips")
ok(sum(corpo.count('"x_') for corpo in clips.values()) >= 48,
   "x_* Darkness+Batuta seguem nos clips")

# fatorPose: subfuncao nova, 23 entradas, ligada antes do 1f
m = re.search(r"private fun fatorPoseY20261226.*?else -> null",
              KT, re.S)
ok(m is not None and m.group(0).count("-> 1.1818f") == 24,
   "fatorPoseY20261226 com 24 entradas 1.1818f")
ok("fatorPoseXB20261226(pose) ?:\n"
   "        fatorPoseY20261226(pose) ?:\n"
   "        fatorPoseZB20261226(pose) ?:\n"
   "        fatorPoseK20261226(pose) ?:\n"
   "        fatorPoseQB20261226(pose) ?:\n"
   "        fatorPoseN2Nuscas20261226(pose) ?:\n        1f" in KT,
   "fatorPoseY ligado na cadeia antes do 1f final")
ok(len(re.findall(r"POSES_PRELOAD_TRIPLO3\b", KT)) == 2,
   "preload triplo3 definido + 1 uso (so guigo)")
ok("val l = Lutador(LUTADORES[estilo], x, lado, 1)" in KT
   and "val sombraProprio = false" in KT
   and "val defSprite = if (sombraProprio)" in KT
   and "obterSprite(defSprite, l.skin, pose)" in KT,
   "Sombra copia le pasta do copiado (defSprite=l.def)")
ok(not list((MOB / "app/src/main/assets/sprites/sombra/skin1")
            .glob("y_*.png")),
   "sem y_* duplicado na pasta sombra")
ok('VERSAO_JOGO = "0.263.0"' in KT
   and "TRIPLO3_DARKNESS_2026_12_26" in KT, "versao kt >=0.258.0 (0.263.0 triplo2 nuscas)")
g = (MOB / "app/build.gradle.kts").read_text()
ok("versionCode = 326" in g and 'versionName = "0.263.0"' in g,
   "gradle >=0.258.0/321 (0.263.0/326)")
ok("jonathan" not in str(MAN).lower()
   and "jhonatan" not in str(MAN).lower(), "jhonatan fora")

# ticks/hit vs backup
bak = Path(__file__).parent / "backups/MainActivity-antes-0.258.kt.bak"
ok(bak.exists(), "backup pre-remapeamento existe")
if bak.exists():
    velho = bak.read_text()

    def assinatura(txt):
        out = {}
        for mm in clip_re.finditer(txt):
            frames = re.findall(
                r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)', mm.group(2))
            out[mm.group(1)] = (
                sum(int(t) for _, t, _ in frames),
                [(t, p) for _, t, p in frames if "hit" in p],
                len(frames))
        return out
    a1, a2 = assinatura(velho), assinatura(KT)
    ok(a1.keys() == a2.keys(), "mesmos clips")
    dif = [c for c in a1 if a1[c] != a2[c]]
    ok(not dif, f"ticks/quadros/hit intactos (dif={dif[:5]})")

# zips de subida byte a byte
zips = sorted((MOB / "tools").glob("sprites-*-parte*.zip"))
nomes_zip = {}
for z in zips:
    with zipfile.ZipFile(z) as zz:
        ok(zz.testzip() is None, f"{z.name} testzip limpo")
        for info in zz.infolist():
            nomes_zip[info.filename] = (z, info)
faltam, difere = [], []
for item in MAN["poses"]:
    rel = item["arquivo"]
    if rel not in nomes_zip:
        faltam.append(rel)
        continue
    z, _info = nomes_zip[rel]
    with zipfile.ZipFile(z) as zz:
        dados_zip = zz.read(rel)
    dados_disco = (MOB / "app/src/main/assets" / rel).read_bytes()
    if hashlib.md5(dados_zip).hexdigest() != \
            hashlib.md5(dados_disco).hexdigest():
        difere.append(rel)
ok(not faltam, f"y_* nos zips (faltam {faltam[:3]})")
ok(not difere, f"y_* byte a byte nos zips (difere {difere[:3]})")
print(f"partes zip={len(zips)} sprites zip={len(nomes_zip)}")
ok(len(zips) == 56 and len(nomes_zip) == 5659,
   "56 partes / 5659 sprites")
wf = (MOB / ".github/workflows/build.yml").read_text()
ok("Mobile 0.263.0 (code 326)" in wf and "(esperado: 56)" in wf
   and "(esperado: 5659)" in wf and "Darkness 610 PNGs" in wf
   and "Batuta 627 PNGs" in wf,
   "workflow >=0.258.0/321 (0.263.0/326), 56 partes, 5635 sprites, Darkness 610")
readme = (MOB / "README.md").read_text()
ok("0.258.0 LOCAL (TRIPLO 3 DO DARKNESS" in readme[:20000],
   "README entrada 0.258.0 (abaixo da 0.259.0)")

print("FALHAS:", len(falhas))
for f in falhas:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
