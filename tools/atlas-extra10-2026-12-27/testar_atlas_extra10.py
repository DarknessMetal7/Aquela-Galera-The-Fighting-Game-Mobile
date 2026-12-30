#!/usr/bin/env python3
"""Teste host atlas extra10 (nao e aparelho)."""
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


m3 = json.loads((AQUI / "manifesto-3ds.json").read_text())
s3 = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text()
b3 = (AQUI / "backups/main-3ds-antes.c").read_text()

ok(m3["total"] == 24, "24 poses")
ok([p["frame"] for p in m3["poses"]] == list(range(626, 650)),
   "frames 626-649")
for p in m3["poses"]:
    ok(f'#define {p["token"]} {p["frame"]}' in s3, f'define {p["token"]}')
    ok(s3.count(p["token"]) >= 2, f'token no clip {p["token"]}')
    ok((RAIZ / "jogo-luta-3ds/3ds/gfx" / p["arquivo"]).exists(),
       f'png 3ds {p["arquivo"]}')
eq = re.search(r"EXTRA_EQ\[344\]=\{([\d,]+)\}", s3)
ok(eq and len(eq.group(1).split(",")) == 344, "EXTRA_EQ[344]")
ok("frame>649" in s3 and "pose>649" in s3, "clamps 649")
ok("extraNuscas2" in s3 and "garantirExtra" in s3, "sheet/garantir")
ok('VERSAO_JOGO "0.324.0"' in s3, "versao 3ds 0.324.0")
for p in m3["poses"]:
    def corpo(src):
        m = re.search(r"static const ClipQuadro " + p["clip"] +
                      r"\[\d+\]=\{(.*?)\};", src, re.S)
        return re.sub(r"CQ\([A-Z_0-9]+,", "CQ(T,", m.group(1))
    ok(corpo(b3) == corpo(s3), f'ticks/caixas intactos {p["clip"]}')
z = RAIZ / "jogo-luta-3ds/3ds/gfx.zip"
dados = z.read_bytes()
ok(hashlib.sha256(dados).hexdigest() == m3["gfx_sha256"], "gfx sha")
with zipfile.ZipFile(z) as zz:
    ok(len(zz.namelist()) == m3["gfx_entradas"], "gfx entradas")
    ok("gfx/extra_nuscas2.t3s" in zz.namelist(), "t3s no zip")

print("FALHAS", len(falhas))
raise SystemExit(1 if falhas else 0)
