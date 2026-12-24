#!/usr/bin/env python3
"""Testes locais 0.175.0: Alex andar-tras/impacto/
derrota/especial dedicado + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.174.0:
- 4 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_a_*
  existentes com hash distinto;
- especial (ataque 3, Avanco Baixo) ja tinha clip
  proprio mas reusava a sequencia de poses do ataque 5
  (Avanco Baixo Forte): startup/recuperacao proprios,
  ativo identico, sequencia diferente; sumico costas
  x curto e virar corrida x corrida inicio tambem
  diferenciados;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, emenda do
  agachar sem repeticao consecutiva no loop, ativo dos
  golpes identico ao de antes; tonto sem m_tonto_tonto2
  (corpo duplo pre-existente) nem m_hit5_tonto;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_a_*; versao consistente;
- memoria: bytes ARGB dos u_a_* (simulacao host, nao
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.175.0-"
                   "alex-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/alex/skin1")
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
    "CLIP_ANDAR_TRAS_ALEX": ("CLIP_ANDAR_ALEX", 12, 30),
    "CLIP_IMPACTO_GUARDA_ALEX": ("CLIP_BLOQUEAR_ALEX",
                                 13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_ALEX":
        ("CLIP_BLOQUEAR_AGACHADO_ALEX", 13, 13),
    "CLIP_DERROTA_ALEX": ("CLIP_CAIR_ALEX", 26, 36),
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
       f"{var}: todo sprite existe em alex/skin1")
    if var != "CLIP_ANDAR_TRAS_ALEX":
        ok(sem_loop, f"{var}: loop = false")

ativo = lambda qs: [q for q in qs if "hit" in q[2]]
# especial dedicado: ativo identico, poses proprias
esp_n = cn["CLIP_ALEX_AVANCO_BAIXO"][1]
esp_v = cv["CLIP_ALEX_AVANCO_BAIXO"][1]
ok(ativo(esp_n) == ativo(esp_v),
   "especial: quadros ativos identicos aos de antes")
ok([q[0] for q in esp_v] ==
   [q[0] for q in cv["CLIP_ALEX_AVANCO_BAIXO_FORTE"][1]],
   "especial antes: sequencia igual a do ataque 5 "
   "(auditoria)")
ok([q[0] for q in esp_n] !=
   [q[0] for q in cn["CLIP_ALEX_AVANCO_BAIXO_FORTE"][1]],
   "especial depois: sequencia propria, diferente do "
   "ataque 5")
for a, b in [("CLIP_ALEX_SUMICO_COSTAS",
              "CLIP_ALEX_SUMICO_CURTO"),
             ("CLIP_VIRAR_CORRIDA_ALEX",
              "CLIP_CORRIDA_INICIO_ALEX")]:
    ok([q[0] for q in cv[a][1]] == [q[0] for q in cv[b][1]],
       f"{a} antes: sequencia igual a de {b} (auditoria)")
    ok([q[0] for q in cn[a][1]] != [q[0] for q in cn[b][1]],
       f"{a} depois: sequencia propria")

MEXIDOS = [
    "CLIP_ALEX_AVANCO_BAIXO", "CLIP_ALEX_AVANCO_BAIXO_FORTE",
    "CLIP_ALEX_SUMICO_COSTAS", "CLIP_ALEX_SUMICO_CURTO",
    "CLIP_ALEX_AVANCO_RAPIDO", "CLIP_ALEX_CORTE_COSTAS",
    "CLIP_ALEX_SOCO_PRECISO", "CLIP_ALEX_SOCO_BAIXO",
    "CLIP_ALEX_SOCO_AEREO", "CLIP_ALEX_CHUTE_BAIXO",
    "CLIP_ALEX_RASTEIRA", "CLIP_ALEX_CHUTE_AEREO",
    "CLIP_ALEX_EMPURRAO_CD", "CLIP_ENTRADA_ALEX",
    "CLIP_TAUNT_ALEX", "CLIP_VITORIA_ALEX", "CLIP_MAX_ALEX",
    "CLIP_IDLE_ALEX", "CLIP_AGACHAR_ALEX", "CLIP_CAIR_ALEX",
    "CLIP_LEVANTAR_ALEX", "CLIP_TONTO_ALEX",
    "CLIP_BLOQUEAR_ALEX", "CLIP_BLOQUEAR_AGACHADO_ALEX",
    "CLIP_ROLAMENTO_ALEX", "CLIP_ESQUIVA_ALEX",
    "CLIP_REC_AEREA_ALEX", "CLIP_DASH_TRAS_ALEX",
    "CLIP_DASH_FRENTE_ALEX", "CLIP_VIRAR_ALEX",
    "CLIP_VIRAR_AGACHADO_ALEX", "CLIP_VIRAR_DEFESA_ALEX",
    "CLIP_VIRAR_CORRIDA_ALEX", "CLIP_CORRIDA_INICIO_ALEX",
    "CLIP_PRE_PULO_ALEX", "CLIP_POUSO_ALEX",
    "CLIP_POUSO_ANDAR_ALEX", "CLIP_POUSO_AGACHADO_ALEX",
    "CLIP_POUSO_CORRIDA_ALEX", "CLIP_ENTRAR_GUARDA_ALEX",
    "CLIP_ENTRAR_GUARDA_AGACHADO_ALEX",
    "CLIP_SAIR_GUARDA_AGACHADO_ALEX", "CLIP_APANHAR_ALEX"]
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
       f"{var}: todo sprite existe em alex/skin1")
ag = [q[0] for q in cn["CLIP_AGACHAR_ALEX"][1]]
ok(ag[-1] != ag[0],
   "agachar: emenda do loop sem repeticao")
tonto = [q[0] for q in cn["CLIP_TONTO_ALEX"][1]]
ok("m_tonto_tonto2" not in tonto and
   "m_hit5_tonto" not in tonto,
   "tonto: sem corpo duplo pre-existente "
   "(m_tonto_tonto2/m_hit5_tonto fora)")
ok("m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ESQUIVA_ALEX"][1]] and
   "m_esquiva3_agachar2" not in
   [q[0] for q in cn["CLIP_ESQUIVA_ALEX"][1]] and
   "m_esquiva3_agachar2" not in
   [q[0] for q in cn["CLIP_ROLAMENTO_ALEX"][1]],
   "esquiva/rolamento: fantasmas pre-existentes fora")

# numeros da auditoria antes/depois (so Alex)
def numeros(c):
    sel = {k: v for k, v in c.items() if "ALEX" in k}
    return (len(sel), sum(len(v[1]) for v in sel.values()),
            sum(q[1] for v in sel.values() for q in v[1]),
            sum(len(set(q[0] for q in v[1]))
                for v in sel.values()))
ok(numeros(cv) == (57, 836, 922, 496),
   f"antes: 57 clips/836 slots/922 ticks/496 distintas "
   f"({numeros(cv)})")
ok(numeros(cn) == (61, 900, 1014, 714),
   f"depois: 61 clips/900 slots/1014 ticks/714 distintas "
   f"({numeros(cn)})")

mudaram = [v for v in cv if v not in MEXIDOS and cn.get(v) != cv[v]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

# selecao/caixa/ease
for trecho, msg in [
    ("CLIP_DERROTA_ALEX\n", "derrota ligada no caido K.O."),
    ("CLIP_IMPACTO_GUARDA_ALEX", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_ALEX",
     "impacto agachado ligado"),
    ('"andarTrasAlex" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasAlex"', "ease andarTras"),
    ('clip.nome == "impactoGuardaAlex"', "ease impacto"),
    ('clip.nome == "derrotaAlex"', "ease derrota"),
    ("soloAlex && l.defendendo", "andarTras so recuando"),
    ("alexSolo && l.ataque == 3 ->\n"
     "                    CLIP_ALEX_AVANCO_BAIXO",
     "especial ligado ataque 3")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_ALEX") >=
   velho.count("CLIP_BLOQUEAR_ALEX"),
   "bloquear parado segue existindo (loop de guarda)")

# sprites u_a_*: hash distinto, fatorPose e preload
u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_a_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_a_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_a_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_ALEX"):]
pre = pre[:pre.index("POSES_PRELOAD_PIU")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Alex contem todo u_a_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_a_")}
ok(usados == set(u_skin),
   f"todo u_a_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_a_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_a_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.175.0"' in gradle and
   "versionCode = 239" in gradle and
   'VERSAO_JOGO = "0.175.0"' in novo,
   "versao 0.175.0 / codigo 239 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
