#!/usr/bin/env python3
"""Testes locais 0.171.0: triplo Darkness andar/correr.

Valida, sem Android: 24 PNG t_* copiados byte a byte da prova
para sprites/guigo/skin1 (idle triplo rejeitado fora), clips
CLIP_ANDAR_DARKNESS 18 slots/30 ticks e CLIP_CORRER_DARKNESS
18/18 na ordem chave->t33->t67, hurt/dy/rot/ghost(/smear)
interpolados linearmente entre as chaves, fatorPose t_* =
media das chaves (idem m_*), demais clips intactos vs backup
0.170.0 e versao bump consistente. Nao declara pronto: sem
build/aparelho aqui.
"""
import hashlib
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-triplo-"
                   "darkness-2026-12-22.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")
FONTE = os.path.join(os.path.dirname(RAIZ), "docs",
                     "provas-darkness-triplo-2026-12-22", "png")
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def clips(src):
    out = {}
    for m in re.finditer(r'ClipAnim\("([^"]+)",\s*listOf\(', src):
        i = m.end()
        nivel = 1
        j = i
        while j < len(src) and nivel:
            nivel += (src[j] == "(") - (src[j] == ")")
            j += 1
        corpo = src[i:j - 1]
        quadros = []
        for q in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)'
                             r'((?:[^()]|\([^()]*\))*)\)', corpo):
            quadros.append((q.group(1), int(q.group(2)), q.group(3)))
        out.setdefault(m.group(1), []).append(quadros)
    return out


def campo(args, nome, padrao):
    m = re.search(r'\b' + nome + r'\s*=\s*(-?[\d.]+)f', args)
    return float(m.group(1)) if m else padrao


def valores(quadro):
    pose, ticks, args = quadro
    hx = campo(args, "x", -44.0) if "hurt" in args else -44.0
    hh = campo(args, "h", 330.0) if "hurt" in args else 330.0
    return {"pose": pose, "ticks": ticks, "dy": campo(args, "dy", 0.0),
            "rot": campo(args, "rot", 0.0),
            "ghost": campo(args, "ghost", 0.0),
            "smear": campo(args, "smear", 0.0), "hx": hx, "hh": hh}


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)

# --- sprites: 24 t_*, hash igual a fonte, nenhum idle triplo
fonte = sorted(f for f in os.listdir(FONTE) if f.endswith(".png"))
ok(len(fonte) == 24, f"fonte tem 24 PNG ({len(fonte)})")
iguais = 0
for nome in fonte:
    destino = os.path.join(SKIN, nome)
    if os.path.exists(destino):
        h = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        iguais += h(destino) == h(os.path.join(FONTE, nome))
ok(iguais == 24, f"24 PNG em skin1 identicos a fonte ({iguais})")
t_skin = [f for f in os.listdir(SKIN) if f.startswith("t_")]
ok(sorted(t_skin) == fonte, f"skin1 so tem os 24 t_* ({len(t_skin)})")
ok(not any("idle" in f for f in t_skin),
   "idle triplo rejeitado nao integrado (sem t_*idle*)")
ok(cn["idleDarkness"] == cv["idleDarkness"],
   "CLIP_IDLE_DARKNESS intacto vs 0.170.0")

# --- clips triplo: ordem, slots, ticks
ESPERADO = {
    "andarDarkness": (["andar", "andar2", "andar3", "andar4",
                       "andar5", "andar6"], 30, [2, 1, 2]),
    "correrDarkness": (["correr", "correr2", "correr3", "correr4",
                        "correr5", "correr6"], 18, [1, 1, 1]),
}
for clip, (chaves, ticks_total, ticks_trecho) in ESPERADO.items():
    quadros = cn[clip][0]
    seq = []
    for i, chave in enumerate(chaves):
        prox = chaves[(i + 1) % 6]
        seq += [chave, f"t_{chave}_{prox}_33", f"t_{chave}_{prox}_67"]
    ok([q[0] for q in quadros] == seq,
       f"{clip}: ordem chave->t33->t67 nos 6 trechos")
    ok(len(quadros) == 18, f"{clip}: 18 slots ({len(quadros)})")
    ok(sum(q[1] for q in quadros) == ticks_total,
       f"{clip}: {ticks_total} ticks "
       f"({sum(q[1] for q in quadros)})")
    ok([q[1] for q in quadros] == ticks_trecho * 6,
       f"{clip}: ticks por trecho {ticks_trecho}")
    ok(all(os.path.exists(os.path.join(SKIN, q[0] + ".png"))
           for q in quadros),
       f"{clip}: todo sprite referenciado existe em skin1")
    # interpolacao linear hurt/dy/rot/ghost/smear entre chaves
    vals = [valores(q) for q in quadros]
    pior = 0.0
    for i in range(6):
        a, t33, t67 = vals[3 * i], vals[3 * i + 1], vals[3 * i + 2]
        b = vals[(3 * i + 3) % 18]
        for campo_nome in ("dy", "rot", "ghost", "smear", "hx", "hh"):
            for t, slot in ((1 / 3, t33), (2 / 3, t67)):
                esperado = a[campo_nome] + \
                    (b[campo_nome] - a[campo_nome]) * t
                pior = max(pior, abs(slot[campo_nome] - esperado))
    ok(pior <= 0.051,
       f"{clip}: hurt/dy/rot/ghost/smear interpolados "
       f"(pior desvio {pior:.3f}, arredondamento)")

# --- fatorPose t_* = media das chaves (conferir contra m_*)
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1): float(m.group(2)) for m in
           re.finditer(r'"([^"]+)"\s*->\s*([\d.]+)f', trecho)}
# chaves de andar estao agrupadas num ramo so do when (-> 1f)
for chave in ESPERADO["andarDarkness"][0]:
    fatores.setdefault(chave, 1.0)
pior = 0.0
for chaves, _, _ in ESPERADO.values():
    for i, chave in enumerate(chaves):
        prox = chaves[(i + 1) % 6]
        media = (fatores[chave] + fatores[prox]) / 2
        for suf in ("33", "67"):
            pior = max(pior, abs(
                fatores[f"t_{chave}_{prox}_{suf}"] - media))
        pior = max(pior, abs(fatores[f"t_{chave}_{prox}_33"] -
                             fatores[f"m_{chave}_{prox}"]))
ok(pior <= 0.001,
   f"fatorPose t_* = media das chaves = m_* (desvio {pior:.4f})")
ok(sum(1 for k in fatores if k.startswith("t_")) == 24,
   "24 entradas fatorPose t_*")

# --- resto intacto + versao
mudaram = [nome for nome in cv
           if nome not in ESPERADO and cn.get(nome) != cv[nome]]
ok(set(cn) == set(cv) and not mudaram,
   f"demais clips intactos ({len(cv)} clips; mudaram: {mudaram})")
gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.171.0"' in gradle and
   "versionCode = 235" in gradle and
   'VERSAO_JOGO = "0.171.0"' in novo,
   "versao 0.171.0 / codigo 235 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
