#!/usr/bin/env python3
"""Testes locais 0.168.0: fluidez (morphs), dificuldade apos
modo, fichas/cards, nomes novos. Compara MainActivity.kt
atual com o backup 0.167.0. Sem Android local: valida dados
e fluxo no codigo-fonte + sprites em disco."""
import os, re, sys
import numpy as np
from PIL import Image

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(RAIZ, "tools/MainActivity-antes-fluidez-"
                   "dificuldade-fichas-2026-12-22.kt.bak")
SPR = os.path.join(RAIZ, "app/src/main/assets/sprites")
PASTAS = ["guigo", "rodolpho", "nuscas", "alex", "piu",
          "mushi", "sombra", "joao", "jonathan", "rafael",
          "gil", "pv"]
falhas = []


def ok(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def clips(src):
    """nome -> lista de (quadros[(pose,ticks)], n_hits, loop).
    Parser com parenteses balanceados (QuadroAnim aninhado)."""
    out = {}
    for m in re.finditer(r'ClipAnim\("([^"]+)",\s*listOf\(', src):
        nome = m.group(1)
        i = m.end(); nivel = 1; j = i
        while j < len(src) and nivel:
            if src[j] == "(":
                nivel += 1
            elif src[j] == ")":
                nivel -= 1
            j += 1
        corpo = src[i:j - 1]
        quadros = [(q.group(1), int(q.group(2))) for q in
                   re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)',
                               corpo)]
        hits = len(re.findall(r'hit\s*=', corpo))
        out.setdefault(nome, []).append((quadros, hits, None))
    return out


novo = open(KT, encoding="utf-8").read()
velho = open(BAK, encoding="utf-8").read()
cn, cv = clips(novo), clips(velho)
FATORES_MORPH = set(re.findall(r'"(m_[^"]+)"\s*->', novo)) - \
    set(re.findall(r'"(m_[^"]+)"\s*->', velho))
ok(set(cn) == set(cv), f"mesmos clips ({len(cn)} vs {len(cv)})")

ticks_iguais = hits_iguais = 0
slots_morph = 0
for nome in cv:
    for (qv, hv, _), (qn, hn, _) in zip(cv[nome], cn[nome]):
        if sum(t for _, t in qv) == sum(t for _, t in qn):
            ticks_iguais += 1
        if hv == hn:
            hits_iguais += 1
        slots_morph += sum(1 for p, _ in qn
                           if p in FATORES_MORPH)
total = sum(len(v) for v in cv.values())
ok(ticks_iguais == total,
   f"ticks totais preservados em todos os clips "
   f"({ticks_iguais}/{total})")
ok(hits_iguais == total,
   f"quadros com hit (ativo) preservados ({hits_iguais}/"
   f"{total})")
ok(slots_morph > 600, f"slots com morph intermediario: "
   f"{slots_morph}")

# poses referenciadas existem; morphs tem fatorPose
fatores = set(re.findall(r'"(m_[^"]+)"\s*->', novo))
poses_morph = {p for v in cn.values() for q, _, _ in v
               for p, _ in q if p in FATORES_MORPH}
ok(poses_morph <= fatores,
   f"todo morph tem fatorPose ({len(poses_morph)} pares)")
# morph generico nas 12 pastas; de assinatura so na do dono
por_pasta = {}
for pasta in PASTAS:
    d = os.path.join(SPR, pasta, "skin1")
    por_pasta[pasta] = {f[:-4] for f in os.listdir(d)
                        if f.endswith(".png")}
faltando = [pose for pose in poses_morph
            if not any(pose in arqs
                       for arqs in por_pasta.values())]
genericos = [pose for pose in poses_morph
             if all(pose in arqs for arqs in por_pasta.values())]
ok(not faltando, f"todo morph em disco (faltando: "
   f"{faltando[:5]}); {len(genericos)} genericos nas 12 "
   f"pastas, {len(poses_morph) - len(genericos)} de "
   f"assinatura na pasta do dono")

