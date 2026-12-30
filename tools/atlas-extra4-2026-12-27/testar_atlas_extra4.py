#!/usr/bin/env python3
"""Teste host atlas extra4 (nao e aparelho)."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

RAIZ = Path.home() / "workspace"
AQUI = Path(__file__).resolve().parent
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


m = json.loads((AQUI / "manifesto-3ds.json").read_text())
s = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text()
b = (AQUI / "backups/main-3ds-antes.c").read_text()

ok(m["total"] == 24, "24 poses")
ok([p["frame"] for p in m["poses"]] == list(range(458, 482)),
   "frames 458-481")
for p in m["poses"]:
    ok(f'#define {p["token"]} {p["frame"]}' in s, f'define {p["token"]}')
    ok(s.count(p["token"]) >= 2, f'token no clip {p["token"]}')
    ok((RAIZ / "jogo-luta-3ds/3ds/gfx" / p["arquivo"]).exists(),
       f'png 3ds {p["arquivo"]}')
eq = re.search(r"EXTRA_EQ\[176\]=\{([\d,]+)\}", s)
ok(eq and len(eq.group(1).split(",")) == 176, "EXTRA_EQ[176]")
ok("frame>481" in s and "pose>481" in s, "clamps 481")
ok("extraBatuta2" in s and "garantirExtra" in s, "sheet/garantir")
ok('VERSAO_JOGO "0.306.0"' in s, "versao 3ds 0.306.0")
for p in m["poses"]:
    def corpo(src):
        mm = re.search(r"static const ClipQuadro " + p["clip"] +
                       r"\[\d+\]=\{(.*?)\};", src, re.S)
        return re.sub(r"CQ\([A-Z_0-9]+,", "CQ(T,", mm.group(1))
    ok(corpo(b) == corpo(s), f'ticks/caixas intactos {p["clip"]}')
z = RAIZ / "jogo-luta-3ds/3ds/gfx.zip"
dados = z.read_bytes()
ok(hashlib.sha256(dados).hexdigest() == m["gfx_sha256"], "gfx sha")
with zipfile.ZipFile(z) as zz:
    ok(len(zz.namelist()) == m["gfx_entradas"], "gfx entradas")
    ok("gfx/extra_batuta2.t3s" in zz.namelist(), "t3s no zip")
    ok(zz.testzip() is None, "gfx testzip limpo")

print("FALHAS", len(falhas))
raise SystemExit(1 if falhas else 0)
