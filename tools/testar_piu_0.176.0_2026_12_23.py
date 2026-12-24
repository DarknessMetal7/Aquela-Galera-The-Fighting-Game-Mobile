#!/usr/bin/env python3
"""Testes locais 0.176.0: Piu andar-tras/impacto/
derrota + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.175.0:
- 4 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_p_*
  existentes com hash distinto;
- especial (ataque 3, Rodado Esforcado) ja tinha clip
  proprio e sequencia diferente da do ataque 5
  (Rodado Forte) antes e depois, ativo identico;
  soco esforcado x soco baixo e virar corrida x
  corrida inicio eram identicos e foram diferenciados;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, emendas do
  agachar/esquiva sem repeticao, ativo identico;
  tonto sem m_tonto_tonto2/m_hit5_tonto e esquiva/
  rolamento sem fantasmas pre-existentes;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_p_*; versao consistente;
- memoria: bytes ARGB dos u_p_* (simulacao host).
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.176.0-"
                   "piu-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/piu/skin1")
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
    "CLIP_ANDAR_TRAS_PIU": ("CLIP_ANDAR_PIU", 12, 30),
    "CLIP_IMPACTO_GUARDA_PIU": ("CLIP_BLOQUEAR_PIU", 13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_PIU":
        ("CLIP_BLOQUEAR_AGACHADO_PIU", 13, 13),
    "CLIP_DERROTA_PIU": ("CLIP_CAIR_PIU", 26, 36),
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
       f"{var}: todo sprite existe em piu/skin1")
    if var != "CLIP_ANDAR_TRAS_PIU":
        ok(sem_loop, f"{var}: loop = false")

ativo = lambda qs: [q for q in qs if "hit" in q[2]]
esp_n = cn["CLIP_PIU_RODADO_ESFORCADO"][1]
esp_v = cv["CLIP_PIU_RODADO_ESFORCADO"][1]
ok(ativo(esp_n) == ativo(esp_v),
   "especial: quadros ativos identicos aos de antes")
ok([q[0] for q in esp_v] !=
   [q[0] for q in cv["CLIP_PIU_RODADO_FORTE"][1]],
   "especial antes: ja dedicado, sequencia diferente "
   "do ataque 5 (auditoria)")
ok([q[0] for q in esp_n] !=
   [q[0] for q in cn["CLIP_PIU_RODADO_FORTE"][1]],
   "especial depois: sequencia propria mantida")
for a, b in [("CLIP_PIU_SOCO_ESFORCADO",
              "CLIP_PIU_SOCO_BAIXO"),
             ("CLIP_VIRAR_CORRIDA_PIU",
              "CLIP_CORRIDA_INICIO_PIU")]:
    ok([q[0] for q in cv[a][1]] == [q[0] for q in cv[b][1]],
       f"{a} antes: sequencia igual a de {b} (auditoria)")
    ok([q[0] for q in cn[a][1]] != [q[0] for q in cn[b][1]],
       f"{a} depois: sequencia propria")

MEXIDOS = [
    'CLIP_PIU_RODADO_ESFORCADO', 'CLIP_PIU_RODADO_FORTE',
    'CLIP_PIU_SOCO_ESFORCADO', 'CLIP_PIU_SOCO_BAIXO',
    'CLIP_PIU_SOCO_AEREO', 'CLIP_PIU_CHUTE_RODADO',
    'CLIP_PIU_RASTEIRA', 'CLIP_PIU_CHUTE_AEREO',
    'CLIP_PIU_EMPURRAO_CD', 'CLIP_PIU_ESFORCO',
    'CLIP_PIU_RODADO_CURTO', 'CLIP_PIU_RECUO_TROPECANDO',
    'CLIP_PIU_BEAT_FINAL', 'CLIP_ENTRADA_PIU',
    'CLIP_TAUNT_PIU', 'CLIP_VITORIA_PIU', 'CLIP_MAX_PIU',
    'CLIP_IDLE_PIU', 'CLIP_AGACHAR_PIU', 'CLIP_BLOQUEAR_PIU',
    'CLIP_BLOQUEAR_AGACHADO_PIU', 'CLIP_CAIR_PIU',
    'CLIP_LEVANTAR_PIU', 'CLIP_TONTO_PIU',
    'CLIP_ROLAMENTO_PIU', 'CLIP_ESQUIVA_PIU',
    'CLIP_REC_AEREA_PIU', 'CLIP_DASH_TRAS_PIU',
    'CLIP_DASH_FRENTE_PIU', 'CLIP_VIRAR_PIU',
    'CLIP_VIRAR_AGACHADO_PIU', 'CLIP_VIRAR_DEFESA_PIU',
    'CLIP_VIRAR_CORRIDA_PIU', 'CLIP_CORRIDA_INICIO_PIU',
    'CLIP_PRE_PULO_PIU', 'CLIP_POUSO_PIU',
    'CLIP_POUSO_ANDAR_PIU', 'CLIP_POUSO_AGACHADO_PIU',
    'CLIP_POUSO_CORRIDA_PIU', 'CLIP_ENTRAR_GUARDA_PIU',
    'CLIP_ENTRAR_GUARDA_AGACHADO_PIU',
    'CLIP_SAIR_GUARDA_AGACHADO_PIU', 'CLIP_APANHAR_PIU',
    'CLIP_SAIR_GUARDA_PASSO_PIU',
    'CLIP_CORRIDA_INICIO_PARADO_PIU',
    'CLIP_APANHAR_AEREO_PIU']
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
       f"{var}: todo sprite existe em piu/skin1")
for var in ["CLIP_AGACHAR_PIU", "CLIP_ESQUIVA_PIU"]:
    poses = [q[0] for q in cn[var][1]]
    ok(poses[-1] != poses[0],
       f"{var}: emenda do loop sem repeticao")
tonto = [q[0] for q in cn["CLIP_TONTO_PIU"][1]]
ok("m_tonto_tonto2" not in tonto and
   "m_hit5_tonto" not in tonto,
   "tonto: sem morphs pre-existentes "
   "(m_tonto_tonto2/m_hit5_tonto fora)")
ok("m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ESQUIVA_PIU"][1]] and
   "m_esquiva3_agachar2" not in
   [q[0] for q in cn["CLIP_ESQUIVA_PIU"][1]] and
   "m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ROLAMENTO_PIU"][1]] and
   "m_esquiva3_agachar2" not in
   [q[0] for q in cn["CLIP_ROLAMENTO_PIU"][1]],
   "esquiva/rolamento: fantasmas pre-existentes fora")


def numeros(c):
    sel = {k: v for k, v in c.items() if "PIU" in k}
    return (len(sel), sum(len(v[1]) for v in sel.values()),
            sum(q[1] for v in sel.values() for q in v[1]),
            sum(len(set(q[0] for q in v[1]))
                for v in sel.values()))


ok(numeros(cv) == (57, 836, 922, 496),
   f"antes: 57 clips/836 slots/922 ticks/496 distintas "
   f"({numeros(cv)})")
ok(numeros(cn) == (61, 900, 1014, 685),
   f"depois: 61 clips/900 slots/1014 ticks/685 distintas "
   f"({numeros(cn)})")

mudaram = [v for v in cv if v not in MEXIDOS and cn.get(v) != cv[v]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

for trecho, msg in [
    ("CLIP_DERROTA_PIU\n", "derrota ligada no caido K.O."),
    ("CLIP_IMPACTO_GUARDA_PIU", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_PIU",
     "impacto agachado ligado"),
    ('"andarTrasPiu" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasPiu"', "ease andarTras"),
    ('clip.nome == "impactoGuardaPiu"', "ease impacto"),
    ('clip.nome == "derrotaPiu"', "ease derrota"),
    ("soloPiu && l.defendendo", "andarTras so recuando"),
    ("piuSolo && l.ataque == 3 ->\n"
     "                    CLIP_PIU_RODADO_ESFORCADO",
     "especial ligado ataque 3")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_PIU") >=
   velho.count("CLIP_BLOQUEAR_PIU"),
   "bloquear parado segue existindo (loop de guarda)")

u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_p_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_p_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_p_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_PIU"):]
pre = pre[:pre.index("POSES_PRELOAD_MUSHI")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Piu contem todo u_p_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_p_")}
ok(usados == set(u_skin),
   f"todo u_p_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_p_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_p_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.176.0"' in gradle and
   "versionCode = 240" in gradle and
   'VERSAO_JOGO = "0.176.0"' in novo,
   "versao 0.176.0 / codigo 240 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
