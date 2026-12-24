"""Testes locais 0.179.0: virar-corrida/corrida-inicio do
Darkness (+ genericos) 6/10 -> 10/10 poses distintas.

Valida sem Android, contra o backup 0.178.0:
- Darkness era o unico principal 6/10 nos dois clips
  (outros 5 + Sombra 10/10); genericos idem 6/10;
- slots 6-9 viram meios morph derivados ja existentes
  (sem PNG novo), sequencias virar x inicio diferenciadas;
- so o nome da pose muda por indice (ticks/args/hurt
  identicos), demais 459 clips intactos, parse estrito
  dos 463 clips + balanceamento 0/0/0;
- salto de silhueta (1-IoU alfa) da segunda metade cai
  nos dois clips do Darkness;
- sprites existem em todas as pastas (generico) e na do
  Darkness, hash distinto das poses repetidas de antes,
  fatorPose presente, preload do Darkness com os 8;
- versao consistente; log/narrador/sem-texto-copia
  intactos. Nao declara pronto/igual ao video.
"""
import hashlib
import os
import re
import sys

import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-0.179.0-"
                   "virar-corrida-darkness-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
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
        resto = src[j - 1:j + 19]
        out[m.group(1)] = (m.group(2), quadros,
                           resto.startswith(")) }") or
                           resto.startswith("), loop = false) }"))
    return out


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)
ok(len(cn) == 463 and all(v[2] for v in cn.values()),
   f"parse estrito: {len(cn)} clips, fechamento sem ')' extra")


def balanceamento(src):
    src = re.sub(r'"""(?:.|\n)*?"""', '""', src)
    src = re.sub(r'"(?:\\.|[^"\\])*"', '""', src)
    src = re.sub(r"'(?:\\.|[^'\\])'", "''", src)
    src = re.sub(r'//[^\n]*', '', src)
    src = re.sub(r'/\*(?:.|\n)*?\*/', '', src)
    return tuple(src.count(a) - src.count(b)
                 for a, b in [("(", ")"), ("{", "}"), ("[", "]")])


ok(balanceamento(novo) == (0, 0, 0), "balanceamento 0/0/0")

MEXIDOS = {
    "CLIP_VIRAR_CORRIDA_DARKNESS":
        ["m_correr6_correr", "t_correr_correr2_67",
         "m_correr3_correr4", "m_correr4_correr5"],
    "CLIP_CORRIDA_INICIO_DARKNESS":
        ["t_correr6_correr_33", "t_correr_correr2_33",
         "t_correr3_correr4_33", "t_correr4_correr5_33"],
    "CLIP_VIRAR_CORRIDA":
        ["m_correr6_correr", "m_correr_correr2",
         "m_correr3_correr4", "m_correr4_correr5"],
    "CLIP_CORRIDA_INICIO":
        ["correr6v15", "m_correr_correr2",
         "correr6v25", "m_correr4_correr5"],
}
for var, meios in MEXIDOS.items():
    antes, depois = cv[var][1], cn[var][1]
    ok(len(depois) == 10 and sum(q[1] for q in depois) == 10,
       f"{var}: 10 slots/10 ticks")
    ok(len(set(q[0] for q in antes)) == 6,
       f"{var}: antes 6 distintas/10 (auditoria)")
    ok(len(set(q[0] for q in depois)) == 10,
       f"{var}: depois 10 distintas/10")
    ok([q[0] for q in depois[6:]] == meios,
       f"{var}: slots 6-9 = meios derivados existentes")
    ok([(q[1], q[2]) for q in depois] ==
       [(q[1], q[2]) for q in antes],
       f"{var}: so pose muda (ticks/args/hurt identicos)")
    poses = [q[0] for q in depois]
    ok(all(a != b for a, b in zip(poses, poses[1:])),
       f"{var}: 0 repeticao consecutiva")

ok([q[0] for q in cn["CLIP_VIRAR_CORRIDA_DARKNESS"][1]] !=
   [q[0] for q in cn["CLIP_CORRIDA_INICIO_DARKNESS"][1]],
   "Darkness: virar x inicio diferenciados")
ok([q[0] for q in cn["CLIP_VIRAR_CORRIDA"][1]] !=
   [q[0] for q in cn["CLIP_CORRIDA_INICIO"][1]],
   "generico: virar x inicio diferenciados")

# paridade: todos os principais + Sombra 10/10 nos dois
for s in ["DARKNESS", "BATUTA", "NUSCAS", "ALEX", "PIU",
          "MUSHI", "SOMBRA"]:
    for b in ["CLIP_VIRAR_CORRIDA_", "CLIP_CORRIDA_INICIO_"]:
        v = cn[b + s][1]
        ok(len(set(q[0] for q in v)) == 10,
           f"{b}{s}: 10/10 distintas")

