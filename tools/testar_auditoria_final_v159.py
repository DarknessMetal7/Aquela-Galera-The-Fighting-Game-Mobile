#!/usr/bin/env python3
"""Auditoria final local Mobile 0.160.0 (2026-12-20).

Confere o estado atual (nao pinos historicos): versao unica, Praca da
Roldao visivel + narrador do combo sem nome antigo visivel, 455 sprites (7x65) com zips
identicos aos assets, 433 clips definidos 1 vez, XML valido, pacote
SUBIDA-V160 com hashes batendo e workflow por ultimo.
Nao compila APK (sem Java/Kotlin local) nem testa em aparelho.
"""
import glob
import hashlib
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(RAIZ)
falhas = []


def ok(nome, cond, extra=""):
    print(("OK   " if cond else "FALHA") + f" {nome} {extra}")
    if not cond:
        falhas.append(nome)


gradle = open("app/build.gradle.kts", encoding="utf-8").read()
kt = open("app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt",
          encoding="utf-8").read()
readme = open("README.md", encoding="utf-8").read()
wf = open(".github/workflows/build.yml", encoding="utf-8").read()

ok("versao 0.160.0 code 219", 'versionCode = 219' in gradle
   and 'versionName = "0.160.0"' in gradle)
ok("VERSAO_JOGO unica 0.160.0", kt.count('VERSAO_JOGO = "0.160.0"') == 1)
ok("README topo 0.160.0 nome oficial",
   readme.startswith("# Aquela Galera The Fighting Game")
   and "0.160.0 (AUDITORIA + NARRADOR DO COMBO)" in readme[:400])
ok("workflow 0.160.0/218/455", "0.160.0" in wf and "455" in wf)
ok("sem Real Fighters no codigo", "Real Fighters" not in kt)
ok("sem Praca da Turma visivel (so comentario historico)",
   "Praça da Turma" not in kt and kt.count("Rold") >= 3)

total = 0
for c in "guigo rodolpho nuscas alex piu mushi sombra".split():
    z = zipfile.ZipFile(f"tools/sprites-{c}.zip")
    nomes = [n for n in z.namelist() if n.endswith(".png")]
    total += len(nomes)
    iguais = all(
        hashlib.sha256(z.read(n)).hexdigest()
        == hashlib.sha256(open("app/src/main/assets/" + n, "rb").read()).hexdigest()
        for n in nomes)
    ok(f"zip {c} 65 PNGs identicos aos assets",
       len(nomes) == 65 and z.testzip() is None and iguais)
ok("455 sprites no total", total == 455
   and len(glob.glob("app/src/main/assets/sprites/**/*.png", recursive=True)) == 455)
for f in ["app/src/main/assets/cenarios/bar.png",
          "app/src/main/assets/cenarios/terror.png",
          "app/src/main/assets/cenarios/treino.png",
          "app/src/main/assets/logo.png"]:
    ok(f"asset {f}", os.path.isfile(f) and os.path.getsize(f) > 0)

defs = re.findall(r"\bval (CLIP_[A-Z0-9_]+)\b", kt)
ok("433 clips definidos 1 vez", len(defs) == 433 and len(set(defs)) == 433,
   f"({len(defs)})")
usados = set(re.findall(r"\b(CLIP_[A-Z0-9_]+)\b", kt)) - {"CLIP_DASH_"}
ok("nenhum CLIP usado sem definicao", usados <= set(defs),
   str(sorted(usados - set(defs))[:5]))
ok("sem marcadores de conflito", "<<<<<<<" not in kt and ">>>>>>>" not in kt)
for f in glob.glob("app/src/main/**/*.xml", recursive=True):
    try:
        ET.parse(f)
        ok(f"XML valido {f}", True)
    except Exception as e:  # noqa: BLE001
        ok(f"XML valido {f}", False, str(e))

subida = open("tools/SUBIDA-V160.md", encoding="utf-8").read()
itens = re.findall(r"^\d+\. `([^`]+)` \((\d+) bytes, sha256 ([0-9a-f]{64})\)",
                   subida, re.M)
ok("SUBIDA-V160 lista 31 arquivos", len(itens) == 31, f"({len(itens)})")
ok("workflow por ultimo na subida",
   bool(itens) and itens[-1][0] == ".github/workflows/build.yml")
bate = all(os.path.isfile(f) and os.path.getsize(f) == int(n)
           and hashlib.sha256(open(f, "rb").read()).hexdigest() == h
           for f, n, h in itens)
ok("hashes/tamanhos da subida batem com o disco", bate)
ok("renders/tools soltos fora do pacote",
   not any(f.startswith("renders/") for f, _, _ in itens)
   and [f for f, _, _ in itens if f.startswith("tools/")]
   == [f"tools/sprites-{c}.zip"
       for c in "guigo rodolpho nuscas alex piu mushi sombra".split()])

print(f"\n{'FALHAS: ' + ', '.join(falhas) if falhas else 'AUDITORIA FINAL OK'}")
sys.exit(1 if falhas else 0)
