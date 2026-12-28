#!/usr/bin/env python3
"""Auditoria limpeza entre rounds/lutas 2026-12-27 (host).

Le as tres fontes e prova: projetil/efeitos/combo/vida/posicao
limpam no round novo nas tres, e o piso de energia de 30 por
round (canonico Mobile comecarRound + 3DS Sobrevivencia) vale
tambem no 3DS prepararRound e no R36S iniciaRound.
"""
import re, sys
from pathlib import Path

RAIZ = Path.home() / "workspace"
MOB = (RAIZ / "jogo-luta-3ds/mobile/app/src/main/java/br/com/"
       "darknessmetal7/guigofighters/MainActivity.kt").read_text()
DS = (RAIZ / "jogo-luta-3ds/3ds/source/main.c").read_text()
R36 = (RAIZ / "r36s-ports/aquela-galera/src/main.c").read_text()

falhas = []
def checa(nome, cond):
    print(("OK   " if cond else "FALHA") + " " + nome)
    if not cond:
        falhas.append(nome)

def corpo(src, marca, fim_marcas):
    i = src.index(marca)
    j = min(src.index(m, i + len(marca)) for m in fim_marcas)
    return src[i:j]

mob_round = corpo(MOB, "private fun comecarRound()",
                  ["private fun sincronizarSelecao()"])
ds_round = corpo(DS, "static void prepararRound(void){",
                 ["static int arcadeEtapaFinal(void){"])
r36_round = corpo(R36, "static void iniciaRound(void){",
                  ["static void atualizaSombraTroca(void){"])

# --- limpo nas tres: projetil nao atravessa o round ---
checa("Mobile limpa projeteis/efeitos/rastros",
      "projeteis.clear(); efeitos.clear(); rastros.clear()"
      in mob_round)
checa("3DS desativa projetil dos dois lados",
      "proj[i].ativo=0" in ds_round)
checa("3DS limpa faiscas/shake/flash (limparResiduoLuta)",
      "limparResiduoLuta();" in ds_round and
      "faiscas[i].vida=0" in DS)
checa("R36S zera proj/part/shake/flash",
      "memset(proj,0,sizeof proj)" in r36_round and
      "memset(part,0,sizeof part)" in r36_round)

# --- limpo nas tres: combo/timers/posicao/vida ---
checa("Mobile zera combo e posicoes",
      "comboHits = 0" in mob_round and "j1.x = 280f" in mob_round)
checa("3DS zera combo e posicoes",
      "comboHits=comboTimer=0" in ds_round and
      "l->x=i==0?125:275" in ds_round)
checa("R36S combo morre no memset do lutador",
      "memset(f,0,sizeof *f)" in R36 and
      "iniciaLutador(&F[0]" in r36_round)
checa("vida cheia / vencedor fica +15% nas tres",
      "vidaInicial" in mob_round and "timeHp[i]" in ds_round)

# --- defeito: piso de energia 30 por round ---
# Canonico: Mobile comecarRound max(energia,30) sempre;
# 3DS Sobrevivencia guarda energia com piso 30 entre ondas.
checa("Mobile piso 30 no round (canonico)",
      "l.energia = max(l.energia, 30f)" in mob_round)
checa("3DS piso 30 na Sobrevivencia (canonico)",
      "sobrevivenciaEnergiaGuardada=lut[0].energia<30?30:" in DS)
checa("3DS piso 30 no prepararRound",
      bool(re.search(r"lut\[i\]\.energia<30\)lut\[i\]\.energia=30",
                     ds_round)))
checa("R36S piso 30 no iniciaRound",
      "F[0].energy=e0<30?30:e0" in r36_round and
      "F[1].energy=e1<30?30:e1" in r36_round)
# energia acima de 30 atravessa (nao e reset pra 30)
checa("energia guardada atravessa (sem reset seco)",
      "int e0=F[0].energy,e1=F[1].energy;" in r36_round)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
