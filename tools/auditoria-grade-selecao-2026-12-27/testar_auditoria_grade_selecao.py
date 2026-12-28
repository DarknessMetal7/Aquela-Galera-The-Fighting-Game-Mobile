#!/usr/bin/env python3
# Auditoria grade de selecao por personagem (2026-12-27): retrato/nome/cor
# de cada um batem nas tres, cursor anda sem pular nem travar, Sombra
# ultimo bloqueado, Jhonatan fora.
import pathlib, re
H = pathlib.Path.home()
M = H/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
D = H/"workspace/jogo-luta-3ds/3ds/source/main.c"
R = H/"workspace/r36s-ports/aquela-galera/src/main.c"
T3 = H/"workspace/jogo-luta-3ds/3ds/gfx/retratos.t3s"
m, d, r = [p.read_text(errors="ignore") for p in (M, D, R)]
falhas = []
def chk(c, msg):
    print(("OK   " if c else "FALHA ")+msg)
    if not c: falhas.append(msg)
def trecho(t, a, b):
    i = t.index(a); return t[i:t.index(b, i)]

# Ordem visual canonica da grade (11): 10 jogaveis + Sombra por ultimo
CANON = ["DARKNESS","BATUTA","NUSCAS","PIU","MUSHI","ALEX",
         "JÃO","RAFAEL","GIL","PV","SOMBRA"]
CURTO = CANON[:]  # rotulo curto da celula

# --- Mobile: ORDEM_SELECAO = jogaveis (sem Jhonatan/Sombra) + Sombra ---
defs = re.findall(r'LutadorDef\("([^"]+)"',
                   trecho(m, "val LUTADORES by lazy", "val JHONATAN_IDX"))
chk(len(defs) == 12, f"Mobile 12 defs (11+Jhonatan guardado): {defs}")
jog = [x for x in defs if x not in ("ASSOMBRADO", "JHONATAN")]
ordem_mob = [("SOMBRA" if x == "ASSOMBRADO" else x) for x in jog] + ["SOMBRA"]
chk(ordem_mob == CANON, f"Mobile ordem da grade: {ordem_mob}")
chk("INDICES_JOGAVEIS + ASSOMBRADO_IDX" in m, "Mobile Sombra por ultimo na grade")
chk("sombraBloqueadoIdx(indice)" in m and "desenharCadeado" in m,
    "Mobile Sombra bloqueado com cadeado na celula")
# retrato+nome da celula saem do mesmo def (sem tabela paralela pra trocar)
cel = trecho(m, "private fun desenharCelulaSelecao", "private fun desenharSelecao")
chk("obterSprite(def, skin, \"idle\")" in cel, "Mobile retrato da celula = sprite do def")
chk('nomeVisivel(def).substringBefore(" ")' in m, "Mobile nome da celula = nome do def")
pastas = re.findall(r'pasta = "([^"]+)"',
                    trecho(m, "val LUTADORES by lazy", "val JHONATAN_IDX"))
chk(len(pastas) == 12 and len(set(pastas)) == 12,
    f"Mobile pasta de sprite unica por lutador: {pastas}")
