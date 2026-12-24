"""Testes locais 0.177.0: Mushi andar-tras/impacto/
derrota + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.176.0:
- 4 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_m_*
  existentes com hash distinto;
- especial (ataque 3, Projecao) tinha clip proprio mas
  sequencia IDENTICA a do ataque 5 (Queda Pesada);
  diferenciados, ativo identico; palma judo x palma
  baixa e virar corrida x corrida inicio idem;
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, emendas do
  agachar/esquiva sem repeticao, ativo identico;
  tonto sem m_tonto_tonto2/m_hit5_tonto e esquiva/
  rolamento sem o fantasma m_esquiva2_esquiva3;
- demais clips intactos; selecao/caixa/ease ligados;
- fatorPose/preload de todo u_m_*; versao consistente;
- memoria: bytes ARGB dos u_m_* (simulacao host).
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.177.0-"
                   "mushi-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/mushi/skin1")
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
    "CLIP_ANDAR_TRAS_MUSHI": ("CLIP_ANDAR_MUSHI", 12, 30),
    "CLIP_IMPACTO_GUARDA_MUSHI": ("CLIP_BLOQUEAR_MUSHI", 13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI":
        ("CLIP_BLOQUEAR_AGACHADO_MUSHI", 13, 13),
    "CLIP_DERROTA_MUSHI": ("CLIP_CAIR_MUSHI", 26, 36),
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
       f"{var}: todo sprite existe em mushi/skin1")
    if var != "CLIP_ANDAR_TRAS_MUSHI":
        ok(sem_loop, f"{var}: loop = false")

ativo = lambda qs: [q for q in qs if "hit" in q[2]]
esp_n = cn["CLIP_MUSHI_PROJECAO"][1]
esp_v = cv["CLIP_MUSHI_PROJECAO"][1]
ok(ativo(esp_n) == ativo(esp_v),
   "especial: quadros ativos identicos aos de antes")
ok([q[0] for q in esp_v] ==
   [q[0] for q in cv["CLIP_MUSHI_QUEDA_PESADA"][1]],
   "especial antes: clip proprio mas sequencia igual "
   "a do ataque 5 (auditoria)")
ok([q[0] for q in esp_n] !=
   [q[0] for q in cn["CLIP_MUSHI_QUEDA_PESADA"][1]],
   "especial depois: sequencia propria")
for a, b in [("CLIP_MUSHI_PALMA_JUDO",
              "CLIP_MUSHI_PALMA_BAIXA"),
             ("CLIP_VIRAR_CORRIDA_MUSHI",
              "CLIP_CORRIDA_INICIO_MUSHI")]:
    ok([q[0] for q in cv[a][1]] == [q[0] for q in cv[b][1]],
       f"{a} antes: sequencia igual a de {b} (auditoria)")
    ok([q[0] for q in cn[a][1]] != [q[0] for q in cn[b][1]],
       f"{a} depois: sequencia propria")

MEXIDOS = [
    'CLIP_AGACHAR_MUSHI', 'CLIP_APANHAR_AEREO_MUSHI',
    'CLIP_APANHAR_MUSHI', 'CLIP_BLOQUEAR_AGACHADO_MUSHI',
    'CLIP_BLOQUEAR_MUSHI', 'CLIP_CAIR_MUSHI',
    'CLIP_CORRIDA_INICIO_MUSHI', 'CLIP_CORRIDA_INICIO_PARADO_MUSHI',
    'CLIP_DASH_FRENTE_MUSHI', 'CLIP_DASH_TRAS_MUSHI',
    'CLIP_ENTRADA_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI',
    'CLIP_ENTRAR_GUARDA_MUSHI', 'CLIP_ESQUIVA_MUSHI',
    'CLIP_FREDA_MUSHI', 'CLIP_IDLE_MUSHI',
    'CLIP_LEVANTAR_MUSHI', 'CLIP_MAX_MUSHI',
    'CLIP_MUSHI_AVANCO_AGARRAO', 'CLIP_MUSHI_CHUTE_AEREO',
    'CLIP_MUSHI_CHUTE_JUDO', 'CLIP_MUSHI_CONTRA_ATAQUE',
    'CLIP_MUSHI_EMPURRAO_CD', 'CLIP_MUSHI_JUDO_LONGE',
    'CLIP_MUSHI_PALMA_AEREA', 'CLIP_MUSHI_PALMA_BAIXA',
    'CLIP_MUSHI_PALMA_JUDO', 'CLIP_MUSHI_POSTURA_RECUO',
    'CLIP_MUSHI_PROJECAO', 'CLIP_MUSHI_QUEDA_PESADA',
    'CLIP_MUSHI_RASTEIRA_JUDO', 'CLIP_POUSO_AGACHADO_MUSHI',
    'CLIP_POUSO_ANDAR_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI',
    'CLIP_POUSO_MUSHI', 'CLIP_PRE_PULO_MUSHI',
    'CLIP_REC_AEREA_MUSHI', 'CLIP_ROLAMENTO_MUSHI',
    'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_PASSO_MUSHI',
    'CLIP_TAUNT_MUSHI', 'CLIP_TONTO_MUSHI',
    'CLIP_VIRAR_AGACHADO_MUSHI', 'CLIP_VIRAR_CORRIDA_MUSHI',
    'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_VIRAR_MUSHI',
    'CLIP_VITORIA_MUSHI']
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
       f"{var}: todo sprite existe em mushi/skin1")
for var in ["CLIP_AGACHAR_MUSHI", "CLIP_ESQUIVA_MUSHI"]:
    poses = [q[0] for q in cn[var][1]]
    ok(poses[-1] != poses[0],
       f"{var}: emenda do loop sem repeticao")
tonto = [q[0] for q in cn["CLIP_TONTO_MUSHI"][1]]
ok("m_tonto_tonto2" not in tonto and
   "m_hit5_tonto" not in tonto,
   "tonto: sem morphs pre-existentes "
   "(m_tonto_tonto2/m_hit5_tonto fora)")
ok("m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ESQUIVA_MUSHI"][1]] and
   "m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ROLAMENTO_MUSHI"][1]],
   "esquiva/rolamento: fantasma pre-existente fora")


def numeros(c):
    sel = {k: v for k, v in c.items() if "MUSHI" in k}
    return (len(sel), sum(len(v[1]) for v in sel.values()),
            sum(q[1] for v in sel.values() for q in v[1]),
            sum(len(set(q[0] for q in v[1]))
                for v in sel.values()))


ok(numeros(cv) == (57, 806, 880, 483),
   f"antes: 57 clips/806 slots/880 ticks/483 distintas "
   f"({numeros(cv)})")
ok(numeros(cn) == (61, 870, 972, 738),
   f"depois: 61 clips/870 slots/972 ticks/738 distintas "
   f"({numeros(cn)})")

mudaram = [v for v in cv if v not in MEXIDOS and cn.get(v) != cv[v]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

for trecho, msg in [
    ("CLIP_DERROTA_MUSHI\n", "derrota ligada no caido K.O."),
    ("CLIP_IMPACTO_GUARDA_MUSHI", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI",
     "impacto agachado ligado"),
    ('"andarTrasMushi" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasMushi"', "ease andarTras"),
    ('clip.nome == "impactoGuardaMushi"', "ease impacto"),
    ('clip.nome == "derrotaMushi"', "ease derrota"),
    ("soloMushi && l.defendendo", "andarTras so recuando"),
    ("mushiSolo && l.ataque == 3 ->\n"
     "                    CLIP_MUSHI_PROJECAO",
     "especial ligado ataque 3")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_MUSHI") >=
   velho.count("CLIP_BLOQUEAR_MUSHI"),
   "bloquear parado segue existindo (loop de guarda)")

u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_m_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_m_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_m_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_MUSHI"):]
pre = pre[:pre.index("POSES_PRELOAD_SOMBRA")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Mushi contem todo u_m_*")
usados = {q[0] for _, qs, _ in cn.values() for q in qs
          if q[0].startswith("u_m_")}
ok(usados == set(u_skin),
   f"todo u_m_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_m_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_m_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.177.0"' in gradle and
   "versionCode = 241" in gradle and
   'VERSAO_JOGO = "0.177.0"' in novo,
   "versao 0.177.0 / codigo 241 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
