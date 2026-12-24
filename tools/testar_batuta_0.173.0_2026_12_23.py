#!/usr/bin/env python3
"""Testes locais 0.173.0: Batuta andar-tras/impacto/
derrota/especial + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.172.0:
- 5 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_b_*
  existentes com hash distinto;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, emenda do
  agachar sem repeticao consecutiva no loop, ativo dos
  golpes identico ao de antes;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_b_*; versao consistente;
- memoria: bytes ARGB dos u_b_* (simulacao host, nao
  e medida de aparelho).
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.173.0-"
                   "batuta-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/rodolpho/skin1")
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
    "CLIP_ANDAR_TRAS_BATUTA": ("CLIP_ANDAR_BATUTA", 12, 30),
    "CLIP_IMPACTO_GUARDA_BATUTA": ("CLIP_BLOQUEAR_BATUTA",
                                   13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA":
        ("CLIP_BLOQUEAR_AGACHADO_BATUTA", 13, 13),
    "CLIP_DERROTA_BATUTA": ("CLIP_CAIR_BATUTA", 26, 36),
    "CLIP_BATUTA_PUNHO_ESPECIAL": ("CLIP_BATUTA_PUNHO_SISMICO",
                                   16, 16),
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
    ok(distintas >= slots - 3,
       f"{var}: {distintas} poses distintas em {slots} slots")
    ok(all(os.path.exists(os.path.join(SKIN, q[0] + ".png"))
           for q in quadros),
       f"{var}: todo sprite existe em rodolpho/skin1")
    if var != "CLIP_ANDAR_TRAS_BATUTA":
        ok(sem_loop, f"{var}: loop = false")
# ativo do especial identico ao do Punho Sismico
ativo = lambda qs: [q for q in qs if "hit" in q[2]]
ok(ativo(cn["CLIP_BATUTA_PUNHO_ESPECIAL"][1]) ==
   ativo(cv["CLIP_BATUTA_PUNHO_SISMICO"][1]),
   "especial: quadros ativos identicos aos do sismico")

MEXIDOS = [
    "CLIP_AGACHAR_BATUTA", "CLIP_LEVANTAR_BATUTA",
    "CLIP_CAIR_BATUTA", "CLIP_TONTO_BATUTA",
    "CLIP_ENTRADA_BATUTA", "CLIP_TAUNT_BATUTA",
    "CLIP_VITORIA_BATUTA", "CLIP_MAX_BATUTA",
    "CLIP_IDLE_BATUTA", "CLIP_DASH_FRENTE_BATUTA",
    "CLIP_PRE_PULO_BATUTA", "CLIP_POUSO_BATUTA",
    "CLIP_VIRAR_DEFESA_BATUTA", "CLIP_CORRIDA_INICIO_BATUTA",
    "CLIP_VIRAR_CORRIDA_BATUTA", "CLIP_BLOQUEAR_BATUTA",
    "CLIP_BLOQUEAR_AGACHADO_BATUTA", "CLIP_APANHAR_BATUTA",
    "CLIP_APANHAR_AEREO_BATUTA", "CLIP_ESQUIVA_BATUTA",
    "CLIP_ROLAMENTO_BATUTA", "CLIP_BATUTA_SOCO_BAIXO",
    "CLIP_BATUTA_RASTEIRA", "CLIP_BATUTA_CHUTE_PESADO",
    "CLIP_BATUTA_EMPURRAO_CD", "CLIP_BATUTA_RECUO_GUARDA",
    "CLIP_BATUTA_AGARRAO_FORTE", "CLIP_BATUTA_OMBRADA",
    "CLIP_BATUTA_SOCO_AEREO", "CLIP_BATUTA_CHUTE_AEREO"]
for var in MEXIDOS:
    antes, depois = cv[var][1], cn[var][1]
    ok([(q[1], q[2]) for q in depois] ==
       [(q[1], q[2]) for q in antes],
       f"{var}: so pose muda (ticks/args identicos)")
    ok(len(set(q[0] for q in depois)) >
       len(set(q[0] for q in antes)),
       f"{var}: distintas {len(set(q[0] for q in antes))} -> "
       f"{len(set(q[0] for q in depois))}")
    ok(ativo(depois) == ativo(antes),
       f"{var}: ativo (hit) identico")
    poses = [q[0] for q in depois]
    ok(all(a != b for a, b in zip(poses, poses[1:])),
       f"{var}: 0 repeticao consecutiva")
ag = [q[0] for q in cn["CLIP_AGACHAR_BATUTA"][1]]
ok(ag[-1] != ag[0],
   "agachar: emenda do loop sem repeticao")

mudaram = [v for v in cv if v not in MEXIDOS and cn.get(v) != cv[v]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

# selecao/caixa/ease
for trecho, msg in [
    ("CLIP_DERROTA_BATUTA\n", "derrota ligada no caido K.O."),
    ("CLIP_BATUTA_PUNHO_ESPECIAL", "especial ligado ataque 3"),
    ("CLIP_IMPACTO_GUARDA_BATUTA", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA",
     "impacto agachado ligado"),
    ('"andarTrasBatuta" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasBatuta"', "ease andarTras"),
    ('clip.nome == "impactoGuardaBatuta"', "ease impacto"),
    ('clip.nome == "derrotaBatuta"', "ease derrota"),
    ("soloBatuta && l.defendendo", "andarTras so recuando")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_BATUTA") >=
   velho.count("CLIP_BLOQUEAR_BATUTA"),
   "bloquear parado segue existindo (loop de guarda)")

# sprites u_b_*: hash distinto, fatorPose e preload
u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_b_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_b_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_b_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_BATUTA"):]
pre = pre[:pre.index("POSES_PRELOAD_NUSCAS")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Batuta contem todo u_b_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_b_")}
ok(usados == set(u_skin),
   f"todo u_b_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_b_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_b_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.173.0"' in gradle and
   "versionCode = 237" in gradle and
   'VERSAO_JOGO = "0.173.0"' in novo,
   "versao 0.173.0 / codigo 237 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
