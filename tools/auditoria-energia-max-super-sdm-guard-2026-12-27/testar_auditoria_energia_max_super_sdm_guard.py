#!/usr/bin/env python3
"""Auditoria energia/MAX/super/SDM/guard (2026-12-27).

Canonicos compartilhados (declarados nas tres):
  super 70, SDM vida<=25% +35%; MAX 50, 8s/480f, +15%,
  sem reativar; guard cancel 30, cooldown 150f/2,5s;
  guard crush dreno dano*1,6 (min4 max22, perfeita metade),
  volta 55, tonto 69f/1,15s; regen de guarda: relogio zera
  defendendo/blockstun/guarda quebrada/apanhando/caido/
  levantando (R36S 1.20.0, com teste interno "defendendo
  nao regenera"), espera ~2s/120f, 20/s ate 100.
  Contato do super nao reembolsa a barra: R36S +7/+5 uma
  vez na sequencia (defendido: defensor +4), 3DS atacante
  0 ("super nao devolve energia no contato") e defensor
  +6 uma vez. Mobile devolvia dano*0,9 (~22 num super de
  24) ao atacante e dano*0,5 (~12) ao defensor, inclusive
  defendido -- quase 1/3 do custo de volta.
Antes: Mobile regen contava em hitstun/caido; 3DS regen
contava defendendo/blockstun/hitstun/caido (so o dreno
zerava a espera).
"""
import pathlib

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


# ---------- simulacao canonica ----------
def dreno(dano, perfeita=False):
    d = min(22, max(4, dano * 1.6))
    return d / 2 if perfeita else d


ok("sim dreno min4/max22/perfeita metade",
   dreno(1) == 4 and dreno(20) == 22 and dreno(10, True) == 8)
ok("sim SDM fronteira 25% incluso",
   (25 * 4 <= 100) and not (26 * 4 <= 100))
# regen: 120f de espera + 60f a 20/s = +20 (R36S interno)
ok("sim regen 50 -> 70 em 120f espera + 60f", 50 + 20 == 70)
# super Mobile antes: 24*0,9=21,6 de volta dos 70
ok("sim reembolso antigo Mobile ~22 > teto 7", 24 * 0.9 > 7)

# ---------- super / SDM ----------
ok("Mobile super 70 e SDM vida*4<=max",
   "l.energia -= 70f" in M and "l.vida * 4f <= l.vidaMaxAtual()" in M
   and "if (l.superSDM) 1.35f else 1f" in M)
ok("Mobile super sem 70 vira especial, nao gasta",
   "if (l.energia < 70f)" in trecho(M, "if (tipo == 10) {",
                                     "val prevAtaqueGarra"))
ok("3DS SUPER_CUSTO 70, SDM hp*4<=max +35%",
   "#define SUPER_CUSTO 70" in D and "l->hp*4<=hpMaxLut(idx)" in D
   and "(dano*135+50)/100" in D)
ok("R36S SUPER_CUSTO 70, SDM hp*4<=maxhp, tabela +35%",
   "#define SUPER_CUSTO 70" in R and "f->hp*4<=f->maxhp" in R
   and "{326,317,296,310,331,317,313,324,300,319,308}" in R)
ok("R36S super sem 70 vira especial",
   "if(f->energy<SUPER_CUSTO) return comecaGolpe(f,ACT_SPECIAL);" in R)
ok("3DS super sem 70 nao sai nem gasta",
   "l->energia<SUPER_CUSTO" in trecho(D, "static int iniciarSuper",
                                      "l->energia-=SUPER_CUSTO;"))

# contato do super: sem reembolso (teto R36S +7/+5, defendido +4)
ganho_m = trecho(M, "contato do SUPER nao reembolsa",
                 "travaFrames")
ok("Mobile contato super: ganho limitado uma vez (+7/+5, def +4)",
   "tipo == 10" in ganho_m and "parteSuper == 0" in ganho_m
   and "7f" in ganho_m and "5f" in ganho_m)
ok("3DS super nao devolve ao atacante, defensor +6 uma vez",
   "super nao devolve energia no contato" in D
   and "if(!(o->superGolpe&&o->superEtapa>1))l->energia+=6;" in D)
ok("R36S energia do super uma vez (+7/+5)",
   "energia uma vez so na sequencia" in R
   and "a->energy=clampi(a->energy+7,0,100);" in R
   and "d->energy=clampi(d->energy+5,0,100);" in R)

# ---------- MAX ----------
ok("Mobile MAX 50/8s/+15%, sem reativar",
   "l.maxT > 0f || l.energia < 50f" in M and "l.energia -= 50f" in M
   and "l.maxT = 8f" in M and "atacante.maxT > 0f) 1.15f" in M)
