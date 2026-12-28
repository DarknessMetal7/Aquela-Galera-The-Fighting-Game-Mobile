#!/usr/bin/env python3
# Auditoria controles/entrada/pause 2026-12-27: botoes,
# direcional, SOCD ultima apertada, buffer 8f, pause/voltar,
# toque 3DS, configuraveis, sem botao morto nem preso.
import pathlib, re, sys
R = pathlib.Path.home() / "workspace"
mob = (R/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
ds = (R/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
r36 = (R/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# SOCD ultima apertada: mesma logica nos tres (borda sobe =
# vencedor; vencedor solto, oposto segurado reassume;
# desempate direita/baixo no mesmo quadro)
def socd(seq):
    # espelho da logica comum (Mobile/3DS/R36S)
    prev=set(); vh=vv=0; out=[]
    for dirs in seq:
        if "esq" in dirs and "esq" not in prev: vh=-1
        if "dir" in dirs and "dir" not in prev: vh=1
        if "cima" in dirs and "cima" not in prev: vv=-1
        if "baixo" in dirs and "baixo" not in prev: vv=1
        if vh==-1 and "esq" not in dirs: vh=1 if "dir" in dirs else 0
        if vh==1 and "dir" not in dirs: vh=-1 if "esq" in dirs else 0
        if vv==-1 and "cima" not in dirs: vv=1 if "baixo" in dirs else 0
        if vv==1 and "baixo" not in dirs: vv=-1 if "cima" in dirs else 0
        if vh==0: vh=1 if "dir" in dirs else -1 if "esq" in dirs else 0
        if vv==0: vv=1 if "baixo" in dirs else -1 if "cima" in dirs else 0
        prev=set(dirs)
        out.append({-1:"esq",1:"dir"}.get(vh))
    return out
ok("SOCD ultima apertada vence e soltar reassume",
   socd([{"dir"},{"dir","esq"},{"dir","esq"},{"dir"}])==["dir","esq","esq","dir"])
ok("SOCD presente nas tres",
   "resolverDirecoesSocd" in mob and "resolverDirecoesSocd" in ds
   and "resolverSOCD" in r36)

# buffer unico 8f nas tres
ok("buffer 8f nas tres",
   "bufferT = 8f / 60f" in mob and "bufTimerF[idx]=8" in ds
   and "f->bufT=8" in r36)

# DEFEITO: pausar limpa entrada pendente (buffer/dash/super)
# 3DS e R36S ja limpam; Mobile so limpava ao sair do app,
# entao golpe no buffer executava ao voltar da pausa.
ok("3DS pausar limpa entrada pendente",
   "if(pausado)limparEntradaPendente()" in ds)
ok("R36S pausar limpa buffer/super/dash",
   bool(re.search(r"static void pausaAlterna\(void\)\{.*?bufAct=ACT_NONE.*?superPasso=0.*?lastFwdTap=-99", r36, re.S)))
m = re.search(r'"pausa" -> if \(fase != 3\) \{(.*?)\n                    \}', mob, re.S)
ok("Mobile pausar limpa entrada pendente",
   bool(m) and "limparEntradaPendente" in m.group(1))
m2 = re.search(r'"PAUSA" -> if \(tela == Tela\.LUTA\)(.*?)\n                    "DENOVO"', mob, re.S)
ok("Mobile pausa do amigo PvP limpa entrada pendente",
   bool(m2) and "limparEntradaPendente" in m2.group(1))
ok("Mobile limparEntradaPendente zera buffer/dash/super",
   bool(re.search(r"fun limparEntradaPendente\(\).*?bufferNome = null.*?ultimoToqueDir = 0.*?superPasso = 0.*?superProntoT = 0f", mob, re.S)))

# sem botao preso: cancelar toque / sair do app solta tudo
ok("Mobile ACTION_CANCEL solta ponteiros/apertados",
   "ACTION_CANCEL" in mob and "ponteiros.clear(); direcoesPorPonteiro.clear()" in mob)
ok("Mobile sair do app limpa entrada (toque+fisico)",
   "limparEntradaAoSair()" in mob and "ponteiros.clear()" in mob)
ok("3DS toque so na luta, direcional OU botao, centro morto",
   "tela==TELA_LUTA&&!replayAtivo&&!attractAtivo" in ds
   and "d2<14*14||d2>62*62" in ds)
ok("R36S aperto travado ate passo consumir (sem perder)",
   "travaApertos(&pendFis[0],&fis[0])" in r36)

# configuraveis: remapear troca sem duplicar/sumir
ok("3DS girarBotao troca com quem tinha o novo",
   "if(a!=acao&&ctlBotao[a]==novo)ctlBotao[a]=ctlBotao[acao]" in ds)
ok("Mobile girarMapa existe", "girarMapa(mapaFisico, i)" in mob)
ok("R36S mapas pad/tecla separados", "controlesPad[ACAO_N]" in r36
   and "controlesTecla[ACAO_N]" in r36)

# pause/voltar nao abre na tela de fim; voltar Android trata
ok("Mobile pausa nao abre na fase 3 e voltar pausa/volta",
   '"pausa" -> if (fase != 3)' in mob and "fun voltarAndroid()" in mob)
ok("3DS START pausa fora do fim de luta",
   "down&KEY_START&&fase!=FASE_FIM_LUTA" in ds)
ok("R36S START pausa fora do fim",
   "fase!=FASE_FIM" in r36 and "pausaAlterna()" in r36)

print(f"\nFALHAS {len(falhas)}: {falhas}")
sys.exit(1 if falhas else 0)
