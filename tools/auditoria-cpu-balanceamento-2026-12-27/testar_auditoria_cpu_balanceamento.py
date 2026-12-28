#!/usr/bin/env python3
"""Auditoria CPU/IA e balanceamento 2026-12-27 (host).
Canônico medido no R36S (simulação CPUxCPU 1.29.0): chefão
vida x1,24 / dano x1,16 do estilo copiado; energia inicial
igual (30). Mobile/3DS estavam x~1,55-1,6 / +25% (+energia 50
no Mobile) = parede maior que a medida de 94,8% do R36S."""
import pathlib, re, sys
H = pathlib.Path.home()
M = (H/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt").read_text(errors="ignore")
D = (H/"workspace/jogo-luta-3ds/3ds/source/main.c").read_text(errors="ignore")
R = (H/"workspace/r36s-ports/aquela-galera/src/main.c").read_text(errors="ignore")
ok = falhas = 0
def checa(nome, cond):
    global ok, falhas
    print(("OK  " if cond else "FALHA"), nome)
    ok += bool(cond); falhas += not cond
# dificuldade base 0/1/3/5 nas três
checa("base 0/1/3/5 mobile", "intArrayOf(0, 1, 3, 5)" in M)
checa("base 0/1/3/5 3ds", "DIFICULDADE_BASE[4]={0,1,3,5}" in D)
checa("base 0/1/3/5 r36s", "DIFICULDADE_BASE[4]={0,1,3,5}" in R)
# chefão canônico
checa("r36s chefao 1.24/1.16", "CHEFAO_HP_MUL 1.24f" in R and "CHEFAO_DMG_MUL 1.16f" in R)
checa("mobile chefao vida estilo x1.24", "l.def.vidaMax * 1.24f" in M and "forte) 170f" not in M)
checa("mobile chefao dano x1.16", "atacante.chefeForte) 1.16f" in M)
checa("mobile chefao energia inicial 30 igual", "l.energia = 30f" in M and "if (forte) 50f" not in M)
checa("mobile sombra jogavel vida do estilo", "else l.def.vidaMax" in M or "else LUTADORES[l.estiloIdx].vidaMax" in M)
checa("3ds chefao vida estilo x1.24", D.count("hpMax*124/100") >= 2 and "*8/5" not in D)
checa("3ds chefao dano x1.16", "(dano*116+50)/100" in D and "(dano*5+3)/4" not in D)
# energia/dano base iguais: super 70 nas três (custo canônico)
checa("super 70 mobile", bool(re.search(r"SUPER_CUSTO\s*=\s*70|superCusto\s*=\s*70", M)) or "70f" in M)
print(f"\n{ok} OK, FALHAS {falhas}")
sys.exit(1 if falhas else 0)
