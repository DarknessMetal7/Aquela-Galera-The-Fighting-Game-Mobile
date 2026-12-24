#!/usr/bin/env python3
"""Teste local 0.164.0 LOCOMOCAO SUAVE (2026-12-22).

Prova contra o backup datado: ticks/hurt/hit/dx/esc/smear/
ghost por indice identicos nos 12 clips religados, nenhum
outro clip muda de pose, poses existem nos assets, ciclo
de 2 passos com ritmo natural (simulacao das velocidades
reais), sem A-B-A, dy sem reset seco, rastro na pose atual.
Sem aparelho: nao prova sensacao no Redmi.
"""
import math
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
KT = (RAIZ / "app/src/main/java/br/com/darknessmetal7/"
      "guigofighters/MainActivity.kt").read_text(encoding="utf-8")
BAK = (RAIZ / "tools/MainActivity-antes-locomocao-suave-"
       "2026-12-22.kt.bak").read_text(encoding="utf-8")
falhas = []


def ok(cond, nome):
    print(("OK  " if cond else "FALHOU ") + nome)
    if not cond:
        falhas.append(nome)


def clips(src):
    """nome -> [(pose, ticks, resto-sem-pose/dy/rot)]"""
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
            pose = re.search(r'QuadroAnim\("([^"]+)",\s*(\d+)',
                             texto)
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
ALVO = ["CLIP_ANDAR", "CLIP_CORRER", "CLIP_PULAR",
        "CLIP_ANDAR_DARKNESS", "CLIP_CORRER_DARKNESS",
        "CLIP_PULAR_DARKNESS", "CLIP_ANDAR_BATUTA",
        "CLIP_CORRER_BATUTA", "CLIP_PULAR_BATUTA",
        "CLIP_ANDAR_SOMBRA", "CLIP_CORRER_SOMBRA",
        "CLIP_PULAR_SOMBRA"]
ok(set(antes) == set(depois), f"mesmos clips ({len(depois)})")
mudaram = [n for n in antes
           if [e[0] for e in antes[n]] != [e[0] for e in depois[n]]]
ok(sorted(mudaram) == sorted(ALVO),
   f"so os 12 clips de locomocao mudam de pose ({len(mudaram)})")
for nome in ALVO:
    a, d = antes[nome], depois[nome]
    ok(len(a) == len(d) and
       all(x[1] == y[1] and x[2] == y[2] for x, y in zip(a, d)),
       f"{nome}: ticks/hurt/hit/dx/esc/smear/ghost por indice "
       f"identicos ({len(d)} subquadros)")
    seq = [e[0] for e in d]
    aba = sum(1 for i in range(len(seq))
              if seq[i] == seq[(i + 2) % len(seq)]
              and seq[i] != seq[(i + 1) % len(seq)])
    ok(aba == 0, f"{nome}: sem A-B-A (distintas "
       f"{len(set(e[0] for e in a))} -> {len(set(seq))})")
    if "PULAR" not in nome:
        dys = [e[3] for e in d]
        salto = max(abs(dys[(i + 1) % len(dys)] - dys[i])
                    for i in range(len(dys)))
        salto_antes = max(
            abs(antes[nome][(i + 1) % len(dys)][3] -
                antes[nome][i][3]) for i in range(len(dys)))
        ok(salto <= 3.5,  # senoide: derivada continua, inbetween interpola
           f"{nome}: dy continuo, maior degrau {salto:.2f}px "
           f"(antes {salto_antes:.2f}px, com reset)")

# poses existem na pasta de cada um (generico: todas)
base = RAIZ / "app/src/main/assets/sprites"
pastas = {"DARKNESS": ["guigo"], "BATUTA": ["rodolpho"],
          "SOMBRA": ["sombra"]}
todas = sorted(p.name for p in base.iterdir() if p.is_dir())
for nome in ALVO:
    alvo = next((v for k, v in pastas.items() if k in nome), todas)
    faltam = [(p, pose) for p in alvo
              for pose in set(e[0] for e in depois[nome])
              if not (base / p / "skin1" / f"{pose}.png").exists()]
    ok(not faltam, f"{nome}: poses existem nos assets {faltam[:3]}")

# ritmo: velocidades reais do fonte x passada nova/antiga
# Darkness vel 460 mult 2.15 andarFreq 20 correrFreq 30
# Batuta   vel 315 mult 1.85 andarFreq 16 correrFreq 26
for nome, vel, mult, fa, fc in [("Darkness/Sombra-Darkness",
                                 460, 2.15, 20, 30),
                                ("Batuta/Sombra-Batuta",
                                 315, 1.85, 16, 26)]:
    for acao, v, freq, passada_velha, entradas in [
            ("andar", vel, fa, 205 * 1.02, 30),
            ("correr", vel * mult, fc, 325 * 1.02, 18)]:
        ciclo_velho = passada_velha / v
        ciclo_novo = (13.6 / freq) if acao == "andar" \
            else (13.8 / freq)
        # sequencia de 6 poses repetia entradas/6 vezes por ciclo
        rep_velho = (entradas / 6) / ciclo_velho
        pose_ticks = ciclo_novo * 60 / entradas
        print(f"     {nome} {acao}: ciclo {ciclo_velho:.2f}s -> "
              f"{ciclo_novo:.2f}s; sequencia-6 {rep_velho:.1f}x/s -> "
              f"1 ciclo/2 passos; subquadro dura "
              f"{pose_ticks:.2f} ticks")
        ok(0.40 <= ciclo_novo <= 0.90 and pose_ticks >= 1.3,
           f"{nome} {acao}: ritmo natural, sem pular pose")
ok("13.6f / mov.andarFreq" in KT and
   "13.8f / mov.correrFreq" in KT and
   "(if (correndo) 325f else 205f)" not in KT,
   "passadaCiclo por velocidade+ritmo, sem 205/325 fixo")
ok("clipRastro.quadros[idxRastro].pose" in KT and
   'else "andar"' not in KT.split("rastros.add")[1][:200],
   "rastro da corrida na pose atual do clip")
ok('VERSAO_JOGO = "0.164.0"' in KT and
   "versionCode = 227" in (RAIZ / "app/build.gradle.kts")
   .read_text(encoding="utf-8"),
   "versao 0.164.0 code 227")
ok(KT.count("{") - KT.count("}") ==
   BAK.count("{") - BAK.count("}") and
   KT.count("(") - KT.count(")") ==
   BAK.count("(") - BAK.count(")"),
   "chaves/parenteses balanceados igual ao backup")

print(f"\n{'TODOS OK' if not falhas else 'FALHAS: ' + str(falhas)}")
raise SystemExit(1 if falhas else 0)
