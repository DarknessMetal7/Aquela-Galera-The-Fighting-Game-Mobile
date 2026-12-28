#!/usr/bin/env python3
"""Auditoria historia/final por personagem (2026-12-27).
Compara, personagem a personagem (11 ativos, Jhonatan fora),
historia de inicio (2 linhas), final (5 linhas) e baloes do
final (2 falas x 2 linhas, quem fala) entre Mobile, 3DS e R36S,
mapeando os indices diferentes de cada versao. Tambem confere
comprimento das linhas (corte) e as listas de clip de historia.
"""
import re, pathlib, sys
H = pathlib.Path.home()
MOB = (H/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS  = (H/"workspace/jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (H/"workspace/r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")

# ordem dos indices em cada versao
ORDEM_MOB = ["Darkness","Batuta","Nuscas","Piu","Mushi","Alex","Sombra","Jao","Jhonatan","Rafael","Gil","PV"]
ORDEM_R36 = ["Darkness","Batuta","Nuscas","Piu","Mushi","Alex","Jao","Jhonatan","Rafael","Gil","PV","Sombra"]
ATIVOS = [c for c in ORDEM_MOB if c != "Jhonatan"]
falhas = []
def chk(cond, msg):
    print(("OK  " if cond else "FALHA ") + msg)
    if not cond: falhas.append(msg)

def strings_c(src, marcador, n):
    i = src.index(marcador)
    seg = src[i:i+20000]
    strs = re.findall(r'"((?:[^"\\]|\\.)*)"', seg)
    strs = [s.replace('\\"','"') for s in strs]
    return strs[:n]

def tabela_c(src, marcador, ordem, por):
    strs = strings_c(src, marcador, len(ordem)*por)
    return {ordem[i]: strs[i*por:(i+1)*por] for i in range(len(ordem))}

def funcao_mob(nome):
    i = MOB.index("fun %s" % nome)
    return MOB[i:i+9000]

def when_mob(nome, por):
    seg = funcao_mob(nome)
    out = {}
    # blocos "N -> listOf(" ou "else -> listOf("
    for m in re.finditer(r'(?:^|\n)\s*(\d+|else) -> listOf\(', seg):
        idx = 0 if m.group(1) == "else" else int(m.group(1))
        if idx >= len(ORDEM_MOB): continue
        resto = seg[m.end():m.end()+1200]
        strs = re.findall(r'"((?:[^"\\]|\\.)*)"', resto)[:por]
        strs = [s.replace('\\"','"') for s in strs]
        if len(strs) == por and ORDEM_MOB[idx] not in out:
            out[ORDEM_MOB[idx]] = strs
        if len(out) == 12: break
    return out

hist_mob = when_mob("textosHistoriaInicio", 2)
hist_ds  = tabela_c(DS,  "HISTORIA_INICIO_TXT[N_SELECAO][2]={", ORDEM_MOB, 2)
hist_r36 = tabela_c(R36, "HISTORIA_INICIO_TXT[NCHAR+1][2]={", ORDEM_R36, 2)
fin_mob  = when_mob("textosEnding", 5)
fin_ds   = tabela_c(DS,  "ENDING_TXT[N_SELECAO][5]={", ORDEM_MOB, 5)
fin_r36  = tabela_c(R36, "FRASE_FINAL[NCHAR+1][5]={", ORDEM_R36, 5)

for c in ATIVOS:
    chk(hist_mob.get(c) == hist_ds.get(c) == hist_r36.get(c),
        "historia inicio igual nas tres: %s %r" % (c, hist_mob.get(c)))
    chk(fin_mob.get(c) == fin_ds.get(c) == fin_r36.get(c),
        "final igual nas tres: %s mob=%r ds/r36=%r" % (c, fin_mob.get(c), fin_ds.get(c)))

# baloes do final: quem fala + linhas
def falas_mob():
    seg = funcao_mob("falasCutscene")
    out = {}
    for m in re.finditer(r'(?:^|\n)\s*(\d+|else) -> listOf\(', seg):
        idx = 0 if m.group(1) == "else" else int(m.group(1))
        resto = seg[m.end():m.end()+700]
        pares = re.findall(r'(\d+) to listOf\("((?:[^"\\]|\\.)*)"(?:,\s*"((?:[^"\\]|\\.)*)")?\)', resto)[:2]
        if len(pares) == 2 and ORDEM_MOB[idx] not in out:
            out[ORDEM_MOB[idx]] = [(ORDEM_MOB[int(q)], [a, b]) for q, a, b in pares]
        if len(out) == 12: break
    return out

def falas_ds():
    i = DS.index("ENDING_FALAS[N_SELECAO][2]={")
    seg = DS[i:i+6000]
    pares = re.findall(r'\{(\d+),\{\"((?:[^"\\]|\\.)*)\",\"((?:[^"\\]|\\.)*)\"\}\}', seg)[:24]
    out = {}
    for k in range(12):
        out[ORDEM_MOB[k]] = [(ORDEM_MOB[int(pares[2*k+j][0])],
                              [pares[2*k+j][1], pares[2*k+j][2]]) for j in range(2)]
    return out

def falas_r36():
    i = R36.index("FINAL_REACAO_QUEM[NCHAR+1][2]={")
    seg = R36[i:i+400]
    quem = [(int(a), int(b)) for a, b in re.findall(r'\{(\d+),(\d+)\}', seg)][:12]
    j = R36.index("FINAL_REACAO_FALA[NCHAR+1][2][2]={")
    strs = strings_c(R36[j:], "FINAL_REACAO_FALA", 48)
    out = {}
    for k in range(12):
        out[ORDEM_R36[k]] = [(ORDEM_R36[quem[k][j]],
                              strs[4*k+2*j:4*k+2*j+2]) for j in range(2)]
    return out

fm, fd, fr = falas_mob(), falas_ds(), falas_r36()
for c in ATIVOS:
    chk(fm.get(c) == fd.get(c) == fr.get(c),
        "baloes final iguais nas tres: %s mob=%r ds=%r r36=%r" % (c, fm.get(c), fd.get(c), fr.get(c)))
    # quem fala: campeao primeiro, amigo depois, ninguem fora do elenco
    chk(fm[c][0][0] == c and fm[c][1][0] in ATIVOS and fm[c][1][0] != c,
        "quem fala no final de %s: %s" % (c, [q for q, _ in fm[c]]))

# corte: maior linha de historia/final (paineis medidos no codigo)
todas = [l for c in ATIVOS for l in hist_mob[c] + fin_mob[c]]
chk(max(len(l) for l in todas) <= 48,
    "maior linha historia/final %d chars (<=48): %r" %
    (max(len(l) for l in todas), max(todas, key=len)))
bal = [l for c in ATIVOS for _, ls in fm[c] for l in ls]
chk(max(len(l) for l in bal) <= 28,
    "maior linha de balao %d chars (<=28)" % max(len(l) for l in bal))

# clip de historia: os 11 ativos nas listas de inicio/final;
# interludio: lider os 11, proximo sem Sombra-chefao (entrada/idle)
for nome, src, padrao, ancora in [
    ("Mobile", MOB, r'lider == (\d+)', "fun desenharHistoriaInterludio"),
    ("3DS", DS, r'quem==(\d+)', "desenharHistoriaInicioTopo"),
]:
    seg = src[src.index(ancora):]
    lider = sorted(set(int(x) for x in re.findall(padrao, seg[:6000])))
    chk(all(ORDEM_MOB.index(c) in lider for c in ATIVOS),
        "%s interludio lider com clip historia dos 11: %s" % (nome, lider))

print("\nFALHAS %d" % len(falhas))
sys.exit(1 if falhas else 0)
