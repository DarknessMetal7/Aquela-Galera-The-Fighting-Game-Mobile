#!/usr/bin/env python3
"""Testes locais 0.172.0: Darkness andar-tras/impacto/
derrota/especial + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.171.0:
- 5 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_*
  existentes com hash distinto;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), emenda do agachar sem
  repeticao consecutiva no loop;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_*; versao consistente;
- memoria: bytes ARGB dos u_* e do preload do Darkness
  (simulacao host, nao e medida de aparelho).
Nao declara pronto/igual ao video: sem build/aparelho.
"""
import hashlib
import os
import re
import sys

from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.172.0-"
                   "darkness-2026-12-22.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/guigo/skin1")
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def clips(src):
    out = {}
    for m in re.finditer(r'val (CLIP_\w+) by lazy \{ '
                         r'ClipAnim\("([^"]+)",\s*listOf\(', src):
        i, nivel, j = m.end(), 1, m.end()
        while j < len(src) and nivel:
            nivel += (src[j] == "(") - (src[j] == ")")
            j += 1
        corpo = src[i:j - 1]
        quadros = [(q.group(1), int(q.group(2)), q.group(3))
                   for q in re.finditer(
                       r'QuadroAnim\("([^"]+)",\s*(\d+)'
                       r'((?:[^()]|\([^()]*\))*)\)', corpo)]
        out[m.group(1)] = (m.group(2), quadros,
                           "loop = false" in src[j:j + 30])
    return out


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)

NOVOS = {
    "CLIP_ANDAR_TRAS_DARKNESS": ("CLIP_ANDAR_DARKNESS", 18, 30),
    "CLIP_IMPACTO_GUARDA_DARKNESS": ("CLIP_BLOQUEAR_DARKNESS",
                                     13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS":
        ("CLIP_BLOQUEAR_AGACHADO_DARKNESS", 13, 13),
    "CLIP_DERROTA_DARKNESS": ("CLIP_CAIR_DARKNESS", 26, 36),
    "CLIP_GARRA_ESPECIAL_DARKNESS": ("CLIP_GARRA_REKKA1", 21, 23),
}
for var, (base, slots, ticks) in NOVOS.items():
    nome, quadros, sem_loop = cn[var]
    base_q = cv[base][1]
    ok(len(quadros) == slots and
       sum(q[1] for q in quadros) == ticks,
       f"{var}: {slots} slots/{ticks} ticks")
    ok([(q[1], q[2]) for q in quadros] ==
       [(q[1], q[2]) for q in base_q],
       f"{var}: ticks/args (hurt/dx/hit) = {base} por indice")
    distintas = len(set(q[0] for q in quadros))
    ok(distintas >= slots - 6,
       f"{var}: {distintas} poses distintas em {slots} slots")
    ok(all(os.path.exists(os.path.join(SKIN, q[0] + ".png"))
           for q in quadros),
       f"{var}: todo sprite existe em skin1")
    if var != "CLIP_ANDAR_TRAS_DARKNESS":
        ok(sem_loop, f"{var}: loop = false")
# ativo do especial identico ao da rekka1 (pose inclusive)
ativo = lambda qs: [q for q in qs if "hit" in q[2]]
ok(ativo(cn["CLIP_GARRA_ESPECIAL_DARKNESS"][1]) ==
   ativo(cv["CLIP_GARRA_REKKA1"][1]),
   "especial: 5 quadros ativos identicos aos da rekka1")

MEXIDOS = ["CLIP_AGACHAR_DARKNESS", "CLIP_LEVANTAR_DARKNESS",
           "CLIP_CAIR_DARKNESS", "CLIP_APANHAR_AEREO_DARKNESS",
           "CLIP_DASH_FRENTE_DARKNESS", "CLIP_PRE_PULO_DARKNESS",
           "CLIP_ENTRADA_DARKNESS", "CLIP_TAUNT_DARKNESS",
           "CLIP_VITORIA_DARKNESS", "CLIP_MAX_DARKNESS"]
for var in MEXIDOS:
    antes, depois = cv[var][1], cn[var][1]
    ok([(q[1], q[2]) for q in depois] ==
       [(q[1], q[2]) for q in antes],
       f"{var}: so pose muda (ticks/args identicos)")
    ok(len(set(q[0] for q in depois)) >=
       len(set(q[0] for q in antes)),
       f"{var}: distintas {len(set(q[0] for q in antes))} -> "
       f"{len(set(q[0] for q in depois))}")
ag = [q[0] for q in cn["CLIP_AGACHAR_DARKNESS"][1]]
ok(ag[-1] != ag[0] and
   all(ag[i] != ag[i + 1] for i in range(len(ag) - 1)),
   "agachar: 0 repeticao consecutiva incl. emenda do loop")

mudaram = [v for v in cv if v not in MEXIDOS and cn.get(v) != cv[v]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

# selecao/caixa/ease
for trecho, msg in [
    ("CLIP_DERROTA_DARKNESS\n", "derrota ligada no caido K.O."),
    ("l.vida <= 0f", "derrota so sem vida"),
    ("CLIP_GARRA_ESPECIAL_DARKNESS", "especial ligado etapa 1"),
    ("CLIP_IMPACTO_GUARDA_DARKNESS", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS",
     "impacto agachado ligado"),
    ('"andarTrasDarkness" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasDarkness"', "ease andarTras"),
    ('clip.nome == "impactoGuardaDarkness"', "ease impacto"),
    ('clip.nome == "derrotaDarkness"', "ease derrota"),
    ("l.andando != l.virado", "andarTras so recuando")]:
    ok(trecho in novo, msg)
# loop de guarda parado segue o bloquear de antes
ok(novo.count("CLIP_BLOQUEAR_DARKNESS") >=
   velho.count("CLIP_BLOQUEAR_DARKNESS"),
   "bloquear parado segue existindo (loop de guarda)")

# sprites u_*: hash distinto, fatorPose e preload
u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_DARKNESS"):]
pre = pre[:pre.index("POSES_PRELOAD_BATUTA")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Darkness contem todo u_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_")}
ok(usados == set(u_skin),
   f"todo u_* usado em clip e vice-versa ({len(usados)})")

# memoria host: bytes ARGB (w*h*4) dos u_* e teto do cache
bytes_u = sum(Image.open(os.path.join(SKIN, n + ".png")).width *
              Image.open(os.path.join(SKIN, n + ".png")).height * 4
              for n in u_skin)
print(f"INFO u_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.172.0"' in gradle and
   "versionCode = 236" in gradle and
   'VERSAO_JOGO = "0.172.0"' in novo,
   "versao 0.172.0 / codigo 236 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
