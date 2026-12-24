#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Testes 0.30.5: boca original nitida restaurada (430
sprites), Alex paleto mafia, tempo infinito nas Opcoes +
treino automatico, HUD retrato Opcao A integro.

Sem compilador Kotlin local: confere bytes dos sprites,
integridade do sprites.zip e as regras no codigo-fonte.
Build verde + teste no Redmi confirmam o resto."""
import importlib.util
import io
import os
import zipfile

import numpy as np
from PIL import Image

RAIZ = os.path.join(os.path.dirname(__file__), "..")
ASSETS = os.path.join(RAIZ, "app/src/main/assets")
falhas = []


def confere(nome, condicao, detalhe=""):
    print(("OK  " if condicao else "FALHA ") + nome +
          (f" ({detalhe})" if detalhe else ""))
    if not condicao:
        falhas.append(nome)


def ler(caminho):
    with open(caminho, encoding="utf-8") as f:
        return f.read()


# 1) Boca original: 430 restaurados; fora o Alex (paleto),
#    byte a byte iguais ao backup das expressoes.
with zipfile.ZipFile(os.path.join(
        RAIZ, "tools/sprites-antes-expressoes.zip")) as z:
    nomes = z.namelist()
    confere("backup expressoes tem 430 PNGs", len(nomes) == 430,
            str(len(nomes)))
    iguais = diferentes = 0
    for nome in nomes:
        if "/alex/" in nome:
            continue
        with open(os.path.join(ASSETS, nome), "rb") as f:
            if f.read() == z.read(nome):
                iguais += 1
            else:
                diferentes += 1
    confere("Piu/Mushi/Batuta byte-identicos ao original",
            diferentes == 0, f"{iguais} iguais")

# 2) Alex: so o torso mudou em relacao ao antes-paleto
#    (rosto/barba/bandana/jeans/pose intactos).
spec = importlib.util.spec_from_file_location(
    "paleto", os.path.join(os.path.dirname(__file__),
                           "corrigir_alex_paleto_mafia.py"))
paleto = importlib.util.module_from_spec(spec)
spec.loader.exec_module(paleto)
with zipfile.ZipFile(os.path.join(
        RAIZ, "tools/sprites-alex-antes-paleto-mafia.zip")) as z:
    confere("backup antes-paleto tem 150 PNGs",
            len(z.namelist()) == 150, str(len(z.namelist())))
    mascaras = {}
    for nome in z.namelist():
        if "/skin1/" in nome:
            im = np.array(Image.open(io.BytesIO(z.read(nome)))
                          .convert("RGBA")).astype(float)
            mascaras[os.path.basename(nome)] = \
                paleto.mascara_torso(im)
    fora_diferentes = 0
    dentro_mudou = 0
    for nome in z.namelist():
        antes = np.array(Image.open(io.BytesIO(z.read(nome)))
                         .convert("RGBA")).astype(int)
        depois = np.array(Image.open(os.path.join(ASSETS, nome))
                          .convert("RGBA")).astype(int)
        mask = mascaras[os.path.basename(nome)]
        dif = (np.abs(antes - depois).max(axis=2) > 0) & \
            (antes[:, :, 3] > 10)
        fora_diferentes += int((dif & ~mask).sum())
        dentro_mudou += int((dif & mask).sum())
    confere("Alex: nenhum pixel fora do torso mudou",
            fora_diferentes == 0, f"{fora_diferentes} px")
    confere("Alex: torso repintado de verdade",
            dentro_mudou > 500000, f"{dentro_mudou} px")

# Camisa branca + gravata escura presentes no idle/taunt2
for pose in ("idle", "taunt2", "soco"):
    im = np.array(Image.open(os.path.join(
        ASSETS, f"sprites/alex/skin1/{pose}.png"))
        .convert("RGBA")).astype(int)
    branco = int(((im[:, :, 0] > 225) & (im[:, :, 1] > 220) &
                  (im[:, :, 3] > 200)).sum())
    gravata = int(((im[:, :, 0] > 40) & (im[:, :, 0] < 110) &
                   (im[:, :, 1] < 45) & (im[:, :, 2] < 60) &
                   (im[:, :, 3] > 200)).sum())
    confere(f"Alex {pose}: camisa branca + gravata",
            branco > 150 and gravata > 150,
            f"branco {branco} gravata {gravata}")

# 3) sprites.zip integro, 900 PNGs iguais aos assets
with zipfile.ZipFile(os.path.join(RAIZ,
                                  "tools/sprites.zip")) as z:
    confere("sprites.zip integro (testzip)",
            z.testzip() is None)
    confere("sprites.zip tem 900 PNGs",
            len(z.namelist()) == 900, str(len(z.namelist())))
    dif_zip = 0
    for nome in z.namelist():
        with open(os.path.join(ASSETS, nome), "rb") as f:
            if f.read() != z.read(nome):
                dif_zip += 1
    confere("sprites.zip igual aos assets", dif_zip == 0)

# 4) Codigo: tempo infinito, treino automatico, HUD, versao
kt = ler(os.path.join(
    RAIZ, "app/src/main/java/br/com/darknessmetal7/"
          "guigofighters/MainActivity.kt"))
confere("sentinela TEMPO_INFINITO = 999",
        "const val TEMPO_INFINITO = 999" in kt)
confere("ciclo 30->60->99->infinito",
        "30 -> 60; 60 -> 99" in kt and
        "99 -> TEMPO_INFINITO" in kt)
confere("Opcoes exibem Infinito",
        'tempoRound >= TEMPO_INFINITO' in kt and
        '"Infinito"' in kt)
confere("timer nao decrementa no infinito",
        "if (fase == 1 && !tempoInfinito())" in kt)
confere("treino infinito automatico (helper)",
        "modo == Modo.TREINO || roundTempoInfinito" in kt)
confere("sem opcao de tempo dentro do treino",
        "opcoesDeLuta &&\n                            modo == Modo.TREINO" in kt
        or "opcoesDeLuta && modo == Modo.TREINO" in kt)
confere("HUD mostra infinito sem contagem",
        'if (tempoInfinito()) "∞"' in kt)
confere("bonus de tempo limitado a 99",
        "min(timer, 99f)" in kt)
confere("PvP aceita 999 no START",
        ".coerceIn(10, TEMPO_INFINITO)" in kt)
confere("skin principal Paleto Mafia",
        '"Paletó Máfia"' in kt and "Camiseta Comum" not in kt)
confere("sem overlay de expressao por codigo",
        "desenharExpressao" not in kt and
        "BOCA ORIGINAL NITIDA" in kt)
confere("HUD retrato Opcao A integro",
        "RectF(24f, 62f, 104f, 142f)" in kt and
        "RectF(856f, 62f, 936f, 142f)" in kt)
confere("versao exibida 0.30.5",
        kt.count("0.30.5") >= 4 and
        '"versão 0.30.4"' not in kt)
gradle = ler(os.path.join(RAIZ, "app/build.gradle.kts"))
confere("gradle 0.30.5 / versionCode 84",
        'versionName = "0.30.5"' in gradle and
        "versionCode = 84" in gradle)

# 5) Trava da ferramenta de expressoes
expr = ler(os.path.join(RAIZ, "tools/corrigir_expressoes.py"))
confere("corrigir_expressoes com trava de aprovacao",
        "--guigo-aprovou-zoom" in expr and
        "NAO REAPLICAR" in expr)

# 6) Renders novos 170-174 em 960x540
for nome in ("170-boca-original-nitida-zoom.png",
             "171-alex-paleto-mafia-zoom.png",
             "172-opcoes-tempo-infinito.png",
             "173-luta-hud-a-timer-infinito.png",
             "174-treino-sem-contagem.png"):
    caminho = os.path.join(RAIZ, "renders", nome)
    ok = os.path.exists(caminho) and \
        Image.open(caminho).size == (960, 540)
    confere(f"render {nome}", ok)

print()
if falhas:
    print(f"{len(falhas)} FALHA(S): {falhas}")
    raise SystemExit(1)
print("TODOS OS TESTES 0.30.5 PASSANDO")
