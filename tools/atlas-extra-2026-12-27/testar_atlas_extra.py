#!/usr/bin/env python3
"""Teste host do atlas extra 2026-12-27 (3DS + R36S)."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

RAIZ = Path.home() / "workspace"
AQUI = Path(__file__).resolve().parent
ok = []


def checa(nome, cond):
    ok.append((nome, bool(cond)))
    print(("ok  " if cond else "FALHA ") + nome)


man3 = json.loads((AQUI / "manifesto-3ds.json").read_text())
manr = json.loads((AQUI / "manifesto-r36s.json").read_text())
src3 = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text()
srcr = (RAIZ / "r36s-ports/aquela-galera/src/main.c").read_text()
gfx = RAIZ / "jogo-luta-3ds/3ds/gfx"

checa("3ds total 64 (5+28+31)", man3["total"] == 64)
for grupo, n in (("darkness", 5), ("batuta", 28), ("sombra", 31)):
    poses = [r for r in man3["poses"] if r["grupo"] == grupo]
    t3s = (gfx / f"extra_{grupo}.t3s").read_text().splitlines()
    checa(f"3ds {grupo} {n} poses + .t3s rgba5551",
          len(poses) == n and t3s[0].startswith("--atlas -f rgba5551")
          and len(t3s) == n + 1
          and all((gfx / r["arquivo"]).exists() for r in poses))
checa("3ds frames 306-369 unicos",
      sorted(r["frame"] for r in man3["poses"]) == list(range(306, 370)))
checa("3ds tokens FR_X nos clips (64)",
      len(re.findall(r"CQ\(FR_X[DBS]_\d+,", src3)) == 64)
checa("3ds garantirExtra gate solo (var/meio)",
      src3.count("garantirExtra(0);") >= 5
      and src3.count("garantirExtra(1);") >= 2
      and "if(quer&&atlasResidente[0]" in src3
      and "if(quer&&sombra&&!extraSombra)" in src3)
checa("3ds fallback equivalente + Sombra extra",
      "EXTRA_EQ[64]" in src3 and "if(pose>=339)return pose;" in src3
      and "sheetS=extraSombra" in src3)
checa("3ds versao 0.292.0", '#define VERSAO_JOGO "0.292.0"' in src3)
# ticks/caixas intactos: CQ args (sem token) iguais ao backup
antes = (AQUI / "backups/main-3ds-antes.c").read_text()
args = lambda s: re.findall(r"CQ\([A-Z_0-9]+,([^)]*)\)", s)
checa("3ds ticks/transform/caixas CQ intactos vs backup",
      args(antes) == args(src3))
# gfx.zip integro e pinos remontar_gfx
dados = (RAIZ / "jogo-luta-3ds/3ds/gfx.zip").read_bytes()
with zipfile.ZipFile(RAIZ / "jogo-luta-3ds/3ds/gfx.zip") as z:
    nomes = z.namelist()
rem = (RAIZ / "jogo-luta-3ds/3ds/tools/remontar_gfx.py").read_text()
checa("3ds gfx.zip entradas/sha = manifesto = pinos",
      len(nomes) == man3["gfx_entradas"] == 2029
      and hashlib.sha256(dados).hexdigest() == man3["gfx_sha256"]
      and man3["gfx_sha256"] in rem
      and f"ENTRADAS_ESPERADAS = {len(nomes)}" in rem)
partes = ((RAIZ / "jogo-luta-3ds/3ds/tools/gfx.zip.parte1").read_bytes()
          + (RAIZ / "jogo-luta-3ds/3ds/tools/gfx.zip.parte2").read_bytes())
checa("3ds gfx.zip partes remontam o zip", partes == dados)

checa("r36s total 12 Darkness", manr["total"] == 12)
dest = RAIZ / "r36s-ports/aquela-galera/gamedata/sprites/guigo/skin1"
checa("r36s PNGs extra_r_* existem",
      all((dest / r["arquivo"]).exists() for r in manr["poses"]))
checa("r36s NPOSE 198 + tokens POSE_XR nos clips (12)",
      "#define NPOSE 198" in srcr
      and len(re.findall(r"\{POSE_XR_[A-Z_0-9]+\s*,", srcr)) == 12)
checa("r36s poseSemArquivo so-Darkness + TEX_MAX 378",
      srcr.count("case POSE_XR_") == 12 and "#define TEX_MAX 378" in srcr)
checa("r36s versao 2.193.0", '#define VERSAO "2.193.0"' in srcr)
antesr = (AQUI / "backups/main-r36s-antes.c").read_text()
quadros = lambda s: re.findall(
    r"\{(?:POSE_[A-Z_0-9]+)\s*,( [^}]*)\}", s)
checa("r36s transform dos quadros intacto vs backup",
      quadros(antesr) == quadros(srcr))

falhas = [n for n, v in ok if not v]
print("testar_atlas_extra:", "OK" if not falhas else f"FALHAS {falhas}")
raise SystemExit(1 if falhas else 0)
