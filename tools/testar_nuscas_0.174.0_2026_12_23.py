#!/usr/bin/env python3
"""Testes locais 0.174.0: Nuscas andar-tras/impacto/
derrota/especial dedicado + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.173.0:
- 4 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_n_*
  existentes com hash distinto;
- especial (ataque 3, Giro Troca Lado) ja tinha clip
  proprio mas reusava a sequencia de poses de 5 outros
  golpes: startup/recuperacao proprios, ativo identico,
  sequencia diferente da dos irmaos;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, emenda do
  agachar sem repeticao consecutiva no loop, ativo dos
  golpes identico ao de antes;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_n_*; versao consistente;
- memoria: bytes ARGB dos u_n_* (simulacao host, nao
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.174.0-"
                   "nuscas-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/nuscas/skin1")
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
    "CLIP_ANDAR_TRAS_NUSCAS": ("CLIP_ANDAR_NUSCAS", 12, 30),
    "CLIP_IMPACTO_GUARDA_NUSCAS": ("CLIP_BLOQUEAR_NUSCAS",
                                   13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS":
        ("CLIP_BLOQUEAR_AGACHADO_NUSCAS", 13, 13),
    "CLIP_DERROTA_NUSCAS": ("CLIP_CAIR_NUSCAS", 26, 36),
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
       f"{var}: todo sprite existe em nuscas/skin1")
    if var != "CLIP_ANDAR_TRAS_NUSCAS":
        ok(sem_loop, f"{var}: loop = false")

ativo = lambda qs: [q for q in qs if "hit" in q[2]]
# especial dedicado: ativo identico, poses proprias
esp_n = cn["CLIP_NUSCAS_GIRO_TROCA_LADO"][1]
esp_v = cv["CLIP_NUSCAS_GIRO_TROCA_LADO"][1]
ok(ativo(esp_n) == ativo(esp_v),
   "especial: quadros ativos identicos aos de antes")
irmaos = ["CLIP_NUSCAS_CHUTE_RODADO_FORTE",
          "CLIP_NUSCAS_GIRO_MUDA_LADO",
          "CLIP_NUSCAS_GIRO_AVANCANDO",
          "CLIP_NUSCAS_GIRO_RECUO",
          "CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"]
ok(all([q[0] for q in esp_v] ==
       [q[0] for q in cv[i][1]] for i in irmaos),
   "especial antes: sequencia igual a dos 5 irmaos "
   "(auditoria)")
ok(all([q[0] for q in esp_n] !=
       [q[0] for q in cn[i][1]] for i in irmaos),
   "especial depois: sequencia propria, diferente dos "
   "5 irmaos")

MEXIDOS = [
    "CLIP_AGACHAR_NUSCAS", "CLIP_LEVANTAR_NUSCAS",
    "CLIP_CAIR_NUSCAS", "CLIP_TONTO_NUSCAS",
    "CLIP_ENTRADA_NUSCAS", "CLIP_TAUNT_NUSCAS",
    "CLIP_VITORIA_NUSCAS", "CLIP_MAX_NUSCAS",
    "CLIP_IDLE_NUSCAS", "CLIP_DASH_FRENTE_NUSCAS",
    "CLIP_DASH_TRAS_NUSCAS", "CLIP_PRE_PULO_NUSCAS",
    "CLIP_POUSO_NUSCAS", "CLIP_POUSO_ANDAR_NUSCAS",
    "CLIP_POUSO_AGACHADO_NUSCAS", "CLIP_POUSO_CORRIDA_NUSCAS",
    "CLIP_VIRAR_DEFESA_NUSCAS", "CLIP_VIRAR_AGACHADO_NUSCAS",
    "CLIP_ENTRAR_GUARDA_AGACHADO_NUSCAS",
    "CLIP_ENTRAR_GUARDA_NUSCAS",
    "CLIP_SAIR_GUARDA_AGACHADO_NUSCAS", "CLIP_VIRAR_NUSCAS",
    "CLIP_CORRIDA_INICIO_NUSCAS", "CLIP_VIRAR_CORRIDA_NUSCAS",
    "CLIP_BLOQUEAR_NUSCAS", "CLIP_BLOQUEAR_AGACHADO_NUSCAS",
    "CLIP_APANHAR_NUSCAS", "CLIP_REC_AEREA_NUSCAS",
    "CLIP_ESQUIVA_NUSCAS", "CLIP_ROLAMENTO_NUSCAS",
    "CLIP_NUSCAS_SOCO_BAIXO", "CLIP_NUSCAS_RASTEIRA",
    "CLIP_NUSCAS_EMPURRAO_CD", "CLIP_NUSCAS_SOCO_GIRATORIO",
    "CLIP_NUSCAS_SOCO_AEREO", "CLIP_NUSCAS_CHUTE_AEREO",
    "CLIP_NUSCAS_CHUTE_RODADO", "CLIP_NUSCAS_GIRO_TROCA_LADO"]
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
    ok(all(os.path.exists(os.path.join(SKIN, p + ".png"))
           for p in poses),
       f"{var}: todo sprite existe em nuscas/skin1")
ag = [q[0] for q in cn["CLIP_AGACHAR_NUSCAS"][1]]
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
    ("CLIP_DERROTA_NUSCAS\n", "derrota ligada no caido K.O."),
    ("CLIP_IMPACTO_GUARDA_NUSCAS", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_NUSCAS",
     "impacto agachado ligado"),
    ('"andarTrasNuscas" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasNuscas"', "ease andarTras"),
    ('clip.nome == "impactoGuardaNuscas"', "ease impacto"),
    ('clip.nome == "derrotaNuscas"', "ease derrota"),
    ("soloNuscas && l.defendendo", "andarTras so recuando"),
    ("nuscasSolo && l.ataque == 3 ->\n"
     "                    CLIP_NUSCAS_GIRO_TROCA_LADO",
     "especial ligado ataque 3")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_NUSCAS") >=
   velho.count("CLIP_BLOQUEAR_NUSCAS"),
   "bloquear parado segue existindo (loop de guarda)")

# sprites u_n_*: hash distinto, fatorPose e preload
u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_n_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_n_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_n_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_NUSCAS"):]
pre = pre[:pre.index("POSES_PRELOAD_ALEX")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Nuscas contem todo u_n_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_n_")}
ok(usados == set(u_skin),
   f"todo u_n_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_n_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_n_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.174.0"' in gradle and
   "versionCode = 238" in gradle and
   'VERSAO_JOGO = "0.174.0"' in novo,
   "versao 0.174.0 / codigo 238 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
