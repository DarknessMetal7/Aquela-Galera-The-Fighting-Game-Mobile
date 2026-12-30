"""Teste host triplo2 Jao 2026-12-26 (Mobile 0.272.0 local).
24 ja2_* nos clips do Jao, blend j2_b_* 482->458, fator/
preload so gil, Sombra copia le pasta gil, versao 0.272.0/334, ticks/
hit intactos vs backup, zips byte a byte, workflow 60/5851."""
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
DONO = r"JAO"
pasta = MOB / "app/src/main/assets/sprites/joao/skin1"
usados = 0
for item in MAN["poses"]:
    f = pasta / f"ja2_{item['pose']}.png"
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
    token = f'"ja2_{item["pose"]}"'
    if any(token in corpo for cn, corpo in clips.items()
           if re.search(DONO, cn)):
        usados += 1
    else:
        ok(False, f"ja2_{item['pose']} fora dos clips do Jao")
ok(len(MAN["poses"]) == 24, "24 poses no manifesto")
ok(usados == 24, f"24/24 ja2_* nos clips (usados={usados})")
ok(len(TROCAS) == 24
   and len({(t["clip"], t["quadro"]) for t in TROCAS}) == 24,
   "24 trocas em slots distintos")
ok(all(t["slot_antigo"].startswith("j2_b_") for t in TROCAS),
   "slots antigos todos j2_b_*")

vb = 0
for _m in re.finditer(r'val CLIP_\w*_JAO by lazy \{ ClipAnim\(', KT):
    _i = _m.end(); _d = 1; _j = _i
    while _d:
        if KT[_j] == '(': _d += 1
        elif KT[_j] == ')': _d -= 1
        _j += 1
    vb += KT[_i:_j].count('"j2_b_')
ok(vb == 458, f"blend j2_b_* nos clips do Jao 482->458 (={vb})")

# fatorPose: subfuncao nova, 24 entradas, ligada antes do 1f
m = re.search(r"private fun fatorPoseJa2Jao20261226.*?else -> null",
              KT, re.S)
ok(m is not None and m.group(0).count("-> 1.1818f") == 24,
   "fatorPoseJa2Jao20261226 com 24 entradas 1.1818f")
ok("fatorPoseGl2Gil20261226(pose) ?:\n"
   "        fatorPoseJa2Jao20261226(pose) ?:\n        1f" in KT,
   "fatorPoseGl2 ligado na cadeia antes do 1f final")
ok(KT.count("POSES_PRELOAD_TRIPLO2_JAO") == 2,
   "preload triplo2 gil definido + 1 uso (so gil)")
ok("val l = Lutador(LUTADORES[estilo], x, lado, 1)" in KT
   and "val sombraProprio = false" in KT
   and "val defSprite = if (sombraProprio)" in KT
   and "obterSprite(defSprite, l.skin, pose)" in KT,
   "Sombra copia le pasta do copiado gil (defSprite=l.def)")
ok(len(list((MOB / "app/src/main/assets/sprites/joao/skin1")
            .glob("ja2_*.png"))) == 24,
   "24 ja2_* na pasta gil")
ok('VERSAO_JOGO = "0.272.0"' in KT
   and "TRIPLO2_GIL_2026_12_26" in KT, "versao kt 0.272.0 triplo2 gil")
g = (MOB / "app/build.gradle.kts").read_text()
ok("versionCode = 335" in g and 'versionName = "0.272.0"' in g,
   "gradle 0.272.0/334")
ok(len(list((MOB / "app/src/main/assets/sprites/sombra/skin1").glob("ja2_*.png"))) == 0,
   "nenhum ja2_* duplicado na pasta sombra")
ok("jonathan" not in str(MAN).lower()
   and "jhonatan" not in str(MAN).lower(), "jhonatan fora")

# ticks/hit vs backup
bak = Path(__file__).parent / "backups/MainActivity-antes-0.271.kt"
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
    ok(set(a1) == set(a2), "mesmos clips")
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
ok(not faltam, f"ja2_* nos zips (faltam {faltam[:3]})")
ok(not difere, f"ja2_* byte a byte nos zips (difere {difere[:3]})")
print(f"partes zip={len(zips)} sprites zip={len(nomes_zip)}")
ok(len(zips) == 60 and len(nomes_zip) == 5875,
   "60 partes / 5875 sprites (5851 + 24 triplo2 jao)")
wf = (MOB / ".github/workflows/build.yml").read_text()
ok("(esperado: 60)" in wf and "(esperado: 5875)" in wf
   and "Darkness 634 PNGs" in wf and "Batuta 651 PNGs" in wf
   and "Nuscas 582 PNGs" in wf and "Alex 588 PNGs" in wf and "Piu 583 PNGs" in wf and "Mushi 582 PNGs" in wf and "Sombra 550 PNGs" in wf and "Rafael 370 PNGs" in wf and "Jao 370 PNGs" in wf and "Jao 370 PNGs" in wf,
   "workflow 60 partes, 5875 sprites, Jao 370")
readme = (MOB / "README.md").read_text()
ok("0.272.0 LOCAL (TRIPLO 2 DO JAO" in readme[:12000],
   "README entrada triplo2 jao 0.272.0")
print("FALHAS:", len(falhas))
for f in falhas:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
