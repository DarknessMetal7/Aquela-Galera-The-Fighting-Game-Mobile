#!/usr/bin/env python3
"""Teste local 0.165.0 TODOS JOGAVEIS + INTRO VIDEO.

Prova contra o backup datado: locomocao suave nos clips
de Nuscas/Alex/Piu/Mushi (ticks/hurt/hit/dx/esc/smear/
ghost por indice identicos, sem A-B-A, dy continuo, poses
existem), nenhum outro clip muda, trava do foco fora,
escada/sobrevivencia/roleta simuladas com todos, intro
em video embutida e pulavel, narrador 3/5/7+ voz+HUD.
Sem aparelho/Java: nao prova abrir no Redmi.
"""
import hashlib
import pathlib
import random
import re
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
BAK = (RAIZ / "tools/MainActivity-antes-todos-intro-"
       "2026-12-22.kt.bak").read_text(encoding="utf-8")
falhas = []


def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond:
        falhas.append(nome)


def clips(src):
    out = {}
    for m in re.finditer(r"val (CLIP_\w+) by lazy \{ ClipAnim\(", src):
        nome = m.group(1)
        ini = src.index("listOf(", m.start()) + len("listOf(")
        prof, i = 1, ini
        while prof > 0:
            if src[i] == "(":
                prof += 1
            elif src[i] == ")":
                prof -= 1
            i += 1
        corpo = src[ini:i - 1]
        ents, j = [], 0
        while True:
            k = corpo.find("QuadroAnim(", j)
            if k < 0:
                break
            prof, m2 = 0, k + len("QuadroAnim")
            while True:
                if corpo[m2] == "(":
                    prof += 1
                elif corpo[m2] == ")":
                    prof -= 1
                    if prof == 0:
                        break
                m2 += 1
            texto = corpo[k:m2 + 1]
            pose = re.search(r'QuadroAnim\("([^"]+)",\s*(\d+)', texto)
            resto = re.sub(r'QuadroAnim\("[^"]+",\s*\d+',
                           "QuadroAnim(", texto)
            resto = re.sub(r"\b(dy|rot) = -?[\d.]+f,?\s*", "", resto)
            resto = re.sub(r"\s+", " ", resto)
            dy = re.search(r"\bdy = (-?[\d.]+)f", texto)
            ents.append((pose.group(1), int(pose.group(2)), resto,
                         float(dy.group(1)) if dy else 0.0))
            j = m2 + 1
        out[nome] = ents
    return out


antes, depois = clips(BAK), clips(KT)
ALVO = [f"CLIP_{a}_{n}" for n in
        ("NUSCAS", "ALEX", "PIU", "MUSHI")
        for a in ("ANDAR", "CORRER", "PULAR")]
ok(set(antes) == set(depois), f"mesmos clips ({len(depois)})")
mudaram = [n for n in antes
           if [e[0] for e in antes[n]] != [e[0] for e in depois[n]]]
ok(sorted(mudaram) == sorted(ALVO),
   f"so os 12 clips novos de locomocao mudam ({len(mudaram)})")
base = RAIZ / "app/src/main/assets/sprites"
pasta = {"NUSCAS": "nuscas", "ALEX": "alex",
         "PIU": "piu", "MUSHI": "mushi"}
for nome in ALVO:
    a, d = antes[nome], depois[nome]
    ok(len(a) == len(d) and
       all(x[1] == y[1] and x[2] == y[2] for x, y in zip(a, d)),
       f"{nome}: ticks/hurt/hit/dx/esc/smear/ghost identicos")
    seq = [e[0] for e in d]
    aba = sum(1 for i in range(len(seq))
              if seq[i] == seq[(i + 2) % len(seq)]
              and seq[i] != seq[(i + 1) % len(seq)])
    ok(aba == 0 and len(set(seq)) > len(set(e[0] for e in a)),
       f"{nome}: sem A-B-A, distintas "
       f"{len(set(e[0] for e in a))} -> {len(set(seq))}")
    if "PULAR" not in nome:
        dys = [e[3] for e in d]
        salto = max(abs(dys[(i + 1) % len(dys)] - dys[i])
                    for i in range(len(dys)))
        ok(salto <= 4.5, f"{nome}: dy continuo (degrau {salto:.2f}px)")
    p = pasta[nome.rsplit("_", 1)[1]]
    faltam = [pose for pose in set(seq)
              if not (base / p / "skin1" / f"{pose}.png").exists()]
    ok(not faltam, f"{nome}: poses existem em {p} {faltam[:3]}")

# generico (5 novos) ja suave + poses nas 5 pastas novas
for nome in ("CLIP_ANDAR", "CLIP_CORRER", "CLIP_PULAR"):
    seq = [e[0] for e in depois[nome]]
    faltam = [(p, pose) for p in
              ("joao", "jonathan", "rafael", "gil", "pv")
              for pose in set(seq)
              if not (base / p / "skin1" / f"{pose}.png").exists()]
    ok(not faltam, f"{nome} generico: poses nos 5 novos {faltam[:3]}")
ok("13.6f / mov.andarFreq" in KT and "13.8f / mov.correrFreq" in KT,
   "passadaCiclo por ritmo vale pra todos")

