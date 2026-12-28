#!/usr/bin/env python3
"""Auditoria pausa/fim de luta/rounds/tempo (2026-12-27).

Regra canonica do tempo esgotado (declarada no 3DS 0.125.0 e
no R36S 2.06.0, com a CPU lendo o mesmo sinal):
  1v1 sem Sombra -> vida BRUTA decide;
  time (2v2/3v3) ou Sombra em campo -> FRACAO da barra decide.
Empate = igualdade na medida que vale (ninguem soma vitoria;
em time os dois saem; se os dois times acabam, empate).

Antes da correcao: Mobile decidia SEMPRE por fracao (inclusive
1v1: Batuta 66/132=50% perdia pra Piu 60/96=62,5% no celular e
vencia no 3DS/R36S) e o R36S decidia SEMPRE por vida bruta
(inclusive time/Sombra: fracoes iguais com maxhp diferentes
davam vencedor em vez de empate). A CPU dos dois lia o sinal
errado junto. Este teste prova pelos trechos-fonte + simulacao.
"""
import pathlib
import re
import sys

BASE = pathlib.Path.home() / "workspace"
M = (BASE / "jogo-luta-3ds/mobile/app/src/main/java/br/com/"
     "darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
D = (BASE / "jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R = (BASE / "r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")

falhas = []
total = 0


def ok(nome, cond):
    global total
    total += 1
    print(("OK   " if cond else "FALHA"), nome)
    if not cond:
        falhas.append(nome)


def trecho(src, ini, fim):
    a = src.find(ini)
    b = src.find(fim, a + 1) if a >= 0 else -1
    return src[a:b] if a >= 0 and b > a else ""


# ---------- simulacao da regra canonica ----------
def canonico(hp1, max1, hp2, max2, time_ou_sombra):
    if time_ou_sombra:
        f1, f2 = hp1 / max1, hp2 / max2
        return -1 if f1 == f2 else (0 if f1 > f2 else 1)
    return -1 if hp1 == hp2 else (0 if hp1 > hp2 else 1)


# Batuta 66/132 (50%) x Piu 60/96 (62,5%)
ok("sim 1v1 bruto: Batuta 66 vence Piu 60",
   canonico(66, 132, 60, 96, False) == 0)
ok("sim time fracao: Piu 62,5% vence Batuta 50%",
   canonico(66, 132, 60, 96, True) == 1)
ok("sim time fracao igual (66/132 x 48/96) = empate",
   canonico(66, 132, 48, 96, True) == -1)
ok("sim 1v1 bruto igual = empate",
   canonico(60, 132, 60, 96, False) == -1)
# 55/110=50% x 68/136,4=49,85%: fracao menor perde mesmo com
# vida bruta maior (68 > 55)
ok("sim Sombra fracao menor perde", canonico(55, 110, 68, 136.4, True) == 0)

# ---------- Mobile: fimDoRound + CPU ----------
fim_m = trecho(M, "private fun fimDoRound", "Movimentacao estilo KOF")
ok("Mobile fimDoRound existe", bool(fim_m))
ok("Mobile tempo: condicional time/Sombra x bruto 1v1",
   "tempoFracao" in fim_m and "formatoN > 1" in fim_m
   and "assombrado" in fim_m and "j1.vida > j2.vida" in fim_m)
ok("Mobile K.O. duplo = empate (vencedor null)",
   "koDuplo -> null" in fim_m)
ok("Mobile vitoria so fora da eliminacao e com vencedor",
   "vencedor != null && !ehEliminacao()) vencedor.vitorias++" in fim_m)
cpu_m = trecho(M, "private fun cpuRelogioRegime", "cpuRelogioFechamento")
ok("Mobile CPU le o mesmo sinal do tempo (bruto 1v1)",
   "formatoN > 1" in cpu_m and "assombrado" in cpu_m)

# ---------- 3DS: ja canonico (referencia) ----------
ok("3DS tempo condicional time/Sombra x bruto",
   "if(ehTime()||lut[0].assombrado||lut[1].assombrado)" in D
   and "fim=lut[0].hp==lut[1].hp?2:(lut[0].hp>lut[1].hp?0:1)" in D)
ok("3DS K.O. duplo fim=2 sem vitoria",
   "if(lut[0].hp<=0&&lut[1].hp<=0)fim=2" in D
   and "if(fim<2&&!ehTime())lut[fim].vitorias++" in D)
ok("3DS pausa nao abre no fim da luta",
   "down&KEY_START&&fase!=FASE_FIM_LUTA" in D)

# ---------- R36S: tempo + CPU ----------
ok("R36S tempo condicional time/Sombra x bruto",
   "lutaEmTime()||F[0].shadow||F[1].shadow" in R
   and "F[0].hp*F[1].maxhp" in R)
cpu_r = trecho(R, "static int cpuRelogioRegime", "cpuRelogioEscala")
ok("R36S CPU le o mesmo sinal do tempo (fracao time/Sombra)",
   "lutaEmTime()" in cpu_r and "shadow" in cpu_r)
ok("R36S K.O. duplo empate sem wins",
   "K.O. DUPLO!" in R and "vencedor=-1;" in R)
ok("R36S pausa nao abre no fim (START confirma)",
   "fase!=FASE_FIM" in R and "pausaAlterna()" in R)

# ---------- pausa / revanche / voltar (limpo) ----------
ok("Mobile pausa nao abre na fase 3 (fim)",
   '"pausa" -> if (fase != 3)' in M)
ok("Mobile revanche so na fase 3",
   '"denovo" -> {' in M and "if (fase != 3) return" in M)
ok("Mobile pausa congela a simulacao",
   "pausado || pvpPausaAmigo || pvpConexaoPerdida) return" in M)
ok("3DS revanche A / menu B no fim",
   "fase==FASE_FIM_LUTA" in D and "revanche / tentar a etapa de novo" in D)
ok("R36S fim confirma revanche / volta menu",
   "static void fimConfirma(void)" in R
   and "static void fimVoltaMenu(void)" in R)
ok("R36S pausa congela (atualizaLuta fora da pausa)",
   "if(pausa){" in R)
# rounds: melhor de 3 solo / eliminacao em time, empate nao trava
ok("Mobile empate em time: os dois saem, empate se times acabam",
   "idxEquipeJogador >= equipeJogador.size &&" in M
   and "-> 2" in trecho(M, "equipeVencedora = when", "campeao ="))
ok("3DS empate em time: os dois saem",
   "if(v==0||v==2)timeIdxCpu++;" in D
   and "if(v==1||v==2)timeIdxJog++;" in D)
ok("R36S empate em time: os dois saem",
   "equipeIdx[0]++; equipeIdx[1]++;" in R)
ok("tempo infinito nao decrementa (Mobile/3DS/R36S)",
   "tempoInfinito()" in M and "optTempo>0&&--tempoRound" in D
   and "timerF>0&&--timerF<=0" in R)

print(f"\n{total - len(falhas)}/{total} OK, FALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
