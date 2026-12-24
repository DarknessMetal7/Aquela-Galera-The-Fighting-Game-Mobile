"""Testes locais 0.178.0: Sombra andar-tras/impacto/
derrota + meios distintos (so Mobile).

Valida sem Android, contra o backup 0.177.0:
- 4 clips novos espelham ticks/args (hurt/dx/hit) do
  clip-base por indice; poses distintas e sprites u_s_*
  existentes com hash distinto;
- sequencias identicas diferenciadas (virar corrida x
  corrida inicio, idle x generico, sair guarda passo x
  Darkness, virar agachado/defesa x generico);
- clips mexidos: so o nome da pose muda por indice
  (ticks/args identicos), distintas sobem, ativo
  identico; tonto sem m_tonto_tonto2/m_hit5_tonto e
  esquiva/rolamento sem o fantasma m_esquiva2_esquiva3;
- demais clips intactos; selecao/caixa/ease ligados;
  transformacao intacta (soloSombra = false, sem texto
  do que copiou);
- parse ESTRITO de todos os 463 clips (fechamento sem
  ")" extra -- defeito-irmao das rodadas anteriores) +
  balanceamento completo 0/0/0;
- fatorPose/preload de todo u_s_*; versao consistente;
- memoria: bytes ARGB dos u_s_* (simulacao host).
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
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.178.0-"
                   "sombra-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SKIN = os.path.join(RAIZ, "app/src/main/assets/sprites/sombra/skin1")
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
        # fechamento estrito: so ") }" ou ", loop = false) }"
        resto = src[j - 1:j + 19]
        out[m.group(1)] = (m.group(2), quadros,
                           resto.startswith("), loop = false) }"),
                           resto.startswith(")) }") or
                           resto.startswith("), loop = false) }"))
    return out


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)

ok(len(cn) == 463, f"parse estrito: {len(cn)} clips (459 -> 463)")
ok(all(v[3] for v in cn.values()),
   "fechamento estrito de TODOS os clips (sem ')' extra)")
ok("loop = false))" not in novo, "sem 'loop = false))' no fonte")


def balanceamento(src):
    # remove strings, chars e comentarios antes de contar
    src = re.sub(r'"""(?:.|\n)*?"""', '""', src)
    src = re.sub(r'"(?:\\.|[^"\\])*"', '""', src)
    src = re.sub(r"'(?:\\.|[^'\\])'", "''", src)
    src = re.sub(r'//[^\n]*', '', src)
    src = re.sub(r'/\*(?:.|\n)*?\*/', '', src)
    return tuple(src.count(a) - src.count(b)
                 for a, b in [("(", ")"), ("{", "}"), ("[", "]")])


ok(balanceamento(novo) == (0, 0, 0),
   f"balanceamento completo 0/0/0 {balanceamento(novo)}")

NOVOS = {
    "CLIP_ANDAR_TRAS_SOMBRA": ("CLIP_ANDAR_SOMBRA", 12, 30),
    "CLIP_IMPACTO_GUARDA_SOMBRA": ("CLIP_BLOQUEAR_SOMBRA", 13, 13),
    "CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA":
        ("CLIP_BLOQUEAR_AGACHADO_SOMBRA", 13, 13),
    "CLIP_DERROTA_SOMBRA": ("CLIP_CAIR_SOMBRA", 26, 36),
}
for var, (base, slots, ticks) in NOVOS.items():
    nome, quadros, sem_loop, _ = cn[var]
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
       f"{var}: todo sprite existe em sombra/skin1")
    if var != "CLIP_ANDAR_TRAS_SOMBRA":
        ok(sem_loop, f"{var}: loop = false")

ativo = lambda qs: [q for q in qs if "hit" in q[2]]
for a, b in [("CLIP_VIRAR_CORRIDA_SOMBRA",
              "CLIP_CORRIDA_INICIO_SOMBRA"),
             ("CLIP_IDLE_SOMBRA", "CLIP_IDLE"),
             ("CLIP_SAIR_GUARDA_PASSO_SOMBRA",
              "CLIP_SAIR_GUARDA_PASSO_DARKNESS"),
             ("CLIP_VIRAR_AGACHADO_SOMBRA", "CLIP_VIRAR_AGACHADO"),
             ("CLIP_VIRAR_DEFESA_SOMBRA", "CLIP_VIRAR_DEFESA"),
             ("CLIP_DERROTA_SOMBRA", "CLIP_CAIR_SOMBRA")]:
    if a in cv and b in cv:
        ok([q[0] for q in cv[a][1]] == [q[0] for q in cv[b][1]],
           f"{a} antes: sequencia igual a de {b} (auditoria)")
    ok([q[0] for q in cn[a][1]] != [q[0] for q in cn[b][1]],
       f"{a} depois: sequencia propria")

MEXIDOS = [
    'CLIP_AGACHAR_SOMBRA',
    'CLIP_ANDAR_FIM_SOMBRA',
    'CLIP_APANHAR_AEREO_SOMBRA',
    'CLIP_APANHAR_SOMBRA',
    'CLIP_BLOQUEAR_AGACHADO_SOMBRA',
    'CLIP_BLOQUEAR_SOMBRA',
    'CLIP_CAIR_SOMBRA',
    'CLIP_CORRIDA_INICIO_PARADO_SOMBRA',
    'CLIP_CORRIDA_INICIO_SOMBRA',
    'CLIP_DASH_FRENTE_SOMBRA',
    'CLIP_DASH_TRAS_SOMBRA',
    'CLIP_DESCER_SOMBRA',
    'CLIP_ENTRADA_SOMBRA',
    'CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA',
    'CLIP_ENTRAR_GUARDA_SOMBRA',
    'CLIP_ESQUIVA_SOMBRA',
    'CLIP_FREDA_SOMBRA',
    'CLIP_IDLE_SOMBRA',
    'CLIP_LEVANTAR_SOMBRA',
    'CLIP_MAX_SOMBRA',
    'CLIP_POUSO_AGACHADO_SOMBRA',
    'CLIP_POUSO_ANDAR_SOMBRA',
    'CLIP_POUSO_CORRIDA_SOMBRA',
    'CLIP_POUSO_SOMBRA',
    'CLIP_PRE_PULO_SOMBRA',
    'CLIP_REC_AEREA_SOMBRA',
    'CLIP_ROLAMENTO_SOMBRA',
    'CLIP_SAIR_GUARDA_AGACHADO_SOMBRA',
    'CLIP_SAIR_GUARDA_PASSO_SOMBRA',
    'CLIP_SAIR_GUARDA_SOMBRA',
    'CLIP_SUBIR_SOMBRA',
    'CLIP_TAUNT_SOMBRA',
    'CLIP_TONTO_SOMBRA',
    'CLIP_VIRAR_AGACHADO_SOMBRA',
    'CLIP_VIRAR_CORRIDA_SOMBRA',
    'CLIP_VIRAR_DEFESA_SOMBRA',
    'CLIP_VIRAR_SOMBRA',
    'CLIP_VITORIA_SOMBRA']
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
       f"{var}: todo sprite existe em sombra/skin1")
tonto = [q[0] for q in cn["CLIP_TONTO_SOMBRA"][1]]
ok("m_tonto_tonto2" not in tonto and
   "m_hit5_tonto" not in tonto,
   "tonto: sem morphs pre-existentes "
   "(m_tonto_tonto2/m_hit5_tonto fora)")
ok("m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ESQUIVA_SOMBRA"][1]] and
   "m_esquiva2_esquiva3" not in
   [q[0] for q in cn["CLIP_ROLAMENTO_SOMBRA"][1]],
   "esquiva/rolamento: fantasma pre-existente fora")


def numeros(c):
    sel = {k: v for k, v in c.items() if "SOMBRA" in k}
    return (len(sel), sum(len(v[1]) for v in sel.values()),
            sum(q[1] for v in sel.values() for q in v[1]),
            sum(len(set(q[0] for q in v[1]))
                for v in sel.values()))


ok(numeros(cv) == (44, 590, 660, 379),
   f"antes: 44 clips/590 slots/660 ticks/379 distintas "
   f"({numeros(cv)})")
ok(numeros(cn) == (48, 654, 752, 625),
   f"depois: 48 clips/654 slots/752 ticks/625 distintas "
   f"({numeros(cn)})")

mudaram = [v for v in cv if v not in MEXIDOS and
           cn.get(v, (None, None))[1] != cv[v][1]]
ok(set(cn) == set(cv) | set(NOVOS) and not mudaram,
   f"demais clips intactos ({len(cv)} -> {len(cn)}; "
   f"mudaram: {mudaram})")
for var in NOVOS:
    ok(novo.count(var) >= 3, f"{var}: definido+CLIPS_ANIM+selecao")

for trecho, msg in [
    ("CLIP_DERROTA_SOMBRA\n", "derrota ligada no caido K.O."),
    ("CLIP_IMPACTO_GUARDA_SOMBRA", "impacto ligado bloqueioT"),
    ("CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA",
     "impacto agachado ligado"),
    ('"andarTrasSombra" -> {', "caixa andarTras = bloquear"),
    ('clip.nome == "andarTrasSombra"', "ease andarTras"),
    ('clip.nome == "impactoGuardaSombra"', "ease impacto"),
    ('clip.nome == "derrotaSombra"', "ease derrota"),
    ("soloSombra && l.defendendo", "andarTras so recuando"),
    ("val soloSombra = false",
     "transformacao intacta (soloSombra = false)"),
    ("val sombraProprio = false",
     "versao trevas do copiado intacta"),
    ('avisoAssombradoTexto = ""',
     "sem texto do que o Sombra copiou")]:
    ok(trecho in novo, msg)
ok(novo.count("CLIP_BLOQUEAR_SOMBRA") >=
   velho.count("CLIP_BLOQUEAR_SOMBRA"),
   "bloquear parado segue existindo (loop de guarda)")

u_skin = sorted(f[:-4] for f in os.listdir(SKIN)
                if f.startswith("u_s_") and f.endswith(".png"))
hashes = {hashlib.sha256(open(os.path.join(SKIN, n + ".png"),
                               "rb").read()).hexdigest()
          for n in u_skin}
ok(len(hashes) == len(u_skin),
   f"{len(u_skin)} sprites u_s_* com hash distinto")
trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in u_skin),
   "fatorPose de todo u_s_* (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_SOMBRA"):]
pre = pre[:pre.index("POSES_PRELOAD_NOVOS")]
ok(all(f'"{n}"' in pre for n in u_skin),
   "preload do Sombra contem todo u_s_*")
usados = {q[0] for _, qs, _, _ in cn.values() for q in qs
          if q[0].startswith("u_s_")}
ok(usados == set(u_skin),
   f"todo u_s_* usado em clip e vice-versa ({len(usados)})")

bytes_u = 0
for n in u_skin:
    with Image.open(os.path.join(SKIN, n + ".png")) as im:
        bytes_u += im.width * im.height * 4
print(f"INFO u_s_*: {len(u_skin)} sprites, "
      f"{bytes_u / 1048576:.1f} MiB ARGB se todos residentes "
      f"(cache teto 28-48MiB, preload para em 92% do teto; "
      f"simulacao host, nao aparelho)")
ok(bytes_u < 48 * 1048576, "u_s_* cabem no teto maximo do cache")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.178.0"' in gradle and
   "versionCode = 242" in gradle and
   'VERSAO_JOGO = "0.178.0"' in novo,
   "versao 0.178.0 / codigo 242 consistente")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