mudaram = [v for v in cv if v not in MEXIDOS and
           cn[v][1] != cv[v][1]]
ok(not mudaram and set(cn) == set(cv),
   f"demais 459 clips intactos (mudaram: {mudaram})")

# sprites: Darkness + generico em todas as pastas
pastas = sorted(os.listdir(SPR))
for var in ["CLIP_VIRAR_CORRIDA", "CLIP_CORRIDA_INICIO"]:
    for q in cn[var][1]:
        ok(all(os.path.exists(os.path.join(
            SPR, p, "skin1", q[0] + ".png")) for p in pastas),
            f"{var}/{q[0]}: existe nas {len(pastas)} pastas")
guigo = os.path.join(SPR, "guigo", "skin1")
meios_dark = sorted(set(MEXIDOS["CLIP_VIRAR_CORRIDA_DARKNESS"] +
                        MEXIDOS["CLIP_CORRIDA_INICIO_DARKNESS"]))
hashes = {}
for n in meios_dark + ["correr", "correr2", "correr3",
                       "correr4"]:
    p = os.path.join(guigo, n + ".png")
    ok(os.path.exists(p), f"guigo/{n}.png existe")
    hashes[n] = hashlib.sha256(open(p, "rb").read()).hexdigest()
ok(len(set(hashes[n] for n in meios_dark)) == len(meios_dark),
   "8 meios do Darkness com hash distinto entre si")
ok(all(hashes[n] not in {hashes[b] for b in
                         ["correr", "correr2", "correr3",
                          "correr4"]} for n in meios_dark),
   "meios distintos das poses repetidas de antes")

trecho = novo[novo.index("private fun fatorPose"):]
trecho = trecho[:trecho.index("else -> 1f")]
fatores = {m.group(1) for m in
           re.finditer(r'"([^"]+)"\s*->\s*[\d.]+f', trecho)}
ok(all(n in fatores for n in meios_dark),
   "fatorPose dos 8 meios (altura nao salta)")
pre = novo[novo.index("POSES_PRELOAD_DARKNESS"):]
pre = pre[:pre.index("POSES_PRELOAD_BATUTA")]
ok(all(f'"{n}"' in pre for n in meios_dark),
   "preload do Darkness contem os 8 meios")


# salto de silhueta segunda metade (slots 5->9)
def alfa(nome):
    im = Image.open(os.path.join(guigo, nome + ".png")) \
        .convert("RGBA")
    w = round(im.width * 440 / im.height)
    im = im.resize((w, 440))
    tela = Image.new("RGBA", (800, 440))
    tela.alpha_composite(im, ((800 - w) // 2, 0))
    return np.asarray(tela)[..., 3] > 32


def saltos(poses):
    a = [alfa(p) for p in poses]
    return [1 - (x & y).sum() / (x | y).sum()
            for x, y in zip(a, a[1:])]


for var in ["CLIP_VIRAR_CORRIDA_DARKNESS",
            "CLIP_CORRIDA_INICIO_DARKNESS"]:
    sa = saltos([q[0] for q in cv[var][1][5:]])
    sd = saltos([q[0] for q in cn[var][1][5:]])
    ok(np.mean(sd) < np.mean(sa) and max(sd) < max(sa),
       f"{var}: salto medio {np.mean(sa):.3f}->{np.mean(sd):.3f}, "
       f"max {max(sa):.3f}->{max(sd):.3f}")

# distintas soma Darkness 529 -> 537
def soma(c, s):
    return sum(len(set(q[0] for q in v[1]))
               for k, v in c.items() if k.endswith(s))


ok(soma(cv, "_DARKNESS") == 529 and soma(cn, "_DARKNESS") == 537,
   f"Darkness distintas(soma) 529->537 "
   f"({soma(cv, '_DARKNESS')}->{soma(cn, '_DARKNESS')})")

gradle = open(GRADLE, encoding="utf-8").read()
ok('versionName = "0.179.0"' in gradle and
   "versionCode = 243" in gradle and
   'VERSAO_JOGO = "0.179.0"' in novo,
   "versao 0.179.0 / codigo 243 consistente")
ok("aquela-galera.log" in novo, "log persistente intacto")
ok('avisoAssombradoTexto = ""' in novo,
   "sem texto do que o Sombra copiou")

print()
if falhas:
    print(f"{len(falhas)} FALHA(S)")
    sys.exit(1)
print("TODOS OS TESTES PASSARAM")
