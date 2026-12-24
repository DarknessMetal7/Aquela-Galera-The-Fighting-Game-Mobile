#!/usr/bin/env python3
"""Teste local 0.168.1: morphs de transicao de movimentacao.
Compara MainActivity atual com backup 0.168.0: ticks/hit por
indice identicos, so nome da pose muda nos slots de transicao,
morph em disco nas 7 pastas principais+Sombra, fatorPose existe,
salto de silhueta cai nas transicoes afetadas. Sem Android:
valida fonte + sprites (nao prova aparelho)."""
import os, re, sys
import numpy as np
from PIL import Image
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-morphs-"
                   "transicao-2026-12-22.kt.bak")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
PRINCIPAIS = ["guigo", "rodolpho", "nuscas", "alex", "piu",
              "mushi", "sombra"]
falhas = []
def ok(c, m):
    print(("OK  " if c else "FALHA ") + m)
    if not c: falhas.append(m)
def clips(src):
    out = {}
    for m in re.finditer(r'ClipAnim\("([^"]+)",\s*listOf\(', src):
        i = m.end(); n = 1; j = i
        while j < len(src) and n:
            n += (src[j] == "(") - (src[j] == ")"); j += 1
        corpo = src[i:j-1]
        q = []
        for x in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)',
                             corpo):
            prof, k = 0, x.start() + len("QuadroAnim")
            while True:
                if corpo[k] == "(": prof += 1
                elif corpo[k] == ")":
                    prof -= 1
                    if prof == 0: break
                k += 1
            seg = corpo[x.start():k+1]
            resto = re.sub(r'QuadroAnim\("[^"]+",\s*\d+', "",
                           seg, count=1)
            q.append((x.group(1), int(x.group(2)), resto))
        out[m.group(1)] = q
    return out
novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)
ok(set(cn) == set(cv), f"mesmos clips ({len(cn)})")
trocas = []
estrutura_ok = True
for nome in cv:
    if len(cn[nome]) != len(cv[nome]): estrutura_ok = False
    for (pv, tv, rv), (pn, tn, rn) in zip(cv[nome], cn[nome]):
        if tv != tn or rv != rn: estrutura_ok = False
        if pv != pn: trocas.append((nome, pv, pn, "hit =" in rv))
ok(estrutura_ok, "ticks e resto do QuadroAnim (dx/dy/esc/rot/"
   "smear/ghost/hurt/hit) identicos por indice em todos os clips")
ok(len(trocas) == 70, f"70 slots religados ({len(trocas)})")
ok(all(pn.startswith("m_") for _, _, pn, _ in trocas),
   "toda troca vira morph m_")
ok(not any(hit for *_, hit in trocas),
   "nenhum slot com hit (ativo) mudou de pose")
afetados = {n for n, *_ in trocas}
ok(len(afetados) == 54, f"54 clips afetados ({len(afetados)})")
sem_antes = {n for n, q in cv.items()
             if not any(p.startswith("m_") for p, _, _ in q)}
sem_depois = {n for n, q in cn.items()
              if not any(p.startswith("m_") for p, _, _ in q)}
ok(len(sem_antes) == 83 and len(sem_depois) == 29,
   f"clips sem morph {len(sem_antes)} -> {len(sem_depois)} "
   f"(restam genericos + ciclo correr puro)")
poses_m = {pn for _, _, pn, _ in trocas}
fatores = set(re.findall(r'"(m_[^"]+)"\s*->', novo))
ok(poses_m <= fatores,
   f"todo morph novo tem fatorPose ({len(poses_m)} pares)")
faltando = [(p, m) for m in poses_m for p in PRINCIPAIS
            if not os.path.exists(os.path.join(
                SPR, p, "skin1", m + ".png"))]
# par com pose de assinatura (d_pular05) so existe no dono
faltando = [(p, m) for p, m in faltando
            if "d_pular05" not in m]
ok(not faltando, f"morph em disco nas 7 pastas "
   f"(faltando {faltando[:5]})")
# salto de silhueta nas transicoes afetadas (guigo)
cache = {}
def sil(p):
    if p not in cache:
        f = os.path.join(SPR, "guigo", "skin1", p + ".png")
        if not os.path.exists(f): cache[p] = None
        else:
            a = np.asarray(Image.open(f).convert("RGBA"))[:, :, 3]
            ys, xs = np.where(a > 128)
            r = a[ys.min():ys.max()+1, xs.min():xs.max()+1] > 128
            cache[p] = np.asarray(Image.fromarray(
                (r*255).astype("uint8")).resize(
                (120, 160), Image.NEAREST)) > 128
    return cache[p]
def salto(a, b):
    sa, sb = sil(a), sil(b)
    if sa is None or sb is None: return None
    return 1 - (sa & sb).sum() / max(1, (sa | sb).sum())
antes, depois = [], []
for nome in afetados:
    for qv, qn in ((cv[nome], antes), (cn[nome], depois)):
        poses = [p for p, _, _ in qv]
        for a, b in zip(poses, poses[1:]):
            if a != b:
                s = salto(a, b)
                if s is not None: qn.append(s)
a_, d_ = np.array(antes), np.array(depois)
print(f"salto silhueta clips afetados (guigo): media "
      f"{a_.mean():.3f}->{d_.mean():.3f} p90 "
      f"{np.percentile(a_,90):.3f}->{np.percentile(d_,90):.3f} "
      f"max {a_.max():.3f}->{d_.max():.3f} ({len(a_)} transicoes)")
ok(np.percentile(d_, 90) < np.percentile(a_, 90),
   "p90 do salto caiu nos clips afetados")
ok('"0.168.1"' in novo, "versao 0.168.1 no Kotlin")
gradle = open(os.path.join(RAIZ, "app/build.gradle.kts"),
              encoding="utf-8").read()
ok('versionName = "0.168.1"' in gradle and
   "versionCode = 232" in gradle, "versao 0.168.1/232 Gradle")
print(f"\n{len(falhas)} falhas")
sys.exit(1 if falhas else 0)
