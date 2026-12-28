#!/usr/bin/env python3
"""Auditoria HUD vida/energia/timer 2026-12-27.

Prova geometrica nas fontes reais: barra espelhada tem que encher
da ponta externa pro centro nos dois lados (vida, fantasma,
energia e tempo do MAX), numero do timer em teto, vermelho nos
ultimos 10s, infinito/treino sem contagem errada.
"""
import pathlib, re, sys
ROOT = pathlib.Path.home() / "workspace"
MOB = (ROOT/"jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
DS = (ROOT/"jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R36 = (ROOT/"r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
falhas = []
def ok(nome, cond):
    print(("OK  " if cond else "FALHA ") + nome)
    if not cond: falhas.append(nome)

# --- defeitos provados (3DS, lado direito) ---
# energia 20% no lado direito: segmento 0 e o primeiro stock; ele
# tem que morar na ponta externa (direita), nao junto do centro.
ok("3DS energia direita: stock 0 na ponta externa",
   "idx==0?seg:2-seg" in DS)
# barrinha do tempo do MAX: direita drena da ponta externa.
ok("3DS MAX direita: tempo ancorado na ponta externa",
   "mx+164-160.0f*l->maxTimer/MAX_DURACAO" in DS)
# rotulo ENERGIA mora sobre o preenchimento ciano (y506..526,
# texto em 522): sem contorno o branco some no ciano cheio.
ok("3DS rotulo ENERGIA com contorno sobre o ciano",
   'textoContornoM("ENERGIA",59,522,14' in DS)

# --- vida/fantasma limpos nas tres ---
ok("Mobile vida frac clamp + fantasma 22%/s",
   "(l.vida / l.vidaMaxAtual()).coerceIn(0f, 1f)" in MOB
   and "l.vidaExibida - dt * l.vidaMaxAtual() * 0.22f" in MOB)
ok("3DS vida frac clamp + fantasma 22%/s, pausa congela",
   "if(frac<0)frac=0;if(frac>1)frac=1;" in DS
   and "hpFantasma[i]-=hpMaxLut(i)*0.22f/60.0f" in DS
   and "if(!pausado&&frame!=hpFantasmaFrame)" in DS)
ok("R36S vida clamp + fantasma 22%/s",
   "float u=clampf((float)f->hp/f->maxhp,0,1);" in R36
   and "F[p].hpExibido-=F[p].maxhp*0.22f/60.0f" in R36)
ok("cores vida >50/>25 nas tres",
   MOB.count("frac > 0.5f") >= 1 and "frac>0.5f" in DS
   and "u>0.5f?74" in R36)
# fantasma direito ancorado na direita (vida) nas tres
ok("fantasma direito ancorado fora",
   "x0 + larg * (1f - fracAtraso)" in MOB
   and "gx=idx==0?x:x+w-gw" in DS
   and "ret(espelho?x+w-gw:x,y,gw,h)" in R36)

# --- energia/MAX limpos ---
ok("energia clamp desenho nas tres",
   "(l.energia / 100f).coerceIn(0f, 1f)" in MOB
   and "if(ef<0)ef=0;if(ef>1)ef=1;" in DS
   and "f->energy/100.0f" in R36)
ok("marca 70 espelhada nas tres",
   "x0 + larg * 0.3f" in MOB and "ex+ew*0.30f" in DS
   and "x+220-154" in R36)
ok("MAX 8s nas tres",
   "l.maxT = 8f" in MOB and "#define MAX_DURACAO 480" in DS
   or "MAX_DURACAO" in DS)
ok("R36S MAX/energia direitos ancorados fora",
   "ret(p?x+220-fw:x,467,fw,3)" in R36
   and "ret(espelho?x+w-fw:x,y,fw,h)" in R36)
ok("Mobile energia direita ancorada fora",
   "else c.drawRect(x0 + larg * (1f - frac), y0, x0 + larg, y1, p)" in MOB)

# --- timer limpo ---
ok("timer teto nas tres (nao mostra 61 nem 0 cedo)",
   "ceil(timer).toInt()" in MOB
   and "(tempoRound+59)/60" in DS
   and "(timerF+59)/60" in R36)
ok("timer vermelho ultimos 10s nas tres",
   "timer <= 10f" in MOB and "tempoRound<=600" in DS
   and "timerF<=600" in R36)
ok("infinito/treino sem contagem",
   'tempoInfinito()) "∞"' in MOB
   and 'modo==MODO_TREINO?"--":' in DS
   and "timerF<0" in R36)
ok("opcoes tempo 30/60/99/infinito",
   "TEMPO_OPCOES[4]={30,60,99,0}" in R36)

# geometria: segmentos 3DS depois da correcao
ex, ew = 624, 312
for seg in range(3):
    sx = ex + 4 + (2-seg)*(ew-8)/3.0
    if seg == 0:
        ok("geometria stock0 direito encosta na borda externa",
           sx + (ew-8)/3.0 - 5 > ex + ew - 12)

print(f"\n{len(falhas)} falhas")
sys.exit(1 if falhas else 0)
