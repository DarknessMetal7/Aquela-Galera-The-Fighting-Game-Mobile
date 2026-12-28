#!/usr/bin/env python3
"""Auditoria selecao/modos/dificuldade 2026-12-27: le o fluxo REAL das
tres versoes (Mobile .kt, 3DS main.c, R36S main.c) e confere: menu
canonico 10 na mesma ordem, grade 11 com Sombra por ultimo e Jhonatan
fora, dificuldade DEPOIS do modo (Arcade/VS CPU/Sobrevivencia; Treino/
Desafios direto; PvP sem), 4 dificuldades base 0/1/3/5, escada com
Darkness penultimo e Sombra ultimo, roleta/sorteio e boneco do treino
nunca caindo no Sombra bloqueado, textos de menu sem contagem errada.
Somente leitura."""
import os, re
RAIZ = os.path.expanduser("~/workspace")
KT = open(f"{RAIZ}/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read()
C3 = open(f"{RAIZ}/jogo-luta-3ds/3ds/source/main.c").read()
CR = open(f"{RAIZ}/r36s-ports/aquela-galera/src/main.c").read()
falhas = []
def confere(nome, cond, detalhe=""):
    print(("OK  " if cond else "FALHA"), nome, detalhe)
    if not cond: falhas.append(nome)

MENU = ["ARCADE","VS","TREINO","DESAFIOS","SOBREVIVÊNCIA","REPLAYS",
        "PONTUAÇÕES","FICHAS","OPÇÕES","CRÉDITOS"]
for nome, src, padrao in (
    ("Mobile", KT, r'val opcoesMenu = listOf\((.*?)\)'),
    ("3DS", C3, r'const char\*itens\[10\]=\{(.*?)\};'),
    ("R36S", CR, r'MENU_ITENS\[10\]=\{(.*?)\};')):
    m = re.search(padrao, src, re.S)
    itens = re.findall(r'"([^"]+)"', m.group(1)) if m else []
    confere(f"{nome} menu canonico 10 mesma ordem", itens == MENU, str(itens))

# Grade 11: Mobile ORDEM = jogaveis (sem Jhonatan) + Sombra; 3DS idem
confere("Mobile grade 11 Sombra ultimo Jhonatan fora",
        "INDICES_JOGAVEIS + ASSOMBRADO_IDX" in KT and
        "it != ASSOMBRADO_IDX && it != JHONATAN_IDX" in KT)
m = re.search(r"ORDEM_SELECAO\[N_GRADE\]=\{\s*([\d,]+)\}", C3)
confere("3DS grade 11 Sombra ultimo Jhonatan fora",
        m and m.group(1) == "0,1,2,3,4,5,7,9,10,11,6" and "#define N_GRADE 11" in C3,
        m.group(1) if m else "?")
# R36S: 10 ativos + celula aleatorio; Sombra e a sombra do cursor (Y),
# travada ate zerar -- mesma trava, controle diferente (declarado)
confere("R36S grade 10 ativos + aleatorio, Jhonatan fora",
        "ATIVOS[N_ATIVOS]={0,1,2,3,4,5,6,8,9,10}" in CR and
        "while(selChar[c]==CH_JHONATAN)" in CR)
confere("R36S Sombra travada ate zerar",
        "if(!sombraDesbloqueada())" in CR and
        "selShadow[0]=selShadow[1]=0;" in CR)
confere("3DS trava central Sombra+Jhonatan",
        "return escolha==IDX_JHONATAN||" in C3 and
        "(escolha==IDX_ASSOMBRADO&&!sombraLiberado())" in C3)
confere("Mobile trava Sombra bloqueado",
        "idx == 6 && !sombraLiberado()" in KT)

# Dificuldade depois do modo, antes da selecao
confere("Mobile Arcade formato->dificuldade",
        "modo = Modo.ARCADE\n                                dificuldadeDestino = 0\n                                tela = Tela.DIFICULDADE" in KT)
confere("Mobile VS CPU formato->dificuldade, PvP sem",
        "modo = Modo.VERSUS\n                                dificuldadeDestino = 1\n                                tela = Tela.DIFICULDADE" in KT and
        "modo = Modo.PVP" in KT)
confere("Mobile Sobrevivencia menu->dificuldade",
        "dificuldadeDestino = 2\n                            tela = Tela.DIFICULDADE" in KT)
confere("Mobile Treino/Desafios direto pra selecao",
        KT.count("modo = Modo.TREINO") >= 2 and
        "prepararSelecao()" in KT)
confere("3DS dificuldade etapa2 Arcade/VS/Sobrevivencia",
        "if(formatoArcade){difDestino=0;formatoEtapa=2;}" in C3 and
        "else difDestino=1,formatoEtapa=2;" in C3 and
        "difDestino=2;formatoEtapa=2;tela=TELA_FORMATO;" in C3)
confere("R36S dificuldade Arcade/VS/Sobrevivencia",
        "abreDificuldade(MODO_ARCADE,0,1)" in CR and
        "abreDificuldade(vsFormato>1?MODO_EQUIPE:MODO_VSCPU,0,1)" in CR and
        "abreDificuldade(MODO_SOBREVIVENCIA,0,0)" in CR)
for nome, src in (("Mobile", KT), ("3DS", C3), ("R36S", CR)):
    confere(f"{nome} 4 dificuldades base 0/1/3/5",
            ("intArrayOf(0, 1, 3, 5)" in src or
             "DIFICULDADE_BASE[4]={0,1,3,5}" in src or
             re.search(r"\{0,1,3,5\}", src) is not None) and
            "SOMBRA" in src)

# Escada: Darkness penultimo, Sombra ultimo/chefao
confere("Mobile escada ancora Darkness + chefao",
        "if (ultima) time.add(DARKNESS_IDX)" in KT and
        "List(formatoN) { ASSOMBRADO_IDX }" in KT)
confere("3DS escada Darkness penultimo",
        "arcadeOrdem[k++]=IDX_DARKNESS;" in C3 and
        "arcadeTimesCpu[etapa][tamTime-1]=IDX_DARKNESS;" in C3)
confere("R36S escada Darkness penultimo + chefao",
        "arcadeOrdem[j++]=0; /* Darkness penultimo, fixo */" in CR and
        "arcadeTimeCpu[e][tam-1]=0; /* Darkness */" in CR)

# Roleta/sorteio nunca para no bloqueado; boneco do treino idem
confere("3DS roleta re-sorteia bloqueado",
        "while((ehTime()&&jaNoTimeJog(selJogador))||\n      escolhaBloqueada(selJogador));" in C3)
confere("R36S aleatorio sorteia so ativos",
        "selChar[c]=sorteiaLutador(mascara);" in CR and
        "if(ehAtivo(i)&&!(mascaraExclui&(1<<i))) livres++;" in CR)
m = re.search(r"val sorteado = ORDEM_SELECAO\.filter \{(.*?)\}\.random\(\)", KT, re.S)
confere("Mobile roleta final exclui Sombra bloqueado",
        m and "sombraBloqueadoIdx" in m.group(1),
        (m.group(1).strip()[:80] if m else "?"))
confere("Mobile giro da roleta pula bloqueado",
        "selCpu = outroLutadorLivre(selCpu)" in KT and
        re.search(r"selJogador =\s*outroLutadorLivre\(selJogador\)", KT) is not None)
confere("Mobile boneco treino pula bloqueado",
        "selCpu = outroLutadorLivre(selCpu)\n                        somMenu(\"mover\")" in KT)

# Textos de menu: sem contagem errada (11 jogaveis, nao 12)
confere("Mobile desc Arcade sem 'todos os 12'",
        '"todos os 12' not in KT)
confere("3DS/R36S desc Arcade sem contagem errada",
        "todos os 12" not in C3 and "todos os 12" not in CR)

print(f"\nFALHAS {len(falhas)}: {falhas}")
raise SystemExit(1 if falhas else 0)
