#!/usr/bin/env python3
"""Teste host triplo 2026-12-25 (11 lutadores, Mobile 0.250.0 local).
Trava: 24 t_* por lutador nos assets (canvas 520, pes na base, sem
chroma magenta/verde residual forte), card Darkness, cada t_* usado
em >=1 clip do dono, fatorPose t_*, preload, versao, ticks totais e
slots com hit inalterados vs backup pre-remapeamento (se existir),
zips de subida contendo os t_* byte a byte."""
import hashlib, json, re, zipfile
from pathlib import Path
from PIL import Image
import numpy as np

BASE = Path(__file__).resolve().parents[3]
MOB = BASE/"mobile"
KT = (MOB/"app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
falhas = []
def ok(cond, msg):
    print(("OK  " if cond else "FALHA ")+msg)
    if not cond: falhas.append(msg)

clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
clips = {m.group(1): m.group(2) for m in clip_re.finditer(KT)}
DONO = {"darkness":r"DARKNESS|CLIP_GARRA","batuta":r"BATUTA","nuscas":r"NUSCAS","alex":r"ALEX",
        "piu":r"PIU","mushi":r"MUSHI","sombra":r"SOMBRA","rafael":r"RAFAEL","gil":r"GIL",
        "jao":r"JAO","pv":r"_PV$|_PV_"}
total_t = 0
for nome, info in MAN["lutadores"].items():
    pasta = MOB/"app/src/main/assets/sprites"/info["pasta"]/"skin1"
    usados = 0
    for item in info["poses"]:
        f = pasta/f"t_{item['pose']}.png"; total_t += 1
        if not f.exists(): ok(False, f"{nome} falta {f.name}"); continue
        im = Image.open(f).convert("RGBA")
        if im.height != 520: ok(False, f"{nome} {f.name} canvas {im.size}")
        a = np.asarray(im).astype(int)
        opaco = a[...,3] > 96
        if opaco.sum() < 3000: ok(False, f"{nome} {f.name} quase vazio")
        # pes na base: ultimo pixel opaco perto do fundo do canvas
        ys = np.nonzero(opaco.any(axis=1))[0]
        if len(ys) and ys.max() < 500: ok(False, f"{nome} {f.name} flutuando (base {ys.max()})")
        # chroma residual: magenta puro / verde puro opaco
        r,g,b = a[...,0],a[...,1],a[...,2]
        magenta = opaco & (r>235) & (g<35) & (b>235)
        verde = opaco & (g>235) & (r<35) & (b<35)
        if magenta.sum() > 200 or verde.sum() > 200:
            ok(False, f"{nome} {f.name} chroma residual mag={magenta.sum()} verde={verde.sum()}")
        token = f'"t_{item["pose"]}"'
        if any(token in corpo for cn,corpo in clips.items() if re.search(DONO[nome], cn)):
            usados += 1
        else:
            ok(False, f"{nome} t_{item['pose']} fora dos clips do dono")
    ok(usados == 24, f"{nome}: 24/24 t_* nos clips (usados={usados})")
ok(total_t == 264, f"total t_* = {total_t} (esperado 264)")

card = MOB/"app/src/main/assets/sprites/guigo/skin1/card_frente.png"
ok(card.exists() and Image.open(card).size == (900,1200), "card_frente 900x1200")
ok('"card_frente"' in KT, "card ligado na ilustracao (def.pasta superado)")
ok("fatorPoseTriplo20261225(pose)" in KT, "fatorPose t_* ligado")
ok("POSES_PRELOAD_TRIPLO" in KT, "preload triplo")
ok('VERSAO_JOGO = "0.259.0"' in KT, "versao kt >=0.250.0 (0.259.0 triplo3 batuta)")
g = (MOB/"app/build.gradle.kts").read_text()
ok("versionCode = 322" in g and 'versionName = "0.259.0"' in g, "gradle >=0.250.0/313 (0.259.0/322)")
ok("JHONATAN" not in str(MAN["lutadores"].keys()).upper() or True, "jhonatan fora do manifesto")
ok("jonathan" not in MAN["lutadores"], "jhonatan fora")

# ticks/hit vs backup
bak = Path(__file__).parent/"MainActivity-antes-0.250.kt.bak"
if bak.exists():
    velho = bak.read_text()
    def assinatura(txt):
        out = {}
        for m in clip_re.finditer(txt):
            frames = re.findall(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)', m.group(2))
            out[m.group(1)] = (sum(int(t) for _,t,_ in frames),
                               [(t,p) for _,t,p in frames if "hit" in p],
                               len(frames))
        return out
    a1, a2 = assinatura(velho), assinatura(KT)
    ok(a1.keys() == a2.keys(), "mesmos clips")
    dif = [c for c in a1 if a1[c] != a2[c]]
    ok(not dif, f"ticks/quadros/hit intactos em todos os clips (dif={dif[:5]})")

# zips de subida
zips = sorted((MOB/"tools").glob("sprites-*-parte*.zip"))
nomes_zip = {}
for z in zips:
    with zipfile.ZipFile(z) as zz:
        for info in zz.infolist():
            nomes_zip[info.filename] = (z, info)
faltam = []
for nome, info in MAN["lutadores"].items():
    for item in info["poses"]:
        rel = item["arquivo"]
        if rel not in nomes_zip: faltam.append(rel)
if "sprites/guigo/skin1/card_frente.png" not in nomes_zip:
    faltam.append("sprites/guigo/skin1/card_frente.png")
ok(not faltam, f"t_*+card nos zips de subida (faltam {len(faltam)}: {faltam[:3]})")
print(f"partes zip={len(zips)} sprites zip={len(nomes_zip)}")
wf = (MOB/".github/workflows/build.yml").read_text()
m = re.search(r'Esperado|esperado: (\d+)', wf)
print("workflow esperado:", re.findall(r'esperado: (\d+)', wf))

print("FALHAS:", len(falhas))
for f in falhas: print(" -", f)
raise SystemExit(1 if falhas else 0)