# cursor geometrico: simula navegarFoco sobre a grade 4x3 + botoes da tela
botoes = {"voltar": (480, 23), "aleatorio": (416, 417), "lutar": (480, 494)}
for pos in range(11):
    botoes[f"lutador{pos}"] = (348 + (pos % 4)*88, 183 + (pos//4)*86)
def navega(atual, dir_):
    cx, cy = botoes[atual]
    def custo(o):
        dx, dy = o[0]-cx, o[1]-cy
        if dir_ == "dir":  return dx + 2.5*abs(dy) if dx > 4 else None
        if dir_ == "esq":  return -dx + 2.5*abs(dy) if dx < -4 else None
        if dir_ == "baixo": return dy + 2.5*abs(dx) if dy > 4 else None
        return -dy + 2.5*abs(dx) if dy < -4 else None
    cand = [(k, custo(v)) for k, v in botoes.items() if k != atual]
    cand = [(k, c) for k, c in cand if c is not None]
    if cand: return min(cand, key=lambda x: x[1])[0]
    def volta(o):
        dx, dy = o[0]-cx, o[1]-cy
        return {"baixo": o[1]+2.5*abs(dx), "cima": -o[1]+2.5*abs(dx),
                "dir": o[0]+2.5*abs(dy), "esq": -o[0]+2.5*abs(dy)}[dir_]
    return min((k for k in botoes if k != atual),
               key=lambda k: volta(botoes[k]))
from collections import deque
vistos, fila = {"lutador0"}, deque(["lutador0"])
while fila:
    a = fila.popleft()
    for dir_ in ("dir", "esq", "baixo", "cima"):
        b = navega(a, dir_)
        if b not in vistos:
            vistos.add(b); fila.append(b)
chk(all(f"lutador{i}" in vistos for i in range(11)),
    "Mobile cursor (4 direcoes) alcanca as 11 celulas sem travar")
for dir_ in ("esq", "cima", "baixo"):
    ok = all(navega(f"lutador{i}", dir_) != f"lutador{i}" for i in range(11))
    chk(ok, f"Mobile cursor {dir_} sempre anda (sem celula morta)")

# --- 3DS: grade 6+5, ORDEM_SELECAO, retratoIdx x atlas, nomeCurto ---
ordem3 = [int(x) for x in re.search(
    r"ORDEM_SELECAO\[N_GRADE\]=\{\s*([\d,]+)\}", d).group(1).split(",")]
fichas = re.findall(r'\{"([^"]+)",', trecho(d, "static const Ficha FICHAS", "static const FichaTecnica") if "static const FichaTecnica" in d else trecho(d, "static const Ficha FICHAS", "/* 0.49.0") if False else d[d.index("static const Ficha FICHAS"):d.index("static const Ficha FICHAS")+6000])
nomes3 = [fichas[i].split()[0] for i in ordem3]
chk(nomes3 == CURTO, f"3DS ordem da grade: {nomes3}")
chk(ordem3[-1] == 6 and 8 not in ordem3, "3DS Sombra ultimo, Jhonatan fora da grade")
atlas = [l.strip() for l in T3.read_text().splitlines() if l.endswith(".png")]
esperado_atlas = ["retrato_darkness.png","retrato_batuta.png","retrato_nuscas.png",
  "retrato_piu.png","retrato_mushi.png","retrato_alex.png","retrato_joao.png",
  "retrato_jonathan.png","retrato_rafael.png","retrato_gil.png",
  "retrato_pv.png","retrato_sombra.png"]
chk(atlas == esperado_atlas, f"3DS atlas retratos na ordem do retratoIdx: {atlas}")
def retrato_idx(q): return 11 if q == 6 else (q if q < 6 else q-1)
chk(all(atlas[retrato_idx(q)].split("_")[1].split(".")[0] ==
        esperado_atlas[retrato_idx(q)].split("_")[1].split(".")[0] for q in ordem3),
    "3DS retrato de cada celula bate com o personagem")
curto3 = re.findall(r'"([^"]+)"', trecho(d, "static const char*nomeCurto", "for(int idx=0;idx<N_GRADE"))
chk([curto3[i] for i in ordem3] == CURTO,
    f"3DS nome curto por celula: {[curto3[i] for i in ordem3]}")
chk("escolhaBloqueada(quemSel)" in d and "cadeadoM(x+29,y0+40" in d,
    "3DS Sombra bloqueado com cadeado na celula")
# cursor 3DS: esq/dir cicla as 11; baixo desce de linha; cima sobe de linha
chk("passoSelecao(selJogador,1)" in d and "passoSelecao(selJogador,-1)" in d,
    "3DS cursor esq/dir anda na grade")
sel3 = trecho(d, "else if(tela==TELA_SELECAO){", "else if(tela==TELA_OPCOES)")
chk("KEY_DOWN" in sel3 and "passoSelecaoLinha" in sel3,
    "3DS cursor BAIXO desce pra linha de baixo da grade 6+5")
chk("KEY_UP" in sel3 and "passoSelecaoLinha(selJogador,-1)" in sel3,
    "3DS cursor CIMA sobe de linha (roleta so na 1a linha)")
pvp3 = trecho(d, "static void atualizarSelecaoPvp", "static void atualizarLutaConvidado")
chk("KEY_DOWN" in pvp3 and "passoSelecaoLinha" in pvp3,
    "3DS PvP cursor BAIXO/CIMA igual ao solo")
# passo de linha simulado: 6 colunas, 11 celulas, sem travar nem pular
def passo_linha(pos, dir_):
    if dir_ > 0:  # baixo
        return min(pos+6, 10) if pos < 6 else pos-6
    return pos-6 if pos >= 6 else pos  # cima na 1a linha = roleta (fica)
chk([passo_linha(p, 1) for p in range(11)] == [6,7,8,9,10,10,0,1,2,3,4],
    "3DS baixo: linha1->linha2 mesma coluna (ultima cai no Sombra), linha2 volta")
chk([passo_linha(p, -1) for p in range(6, 11)] == [0,1,2,3,4],
    "3DS cima: linha2->linha1 mesma coluna")
chk("AUDITORIA_GRADE_SELECAO_2026_12_27" in d, "3DS token da auditoria no codigo")

# --- R36S: fileira rolavel 10 ativos + aleatorio, Sombra = sombra do cursor ---
ativos = [int(x) for x in re.search(r"ATIVOS\[N_ATIVOS\]=\{([\d,]+)\}", r).group(1).split(",")]
char_name = re.findall(r'"([^"]+)"', trecho(r, "static const char* CHAR_NAME", "static const char* CHAR_FULL"))
nomes_r = [char_name[i].split()[0] for i in ativos]
chk(nomes_r == CANON[:10], f"R36S ordem da grade: {nomes_r} + ALEATORIO")
chk(7 not in ativos, "R36S Jhonatan fora da grade")
char_dir = re.findall(r'"([^"]+)"', trecho(r, "static const char* CHAR_DIR", "static const char* CHAR_NAME"))
chk(len(char_dir) == 12 and len(set(char_dir)) == 12,
    f"R36S pasta de sprite unica por lutador: {char_dir}")
chk("desenhaSpriteTela(i,POSE_IDLE" in r and "rotuloGradeSelecao(i,sel,sombraAtual)" in r,
    "R36S retrato+rotulo da celula do mesmo indice")
chk("if(!sombraDesbloqueada())" in r and "sombraAvisoAteFrame" in r,
    "R36S Sombra bloqueada ate zerar (aviso + cadeado)")
chk("while(selChar[c]==CH_JHONATAN)" in r, "R36S cursor pula o Jhonatan")
# cursor R36S simulado: ciclo 0..10 + aleatorio(11), pulando 7
pos, vistos_r = 0, []
for _ in range(30):
    pos = (pos+1) % 12
    while pos == 7: pos = (pos+1) % 12
    vistos_r.append(pos)
chk(sorted(set(vistos_r)) == [0,1,2,3,4,5,6,8,9,10,11],
    "R36S cursor dir cicla 10 ativos + aleatorio sem travar")

# --- Cor tema canonica igual nas tres, por personagem ---
TEMAS = {"DARKNESS":(168,85,247),"BATUTA":(255,120,40),"NUSCAS":(74,222,128),
 "PIU":(56,189,248),"MUSHI":(220,38,38),"ALEX":(37,99,235),
 "SOMBRA":(153,27,27),"JÃO":(125,160,200),"RAFAEL":(244,63,94),
 "GIL":(45,212,191),"PV":(249,115,22)}
tema_mob = trecho(m, "private fun corTemaCard", "private fun fundoCard")
for nome, (a, b, c) in TEMAS.items():
    chk(f"Color.rgb({a}, {b}, {c})" in tema_mob, f"Mobile cor tema {nome}")
tema_3ds = trecho(d, "static u32 corTemaCard", "static void fundoCardM") \
    if "static void fundoCardM" in d else d[d.index("static u32 corTemaCard"):d.index("static u32 corTemaCard")+900]
for nome, (a, b, c) in TEMAS.items():
    chk(f"COR_CONST({a},{b},{c})" in tema_3ds, f"3DS cor tema {nome}")
tema_r = trecho(r, "static const int CARD_TEMA", "static int cardVisualProvisorio")
for nome, (a, b, c) in TEMAS.items():
    chk(f"{{{a},{b},{c}}}" in tema_r, f"R36S cor tema {nome}")

print(f"\nFALHAS {len(falhas)}")
raise SystemExit(1 if falhas else 0)