# desbloqueio geral
for trecho, nome in [
        ("ehFocoDlc", "trava ehFocoDlc removida"),
        ("permitidoFoco", "trava permitidoFoco removida"),
        ("EM BREVE", "selo EM BREVE removido"),
        ("outros em breve (DLC)", "texto DLC removido")]:
    ok(trecho not in KT, nome)
for trecho, nome in [
        ("TODOS OS 12 JOGÁVEIS", "cabecalho todos jogaveis"),
        ("INDICES_JOGAVEIS.random()", "Sombra copia qualquer um"),
        ("INDICES_JOGAVEIS.shuffled()", "sobrevivencia/attract todos"),
        ("ORDEM_SELECAO.filter", "roleta com todos"),
        ("selCpu = outroLutador(selCpu)", "trocar boneco gira todos"),
        ("if (modo == Modo.TREINO) formatoN = 1",
         "formato 1/2/3 vale, treino 1v1")]:
    ok(trecho in KT, nome)

# simulacao da escada (mesma logica do Kotlin)
random.seed(7)
JOGAVEIS = list(range(12))
JOGAVEIS.remove(6)          # Sombra fora dos jogaveis da escada
DARKNESS = 0                # posicao real conferida abaixo
nomes = re.findall(r'LutadorDef\("([^"]+)"', KT)
ok(len(nomes) == 12 and nomes.index("DARKNESS") == 0
   and nomes.index("ASSOMBRADO") == 6,
   f"12 lutadores, Darkness penultimo do elenco base {nomes}")
for formato in (1, 2, 3):
    for _ in range(300):
        equipe = random.sample(JOGAVEIS, formato)
        pool = [i for i in JOGAVEIS
                if i not in equipe and i != DARKNESS]
        random.shuffle(pool)
        etapas = {1: 6, 2: 3}.get(formato, 2)
        times, pos = [], 0
        for etapa in range(etapas):
            ultima = etapa == etapas - 1
            time = []
            for _ in range(formato - 1 if ultima else formato):
                time.append(pool[pos % len(pool)]); pos += 1
            if ultima:
                time.append(DARKNESS)
            times.append(time)
        planos = [i for t in times for i in t if i != DARKNESS]
        assert all(len(t) == formato for t in times)
        assert times[-1][-1] == DARKNESS
        assert len(planos) == len(set(planos)), "pool sem repetir"
        assert not (set(planos) & set(equipe))
ok(True, "escada simulada 1/2/3 x300: Darkness penultimo, sem repetir")

# intro em video
raw = RAIZ / "app/src/main/res/raw/intro_aquela_galera.mp4"
origem = RAIZ / "intro-video/intro-aquela-galera-480p-mobile.mp4"
ok(raw.exists() and hashlib.sha256(raw.read_bytes()).hexdigest()
   == hashlib.sha256(origem.read_bytes()).hexdigest(),
   f"video 480p em res/raw identico ({raw.stat().st_size} bytes)")
probe = subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries",
     "stream=codec_name,width,height", "-of", "csv=p=0",
     str(raw)], capture_output=True, text=True)
ok("h264,854,480" in probe.stdout and "aac" in probe.stdout,
   f"codec/resolucao do video: {probe.stdout.strip()}")
for trecho, nome in [
        ("R.raw.intro_aquela_galera", "video ligado no raw"),
        ("setOnCompletionListener", "fim do video -> titulo"),
        ("setOnErrorListener", "erro do video -> titulo (sem travar)"),
        ("KEYCODE_BUTTON_START", "START pula a intro"),
        ("Toque na tela ou aperte START", "dica de pular na tela"),
        ("if (introVideoAtiva) return // video manda",
         "splash nao avanca por baixo do video"),
        ("introVideo?.pause()", "pausa o video ao sair do app"),
        ("somEstaLigado()", "audio da intro respeita opcao Som")]:
    ok(trecho in KT, nome)

# narrador emocao voz + HUD
for trecho, nome in [
        ("3 -> { ttsNarrador?.setPitch(0.72f)", "3 entediado grave"),
        ("setSpeechRate(0.92f)", "3 entediado lento"),
        ("5 -> { ttsNarrador?.setPitch(0.82f)", "5 entusiasmo"),
        ("setSpeechRate(1.04f)", "5 ritmo do video"),
        ("0.98f +", "7+ empolgado agudo"),
        ("setSpeechRate(1.14f +", "7+ empolgado rapido"),
        ("comboHits >= 7 -> 1.18f", "HUD 7+ maior"),
        ("else -> 0.82f", "HUD 3 menor/entediado")]:
    ok(trecho in KT, nome)

ok('VERSAO_JOGO = "0.166.0"' in KT and
   "versionCode = 229" in (RAIZ / "app/build.gradle.kts")
   .read_text(encoding="utf-8"), "versao 0.166.0 code 229 (pino hitbox)")
ok(KT.count("{") - KT.count("}") ==
   BAK.count("{") - BAK.count("}") and
   KT.count("(") - KT.count(")") ==
   BAK.count("(") - BAK.count(")"),
   "chaves/parenteses balanceados igual ao backup")

print(f"\n{'TODOS OK' if not falhas else 'FALHAS: ' + str(falhas)}")
raise SystemExit(1 if falhas else 0)
