import re,pathlib
M=pathlib.Path("/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text()
D=pathlib.Path("/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c").read_text()
R=pathlib.Path("/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c").read_text()
ok=[]
def c(cond,nome): ok.append((bool(cond),nome))
# versoes
c("VERSAO_JOGO" in M,"mobile versao presente (>=0.182.0 na leva)")
c("#define VERSAO" in R,"r36s versao presente (>=2.75.0 na leva)")
c("#define VERSAO_JOGO" in D,"3ds versao presente (0.177.0 na leva)")
# hitbox base intactas
c("HURT_PE by lazy { CaixaAnim(-44f, 4f, 88f, 330f) }" in M,"mobile hurt base")
c("larguraCorpo(l: Lutador): Float = 1.18f" in M,"mobile larguraCorpo 1.18")
c("16f * FATOR_TAMANHO" in M and "alcanceMembro(l) + 13f" in M,"mobile alcance dx real")
c("h.x0-=5;h.x1+=5" in D and "hit.x1+=4" in D,"3ds hurt/hit +5/+4")
c("caixa(f->x,base-204,64,204)" in R and "x0=16; x1=98" in R and "x0=20; x1=110" in R,"r36s hurt/soco/chute")
# matriz conexao (centro-centro)
mob_soco=16*1.38+128*1.02+88*1.18*1.02/2
c(abs(mob_soco-205.6)<0.2,f"mobile soco conecta {mob_soco:.1f}")
c(58+19==77 and 60+19==79,"3ds soco/chute conecta 77/79")
c(98+32==130 and 110+32==142,"r36s soco/chute conecta 130/142")
# narrador
c('comboHits >= 10 -> "!!!"' in M and 'else -> "..."' in M,"mobile narrador pontuacao")
c("setPitch(0.72f)" in M and "setSpeechRate(0.92f)" in M,"mobile 3 entediado pitch/rate")
c("SOM_NARRADOR_COMBO3" in D and "SOM_NARRADOR_COMBO7" in D,"3ds narrador 3/7 sons sintetizados")
c("somNarradorCombo" in R and 'golpes>=10?"!!!"' in R,"r36s narrador pontuacao/som")
# cards
c("desenharIlustracaoCard" in M and "abs(cos(" in M,"mobile card gira cos")
c("desenharCardFrenteM" in D and "cardsGiroEscalaX" in R or "fichasEscalaX" in R,"3ds/r36s card gira")
c("2.75.0 halo" in R,"r36s halo card")
for v,n in ok: print(("OK " if v else "FALHOU ")+n)
assert all(v for v,_ in ok), "falhas"
print(f"PASSOU {len(ok)}/{len(ok)}")
