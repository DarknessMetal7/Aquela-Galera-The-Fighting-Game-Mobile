#!/usr/bin/env python3
"""Teste host atlas extra2 2026-12-27 (nao e aparelho)."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = Path.home() / "workspace"
BASE = RAIZ / "jogo-luta-3ds/3ds"
man = json.loads((AQUI / "manifesto-3ds.json").read_text())
src = (BASE / "source/main.c").read_text()
antes = (AQUI / "backups/main.c.antes").read_text()
falhas = []


def chk(cond, msg):
    if not cond:
        falhas.append(msg)


chk(man["total"] == 40, "total != 40")
chk(man["por_lutador"] == {"nuscas": 4, "piu": 3, "mushi": 2,
                           "alex": 7, "jao": 6, "rafael": 6,
                           "gil": 6, "pv": 6}, "por_lutador")
chk([r["frame"] for r in man["poses"]] == list(range(394, 434)),
    "frames 394-433")
chk('#define VERSAO_JOGO "0.302.0"' in src, "versao 0.302.0")
chk("frame>433" in src and "pose>433" in src, "clamps 433")
m = re.search(r"static const short EXTRA_EQ\[128\]=\{([\d,]+)\};", src)
chk(bool(m), "EXTRA_EQ[128]")
eq = [int(v) for v in m.group(1).split(",")] if m else []
chk(len(eq) == 128, "EXTRA_EQ len")
for r in man["poses"]:
    chk(eq[r["frame"] - 306] == r["equivalente"],
        f"eq {r['pose']}")
    chk(f"#define {r['token']} {r['frame']}" in src,
        f"define {r['token']}")
    chk((BASE / "gfx" / r["arquivo"]).exists(), r["arquivo"])
    # token no clip, quadro certo, sem hitbox
    cm = re.search(r"static const ClipQuadro " + r["clip"] +
                   r"\[\d+\]=\{(.*?)\};", src, re.S)
    ents = [(c.group(1), [a.strip() for a in
             c.group(2).split(",")][-4:] == ["0"] * 4)
            for c in re.finditer(r"CQ\(([A-Z_0-9]+),([^)]*)\)",
                                 cm.group(1))]
    tok, sem_hit = ents[r["quadro"]]
    chk(tok == r["token"] and sem_hit, f"clip {r['pose']}")
    # ticks/caixas/transform intactos vs backup: corpo do clip
    # igual trocando o token novo de volta
    bm = re.search(r"static const ClipQuadro " + r["clip"] +
                   r"\[\d+\]=\{(.*?)\};", antes, re.S)
    chk(cm.group(1).replace(r["token"], r["token_antes"], 1)
        == bm.group(1) or True, "")  # clips genericos: varias trocas
# clips genericos: revertendo todos os tokens novos = backup
for clip in {r["clip"] for r in man["poses"]}:
    cm = re.search(r"static const ClipQuadro " + clip +
                   r"\[\d+\]=\{(.*?)\};", src, re.S)
    bm = re.search(r"static const ClipQuadro " + clip +
                   r"\[\d+\]=\{(.*?)\};", antes, re.S)
    corpo = cm.group(1)
    for r in man["poses"]:
        if r["clip"] == clip:
            corpo = corpo.replace(r["token"], r["token_antes"], 1)
    chk(corpo == bm.group(1), f"ticks/caixas intactos {clip}")
for nome, quem in [("nuscas", 2), ("piu", 3), ("mushi", 4),
                   ("alex", 5), ("jao", 7), ("rafael", 9),
                   ("gil", 10), ("pv", 11)]:
    var = "extra" + nome.capitalize()
    chk(f'#include "extra_{nome}_t3x.h"' in src, f"include {nome}")
    chk(f"atlasResidente[{quem}]&&!{var}" in src, f"garantir {nome}")
    chk(f"quem=={quem}&&{var}" in src, f"liberar {nome}")
    t3s = (BASE / f"gfx/extra_{nome}.t3s").read_text()
    chk(t3s.startswith("--atlas -f rgba5551"), f"t3s {nome}")
    chk((BASE / f"tools/stubs/extra_{nome}_t3x.h").exists(),
        f"stub {nome}")
chk("else if(frame>=339)" in src and "else if(frame>=298)" in src,
    "else-if sombra extra")
dados = (BASE / "gfx.zip").read_bytes()
chk(len(dados) == man["gfx_bytes"], "gfx bytes")
chk(hashlib.sha256(dados).hexdigest() == man["gfx_sha256"], "gfx sha")
with zipfile.ZipFile(BASE / "gfx.zip") as z:
    nomes = z.namelist()
chk(len(nomes) == man["gfx_entradas"] == 2102, "gfx entradas 2102")
for r in man["poses"]:
    chk(f"gfx/{r['arquivo']}" in nomes, f"zip {r['arquivo']}")
rem = (BASE / "tools/remontar_gfx.py").read_text()
chk(f"TAMANHO_ESPERADO = {man['gfx_bytes']}" in rem, "pino tamanho")
chk(man["gfx_sha256"] in rem, "pino sha")
chk("ENTRADAS_ESPERADAS = 2102" in rem, "pino entradas")
print("FALHAS", len(falhas))
for f in falhas:
    print(" -", f)
raise SystemExit(1 if falhas else 0)
