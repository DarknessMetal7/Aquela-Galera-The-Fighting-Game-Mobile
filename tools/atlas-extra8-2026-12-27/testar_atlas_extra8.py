#!/usr/bin/env python3
"""Teste host atlas extra8 (nao e aparelho)."""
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
mr = json.loads((AQUI / "manifesto-r36s.json").read_text())
s3 = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text()
sr = (RAIZ / "r36s-ports/aquela-galera/src/main.c").read_text()
b3 = (AQUI / "backups/main-3ds-antes.c").read_text()
br = (AQUI / "backups/main-r36s-antes.c").read_text()

ok(m3["total"] == 24 and mr["total"] == 24, "24+24 poses")
ok([p["frame"] for p in m3["poses"]] == list(range(578, 602)),
   "frames 578-601")
for p in m3["poses"]:
    ok(f'#define {p["token"]} {p["frame"]}' in s3, f'define {p["token"]}')
    ok(s3.count(p["token"]) >= 2, f'token no clip {p["token"]}')
    ok((RAIZ / "jogo-luta-3ds/3ds/gfx" / p["arquivo"]).exists(),
       f'png 3ds {p["arquivo"]}')
eq = re.search(r"EXTRA_EQ\[296\]=\{([\d,]+)\}", s3)
ok(eq and len(eq.group(1).split(",")) == 296, "EXTRA_EQ[296]")
ok("frame>601" in s3 and "pose>601" in s3, "clamps 601")
ok("extraDarkness3" in s3 and "garantirExtra" in s3, "sheet/garantir")
ok('VERSAO_JOGO "0.320.0"' in s3, "versao 3ds 0.320.0")
# ticks/caixas: clips tocados so mudam o token
for p in m3["poses"]:
    for src, nome in ((b3, "antes"), (s3, "depois")):
        pass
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
    ok("gfx/extra_darkness3.t3s" in zz.namelist(), "t3s no zip")

ok("#define NPOSE 246" in sr and "#define TEX_MAX 426" in sr,
   "NPOSE 246 TEX_MAX 426")
ok('VERSAO "2.216.0"' in sr, "versao r36s 2.216.0")
for p in mr["poses"]:
    ok(sr.count(p["token"]) >= 3, f'token r36s {p["token"]}')
    ok((RAIZ / "r36s-ports/aquela-galera/gamedata/sprites/guigo/skin1"
        / p["arquivo"]).exists(), f'png r36s {p["arquivo"]}')
    def corpo_r(src):
        m = re.search(r"static const QuadroClip " + p["clip"] +
                      r"\[[^\]]+\]\s*=\s*\{(.*?)\};", src, re.S)
        return re.sub(r"\{POSE_[A-Z_0-9]+\s*,", "{T,", m.group(1))
    ok(corpo_r(br) == corpo_r(sr), f'ticks r36s intactos {p["clip"]}')
for pat in (r"NPOSE!=222", r"TEX_MAX!=402", r"2\.215\.0"):
    ok(not re.search(pat, sr), f"sem pino velho {pat}")

print("FALHAS", len(falhas))
raise SystemExit(1 if falhas else 0)
