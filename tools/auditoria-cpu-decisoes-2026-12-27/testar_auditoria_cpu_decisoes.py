#!/usr/bin/env python3
"""Auditoria decisões da CPU 2026-12-27 (host, simulação).

Cenários:
1. Projétil já passou da CPU (atrás, afastando): não pode
   disparar defesa inútil repetida. R36S/3DS leem direção;
   Mobile só lia distância.
2. Super dos novos: faixa de decisão = canônica R36S x1,5
   (conversão exata dos seis principais no Mobile). Sem
   faixa própria, Jão/Rafael/Gil/PV caíam na do Darkness
   (105..345): não soltavam de perto onde conecta e
   soltavam de longe onde o avanço+alcance não chega.
3. Limpos: antiaéreo uma decisão por pulo, super espaçado
   com energia>=70 e alvo alcançável, recuo no canto
   descontado nas três.
"""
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

# --- simulação projétil: CPU em x=600, projétil do jogador
# atrás dela em x=700 afastando (vx>0) e vindo em x=450 (vx>0)
def reage_mobile(cpu_x, pr_x, pr_vx):
    # espelha a condição da fonte
    if "(j2.x - pr.x) * pr.vx > 0f" in M:
        return abs(pr_x-cpu_x) < 190 and (cpu_x-pr_x)*pr_vx > 0
    return abs(pr_x-cpu_x) < 190
checa("sim: projetil atras afastando nao dispara defesa",
      not reage_mobile(600, 700, 380))
checa("sim: projetil vindo dispara defesa",
      reage_mobile(600, 450, 380))
checa("sim: projetil vindo do outro lado dispara",
      reage_mobile(600, 750, -380))
checa("r36s le direcao do projetil",
      "(proj[i].dir>0&&proj[i].x<F[p].x)" in R)
checa("3ds le direcao do projetil",
      "(l->x-proj[1-idx].x)*proj[1-idx].vx>0" in D)

# --- super: faixas canônicas R36S x1,5 = Mobile
sup_min = [70,180,60,55,0,90,60,0,55,60,50]
sup_max = [230,520,220,200,105,380,220,120,210,220,200]
checa("r36s faixas super canonicas",
      "SUP_MIN[NCHAR]={70,180,60,55,0,90,60,0,55,60,50}" in R
      and "SUP_MAX[NCHAR]={230,520,220,200,105,380,220,120,210,220,200}" in R)
nomes = ["DARKNESS","BATUTA","NUSCAS","PIU","MUSHI","ALEX",
         "JÃO","JHONATAN","RAFAEL","GIL","PV"]
for i, nome in enumerate(nomes):
    if nome == "JHONATAN":
        continue  # fora do jogável
    esperado = f'"{nome}" -> {int(sup_min[i]*1.5)}f to {int(sup_max[i]*1.5)}f'
    if nome == "DARKNESS":
        esperado = "else -> 105f to 345f"
    checa(f"mobile faixa super {nome} {sup_min[i]*1.5:g}..{sup_max[i]*1.5:g}",
          esperado in M)
# avanço+alcance dos novos não cobre 345 (whiff do else antigo)
for nome, vx, ativo, alc in [("JÃO",380,26,108),
                             ("RAFAEL",400,28,122),
                             ("GIL",420,24,108),
                             ("PV",520,26,104)]:
    alcance_total = vx*ativo/60 + alc
    checa(f"sim: super {nome} nao alcanca 345 ({alcance_total:.0f})",
          alcance_total < 345)

# --- limpos
checa("antiaereo uma decisao por pulo nas tres",
      "cpuAntiAereo = 0" in M and "iaAntiAereo=0" in D
      and "aiAntiAereo=0" in R)
checa("super so com 70 e espacado nas tres",
      "j2.energia >= 70f" in M and "superCpuCd = 5f" in M
      and "l->energia>=SUPER_CUSTO" in D
      and "iaSuperEspera=300+rand()%301" in D
      and "f->energy>=SUPER_CUSTO" in R
      and "aiSuperProx=cenaFrame+300" in R)
checa("recuo no canto descontado nas tres",
      "cpuCantoAjustaPlano" in M and "canto<0?20:0" in D
      and "pressaoCanto" in R)
print(f"\n{ok} OK, FALHAS {falhas}")
sys.exit(1 if falhas else 0)
