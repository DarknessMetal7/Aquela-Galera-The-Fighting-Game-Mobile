#!/usr/bin/env python3
"""Auditoria save/Sombra 2026-12-27: checagens estaticas nas 3 versoes.
Nao prova aparelho; prova as guardas no codigo atual."""
import pathlib, re, sys
M = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read_text(errors='ignore')
D = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c').read_text(errors='ignore')
R = pathlib.Path('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c').read_text(errors='ignore')
falhas = []
def ok(nome, cond):
    print(('OK   ' if cond else 'FALHA'), nome)
    if not cond: falhas.append(nome)
# Mobile
ok('mobile: sombraLiberado = arcadeZeradas>0', 'private fun sombraLiberado(): Boolean =\n        arcadeZeradas > 0' in M)
ok('mobile: campeao so Arcade+chefao fora attract/sobrevivencia', 'campeao = modo == Modo.ARCADE && chefeAtivo &&' in M and '!sobrevivenciaAtivo' in M)
ok('mobile: zerada 1x por campanha (trava)', '!zeradaContadaNestaCampanha' in M)
ok('mobile: soma global+slot ativo+card na mesma escrita', 'slotsZeradas[slotAtivo] =' in M and 'slotsCards[slotAtivo] =' in M and 'salvarZeradas()' in M)
ok('mobile: carregar slot nunca diminui global', 'if (zeradasSlot > arcadeZeradas)' in M)
ok('mobile: cards uniao global+slots na abertura', 'cardsDesbloqueados =\n                    cardsDesbloqueados or slotsCards[i]' in M)
ok('mobile: autosave ao irPara(MENU) com bandeira do final', 'if (nova == Tela.MENU)\n            salvarJogoAutomaticamente()' in M and 'salvarAoVoltarMenuPendente = true' in M)
ok('mobile: 3 slots nas opcoes', '"Carregar jogo salvo · Slot ${i + 1}"' in M)
# 3DS
ok('3ds: sombraLiberado = zeradasArcade>0', 'static int sombraLiberado(void){return zeradasArcade>0;}' in D)
ok('3ds: registrar so Arcade etapa final vencedor, 1x', 'if(zeradaRegistrada||attractAtivo||replayAtivo)return;' in D and 'if(modo!=MODO_ARCADE||arcadeIdx<arcadeTotal)return;' in D)
ok('3ds: global monotonico maior dos slots', 'if(maior>zeradasArcade)zeradasArcade=maior;' in D)
ok('3ds: cards uniao monotonica, sem Jhonatan', 'cardsLiberados|=uniao; /* nunca relocka */' in D and 'timeJog[i]!=IDX_JHONATAN' in D)
ok('3ds: autosave na transicao pro menu, pendencia fica se SD falhar', 'aoVoltarMenuPrincipal(); /* 0.147.0 salvar automatico */' in D and 'salvarAutoPendente=1;' in D)
ok('3ds: carregar slot nao reseta global', 'resetProgressoSlot(); /* vazio = comeca do zero */' in D and 'sombraLiberadaAgora=0; /* 0.149.0 global fica */' in D)
# R36S
ok('r36s: sombraDesbloqueada = zeradasArcade>0', 'static int sombraDesbloqueada(void){ return zeradasArcade>0; }' in R)
ok('r36s: registrar so Arcade ultima etapa vencedor, 1x', 'if(modo!=MODO_ARCADE||attractAtivo||simDif>=0) return 0;' in R and 'if(zeradaRegistradaCorrida) return 0;' in R)
ok('r36s: carregar slot nunca diminui/relocka', 'zeradasArcade=maior; /* nunca diminui, nunca relocka */' in R)
ok('r36s: cards uniao sessao+slots, sem Jhonatan', 'cardsUne(cardsLiberados,cardsSessao);' in R and 'if(idx!=CH_JHONATAN) cardsLiberados[idx]=1;' in R)
ok('r36s: autosave armado ao zerar/final e consumido no menu', 'salvarAoVoltarMenu=1; /* 2.29.0 salva ao voltar ao menu */' in R and 'salvaAutomaticoAoVoltarMenu();' in R)
print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
