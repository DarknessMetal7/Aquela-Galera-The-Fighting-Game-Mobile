"""Teste host triplo2 Nuscas 2026-12-26 (Mobile 0.263.0 local).
Trava: 24 n2_* nos assets do nuscas (canvas 520, pes na base, sem
chroma magenta/verde residual forte), cada n2_* em >=1 clip do
Nuscas, blend u_b_* nos clips dele 542 -> 518, fatorPoseN2Nuscas
20261226 com 24 entradas 1.1818f ligado na cadeia depois do QB,
preload so no nuscas (sem n2_* na pasta sombra, prova def do
copiado + sombraProprio=false), card de frente 900x1200 nos
assets e byte a byte no zip, versao 0.263.0/326, ticks/quadros/
hit de todos os clips intactos vs backup pre-remapeamento, n2_*
nos zips byte a byte, workflow 56 partes/5659 sprites, Jhonatan
fora."""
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
DONO = r"NUSCAS"
pasta = MOB / "app/src/main/assets/sprites/nuscas/skin1"
usados = 0
for item in MAN["poses"]:
    f = pasta / f"n2_{item['pose']}.png"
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
    token = f'"n2_{item["pose"]}"'
    if any(token in corpo for cn, corpo in clips.items()
           if re.search(DONO, cn)):
        usados += 1
    else:
        ok(False, f"n2_{item['pose']} fora dos clips do Nuscas")
ok(len(MAN["poses"]) == 24, "24 poses no manifesto")
ok(usados == 24, f"24/24 n2_* nos clips (usados={usados})")
ok(len(TROCAS) == 24
   and len({(t["clip"], t["quadro"]) for t in TROCAS}) == 24,
   "24 trocas em slots distintos")
ok(all(t["slot_antigo"].startswith("u_b_") for t in TROCAS),
   "slots antigos todos u_b_*")

vb = sum(corpo.count('"u_b_') for cn, corpo in clips.items()
         if "NUSCAS" in cn)
ok(vb == 518, f"blend u_b_* nos clips do Nuscas 542->518 (={vb})")

# fatorPose: subfuncao nova, 24 entradas, ligada antes do 1f
m = re.search(r"private fun fatorPoseN2Nuscas20261226.*?else -> null",
              KT, re.S)
ok(m is not None and m.group(0).count("-> 1.1818f") == 24,
   "fatorPoseN2Nuscas20261226 com 24 entradas 1.1818f")
ok("fatorPoseQB20261226(pose) ?:\n"
   "        fatorPoseN2Nuscas20261226(pose) ?:\n        fatorPoseH20261226(pose) ?:\n        1f" in KT,
   "fatorPoseN2 ligado na cadeia antes do 1f final")
ok(KT.count("POSES_PRELOAD_TRIPLO2_NUSCAS") == 2,
   "preload triplo2 nuscas definido + 1 uso (so nuscas)")
ok("val l = Lutador(LUTADORES[estilo], x, lado, 1)" in KT
   and "val sombraProprio = false" in KT
   and "val defSprite = if (sombraProprio)" in KT
   and "obterSprite(defSprite, l.skin, pose)" in KT,
   "Sombra copia le pasta do copiado (defSprite=l.def)")
ok(not list((MOB / "app/src/main/assets/sprites/sombra/skin1")
            .glob("n2_*.png")),
   "sem n2_* duplicado na pasta sombra")
ok('VERSAO_JOGO = "0.264.0"' in KT
   and "TRIPLO2_NUSCAS_2026_12_26" in KT, "versao kt 0.264.0 triplo2 nuscas")
g = (MOB / "app/build.gradle.kts").read_text()
ok("versionCode = 327" in g and 'versionName = "0.264.0"' in g,
   "gradle 0.264.0/327")
ok("jonathan" not in str(MAN).lower()
   and "jhonatan" not in str(MAN).lower(), "jhonatan fora")

# ticks/hit vs backup
bak = Path(__file__).parent / "backups/MainActivity-antes.kt"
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
    ok(set(a1) <= set(a2) and set(a2) - set(a1) <= {"CLIP_HISTORIA_DARKNESS"}, "mesmos clips (+historiaDarkness 0.264.0)")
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
ok(not faltam, f"n2_* nos zips (faltam {faltam[:3]})")
ok(not difere, f"n2_* byte a byte nos zips (difere {difere[:3]})")
print(f"partes zip={len(zips)} sprites zip={len(nomes_zip)}")
ok(len(zips) == 57 and len(nomes_zip) == 5683,
   "57 partes / 5683 sprites (5635 + 24 triplo2 nuscas)")
wf = (MOB / ".github/workflows/build.yml").read_text()
ok("Mobile 0.264.0 (code 327)" in wf and "(esperado: 57)" in wf
   and "(esperado: 5683)" in wf and "Darkness 634 PNGs" in wf
   and "Batuta 627 PNGs" in wf and "Nuscas 582 PNGs" in wf,
   "workflow 0.264.0, 57 partes, 5683 sprites, Nuscas 582")
readme = (MOB / "README.md").read_text()
ok("0.263.0 LOCAL (TRIPLO 2 DO NUSCAS" in readme[:12000],
   "README entrada triplo2 nuscas 0.263.0")
# card de frente: asset 900x1200 + byte a byte no zip
card = pasta / "card_frente.png"
ok(card.exists() and Image.open(card).size == (900, 1200),
   "card nuscas frente 900x1200 nos assets")
rel_card = "sprites/nuscas/skin1/card_frente.png"
if rel_card in nomes_zip:
    z, _i = nomes_zip[rel_card]
    with zipfile.ZipFile(z) as zz:
        ok(zz.read(rel_card) == card.read_bytes(),
           "card byte a byte no zip " + z.name)
else:
    ok(False, "card fora dos zips")

print("FALHAS:", len(falhas))
for f in falhas:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