# salto de silhueta antes/depois (clips principais, guigo)
def silhueta(pasta, pose):
    p = os.path.join(SPR, pasta, "skin1", pose + ".png")
    if not os.path.exists(p):
        return None
    a = np.asarray(Image.open(p).convert("RGBA"))[:, :, 3]
    ys, xs = np.where(a > 128)
    if len(ys) == 0:
        return None
    recorte = (a[ys.min():ys.max() + 1,
                 xs.min():xs.max() + 1] > 128)
    im = Image.fromarray((recorte * 255).astype("uint8"))
    im = im.resize((120, 160), Image.NEAREST)
    return np.asarray(im) > 128


def salto_medio(clips_d, pasta="guigo"):
    saltos = []
    cache = {}
    for nome, variantes in clips_d.items():
        if not any(k in nome for k in
                   ("idle", "andar", "correr", "soco",
                    "chute", "especial", "pular")):
            continue
        for quadros, _, _ in variantes[:1]:
            poses = [p for p, _ in quadros]
            for a_, b_ in zip(poses, poses[1:]):
                if a_ == b_:
                    continue
                for p in (a_, b_):
                    if p not in cache:
                        cache[p] = silhueta(pasta, p)
                sa, sb = cache[a_], cache[b_]
                if sa is None or sb is None:
                    continue
                inter = (sa & sb).sum()
                uniao = (sa | sb).sum()
                saltos.append(1 - inter / max(1, uniao))
    s_ = np.array(saltos)
    return (float(np.mean(s_)), float(np.max(s_)), len(s_),
            float(np.percentile(s_, 90)),
            float(np.median(s_)))


antes = salto_medio(cv)
depois = salto_medio(cn)
for rot, r in [("antes", antes), ("depois", depois)]:
    print(f"salto silhueta guigo {rot}: media {r[0]:.3f} "
          f"mediana {r[4]:.3f} p90 {r[3]:.3f} max {r[1]:.3f} "
          f"({r[2]} transicoes)")
ok(depois[3] < antes[3],
   "p90 do salto de silhueta caiu (transicoes grandes "
   "quebradas pelo morph)")

# dificuldade apos modo
for trecho, msg in [
        ("Tela.DIFICULDADE", "tela de dificuldade existe"),
        ("dificuldadeDestino", "destino da dificuldade"),
        ('botoes["dif$i"]', "botoes dificuldade"),
        ("FÁCIL", "rotulo facil pt-BR"),
        ("DIFÍCIL", "rotulo dificil pt-BR")]:
    ok(trecho in novo, msg)
ok(novo.count("tela = Tela.DIFICULDADE") >= 3,
   "Arcade/VS CPU/Sobrevivencia passam pela dificuldade")

# fichas/cards
for trecho, msg in [
        ("cards_desbloqueados", "chave save cards"),
        ("_cards\", 0)", "cards por slot"),
        ("cardsDesbloqueados or bit",
         "desbloqueio por bitmask"),
        ("idxEquipeJogador + 1))",
         "so quem entrou em campo libera"),
        ('"FICHAS"', "menu FICHAS"),
        ("desenharFichaDetalhe", "detalhe da ficha"),
        ("ilustração provisória", "provisorio marcado")]:
    ok(trecho in novo, msg)

# nomes exatos do Guigo + nome real na ficha
for nome in ["JÃO SEQUELA", "JHONATAN BEAT BOX",
             "RAFAEL MAGRÃO", "KURTINHO GIL", "PV PVOI",
             "João Monteiro", "Jonathan Coutinho",
             "Rafael Nazario", "Gil Marvila Junior",
             "Paulo Vitor"]:
    ok(nome in novo, f"nome presente: {nome}")

ok('"0.168.1"' in novo, "versao 0.168.1 no Kotlin (bump morphs transicao)")
gradle = open(os.path.join(RAIZ, "app/build.gradle.kts"),
              encoding="utf-8").read()
ok('versionName = "0.168.1"' in gradle and
   "versionCode = 232" in gradle, "versao 0.168.1/232 Gradle")

print(f"\n{len(falhas)} falhas")
sys.exit(1 if falhas else 0)
