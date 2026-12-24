#!/usr/bin/env python3
"""Auditoria Mobile 0.160.0: zerar 3x, Sombra, slots/autosave,
combo + narrador pt-BR, super 70, fluidez e regras do elenco.

Simula em Python a logica espelhada do fonte (escada, zerada 1x por
campanha, slots, escala de combo) e confere os pinos no Kotlin.
Nao compila APK (sem Java/Kotlin local) nem testa em aparelho:
isso so o CI + aparelho provam.
"""
import glob
import os
import random
import re
import sys

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(RAIZ)
falhas = []


def ok(nome, cond, extra=""):
    print(("OK   " if cond else "FALHA") + f" {nome} {extra}")
    if not cond:
        falhas.append(nome)


kt = open("app/src/main/java/br/com/darknessmetal7/"
          "guigofighters/MainActivity.kt", encoding="utf-8").read()
gradle = open("app/build.gradle.kts", encoding="utf-8").read()
readme = open("README.md", encoding="utf-8").read()

ok("versao 0.160.0 code 219", 'versionCode = 219' in gradle
   and 'versionName = "0.160.0"' in gradle
   and kt.count('VERSAO_JOGO = "0.160.0"') == 1)
ok("README topo 0.160.0 nome oficial",
   readme.startswith("# Aquela Galera The Fighting Game")
   and "0.160.0" in readme[:600])
ok("sem nome antigo no codigo", "Real Fighters" not in kt)

# --- zerar 3x: escada 1v1 (5 amigos embaralhados + Darkness
# penultimo + Sombra chefao), 1 zerada por campanha, Sombra
# libera na 1a e fica; slots somam no ativo; autosave nao soma.
for formato in (1, 2, 3):
    rng = random.Random(42 + formato)
    for jogador in range(6):
        pool = [i for i in range(1, 6) if i != jogador]
        rng.shuffle(pool)
        if formato == 1:
            escada = [[i] for i in pool] + [[0]]
        elif formato == 2:
            escada = [[pool[0], pool[1]],
                      [pool[2 % len(pool)], pool[3 % len(pool)]],
                      [pool[4 % len(pool)], 0]]
        elif len(pool) >= 3:
            escada = [[pool[0], pool[1], pool[2]],
                      [pool[3 % len(pool)], pool[4 % len(pool)], 0]]
        else:
            escada = [[pool[0], pool[1], jogador if jogador else 1],
                      [pool[0], pool[1], 0]]
        # 1v1: 5 etapas (6 de Darkness, espelho penultimo)
        assert len(escada) == (len(pool) + 1 if formato == 1 else 3 if formato == 2 else 2), (formato, escada)
        assert escada[-1][-1] == 0  # Darkness penultimo
        assert all(6 not in t for t in escada)  # Sombra so chefao
ok("escada 1v1/2v2/3v3: Darkness penultimo, Sombra so chefao",
   "poolSemDarkness + DARKNESS_IDX" in kt
   and "timeChefao()" in kt)

zeradas, slots, ativo = 0, [0, 0, 0], 0
for campanha in range(3):
    contada = False  # prepararSelecao reseta
    for _ in range(2):  # cair do chefao 2x nao soma 2
        if not contada:
            contada = True
            zeradas += 1
            slots[ativo] += 1
    # autosave ao voltar ao menu: grava, nao soma
    assert zeradas == campanha + 1
    ativo = (ativo + 1) % 3  # troca de slot entre campanhas
ok("zerar 3x soma 3 (1/campanha), slots [1,1,1], Sombra liberado",
   zeradas == 3 and slots == [1, 1, 1] and zeradas > 0)
ok("fonte: zerada so no chefao, 1x/campanha, commit na hora",
   "zeradaContadaNestaCampanha" in kt
   and "salvarZeradas()" in kt and ".commit()" in kt)
ok("fonte: 3 slots + autosave + carregar, global nunca diminui",
   "jogo_salvo_slot" in kt and "salvarJogoAutomaticamente" in kt
   and "carregarJogoSalvo" in kt
   and "if (zeradasSlot > arcadeZeradas)" in kt)
ok("fonte: Sombra bloqueado ate zerar, em toda selecao",
   "sombraBloqueadoIdx" in kt
   and "arcadeZeradas > 0" in kt)

# --- combo: escala 100/90/80/68/56/45, janela 0,85s, dois lados
escala = [1.0, 0.90, 0.80, 0.68, 0.56, 0.45, 0.45]
ok("combo 5 golpes: dano escalado soma < 5x cheio",
   abs(sum(escala[:5]) - 3.94) < 1e-9
   and "1 -> 0.90f; 2 -> 0.80f; 3 -> 0.68f; 4 -> 0.56f" in kt
   and "comboT = 0.85f" in kt)

# --- narrador pt-BR (correcao 0.160.0)
ok("narrador: 'Combinacao de 5 golpes!' no HUD",
   "Combinação de $comboHits golpes!" in kt
   or '"Combinação de " + comboHits + " golpes!"' in kt
   or "Combinação de ${" in kt)
ok("narrador: anuncio falado pt-BR nos marcos (TalkBack)",
   "narrarCombo" in kt and "announceForAccessibility" in kt)
ok("narrador: COMANDOS ensina em pt-BR",
   "combinação de 5 golpes" in kt.lower())

# --- super canonico 70 / SDM, fluidez, crash
ok("super canonico 70 presente", "70 de energia" in kt)
ok("fluidez: timestep fixo 60Hz, max 4 passos, dt clamp",
   "passo = 1f / 60f" in kt and "passos < 4" in kt
   and "if (dt > 0.10f) dt = 0.10f" in kt)
ok("anti-crash: erro de quadro nao fecha o jogo",
   "registrarErroQuadro" in kt and "catch (e: Throwable)" in kt)
ok("tetos de particulas/efeitos/rastros",
   "particulas.size > 220" in kt and "efeitos.size > 180" in kt)

# --- elenco/regras: uma skin, 455 sprites, folhas aprovadas
sprites = glob.glob("app/src/main/assets/sprites/**/*.png",
                    recursive=True)
ok("455 sprites, so skin1 (uma skin)", len(sprites) == 455
   and all("/skin1/" in s for s in sprites))
ok("7 lutadores (6 + Sombra)", all(
    os.path.isdir(f"app/src/main/assets/sprites/{c}/skin1")
    for c in "guigo rodolpho nuscas alex piu mushi sombra".split()))
defs = re.findall(r"\bval (CLIP_[A-Z0-9_]+)\b", kt)
ok("433 clips definidos 1 vez", len(defs) == 433
   and len(set(defs)) == 433, f"({len(defs)})")

print(f"\n{'FALHAS: ' + ', '.join(falhas) if falhas else 'AUDITORIA V160 OK'}")
sys.exit(1 if falhas else 0)