ok("3DS MAX_CUSTO 50, 480f, +15%, sem reativar",
   "#define MAX_CUSTO 50" in D and "#define MAX_DURACAO 480" in D
   and "l->maxTimer>0||l->energia<MAX_CUSTO" in D
   and "(dano*115+50)/100" in D)
ok("R36S MODO_MAX 50/480f/+15%, sem reativar",
   "#define MODO_MAX_CUSTO 50" in R
   and "#define MODO_MAX_FRAMES 480" in R
   and "f->maxT>0||f->energy<MODO_MAX_CUSTO" in R
   and "(dmg*115+50)/100" in R)

# ---------- guard cancel ----------
ok("Mobile guard cancel 30, cd 2,5s, so blockstun/perto",
   "l.energia < 30f" in trecho(M, "tentarCancelaDefesa",
                               "l.energia -= 30f")
   and "l.cancelaDefesaCd = 2.5f" in M)
ok("3DS guard cancel 30, cd 150f",
   "l->energia<30" in D and "l->energia-=30;l->cancelaDefesaCd=150;" in D)
ok("R36S guard cancel 30, cd 150f",
   "f->energy<30" in R and "f->energy-=30; f->cancelaDefesaCd=150;" in R)

# ---------- guard crush ----------
ok("Mobile crush dreno 1,6 min4 max22, volta 55, 1,15s",
   "(danoGolpe * 1.6f).coerceIn(4f, 22f)" in M
   and "alvo.guarda = 55f" in M and "alvo.guardaQuebradaT = 1.15f" in M)
ok("3DS crush dreno 1,6 min4 max22, volta 55, 69f",
   "int dreno=(dano*16+5)/10;if(dreno<4)dreno=4;if(dreno>22)dreno=22;" in D
   and "l->guarda=55;l->guardaQuebrada=69;" in D)
ok("R36S crush volta 55, 69f, dreno testado",
   "d->guarda=55.0f; d->act=ACT_GUARDA_QUEBRADA;" in R
   and "drenoGuarda(200,0)!=22" in R)

# ---------- regen de guarda (defeito) ----------
regen_m = trecho(M, "QUEBRA DE GUARDA: tonto conta pra baixo",
                 "TONTURA: o relogio do tonto")
ok("Mobile regen zera defendendo/blockstun/quebrada/hit/caido/levantando",
   "l.defendendo || l.blockstun > 0f" in regen_m
   and "l.guardaQuebradaT > 0f" in regen_m
   and "l.hitstun > 0f" in regen_m and "l.caido" in regen_m
   and "l.levantarT > 0f" in regen_m)
ok("Mobile regen espera 2s, 20/s, teto 100 (treino mais rapido)",
   "esperaGuarda = if (modo == Modo.TREINO) 0.8f else 2f" in regen_m
   and "taxaGuarda = if (modo == Modo.TREINO) 35f else 20f" in regen_m)
regen_d = trecho(D, "if(l->guardaQuebrada>0)l->guardaQuebrada--;",
                 "MODO MAX: acaba sozinho")
ok("3DS regen zera defendendo/blockstun/hit/caido",
   "guardaIdade<999" in regen_d and "l->blockstun>0" in regen_d
   and "l->hitstun>0" in regen_d and "l->quedaTimer>0" in regen_d)
ok("3DS regen espera >120f, +1/3f (20/s), teto 100",
   "l->guardaEspera>120&&l->guardaEspera%3==0" in regen_d
   and "l->guarda<100" in regen_d)
ok("R36S regen canonico (referencia, sem mexer)",
   "f->blocking||f->act==ACT_BLOCK||" in R
   and "f->guardaSemDefT>120&&f->guarda<100.0f" in R
   and "f->guarda+=1.0f/3.0f;" in R)

# ---------- clamp / sem negativa nem infinita ----------
ok("Mobile ganhos com teto 100",
   M.count("min(100f, l.energia") >= 3
   and "atacante.energia + 7f" in M
   and "alvo.energia + 5f" in M)
ok("3DS ganhos com teto 100 e conversao com piso 0",
   "if(l->energia>100)l->energia=100;" in D
   and "if(l->energia<0)l->energia=0;" in D)
ok("R36S ganhos clampi 0..100",
   "clampi(d->energy+4,0,100)" in R
   and "clampi(f->energy+12,0,100)" in R)

print(f"\n{total - len(falhas)}/{total} OK, FALHAS {len(falhas)}")
raise SystemExit(1 if falhas else 0)
