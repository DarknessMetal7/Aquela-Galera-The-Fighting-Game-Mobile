#!/usr/bin/env python3
# Auditoria ajuda/comandos por personagem (2026-12-27)
# Texto tem que bater com golpe real, custo, nome; sem Jhonatan jogavel.
import pathlib, re, sys
M=pathlib.Path.home()/"workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
D=pathlib.Path.home()/"workspace/jogo-luta-3ds/3ds/source/main.c"
R=pathlib.Path.home()/"workspace/r36s-ports/aquela-galera/src/main.c"
m,d,r=[p.read_text(errors="ignore") for p in (M,D,R)]
falhas=[]
def chk(cond,msg):
    print(("OK  " if cond else "FALHA ")+msg)
    if not cond: falhas.append(msg)
def trecho(txt,inicio,fim):
    i=txt.index(inicio); j=txt.index(fim,i); return txt[i:j]
# --- Mobile COMANDOS ---
cmd=trecho(m,"private fun desenharComandos","private fun paginasComandos")
chk("JOÃO" not in cmd,"Mobile COMANDOS: lutador e JAO, nao JOAO")
chk("arte provisória, aguardando folha" not in cmd,"Mobile COMANDOS: Jao sem arte provisoria velha")
chk("macacão laranja" not in cmd,"Mobile COMANDOS: PV sem macacao laranja (sprite bege/verde)")
chk("JÃO FORMATAÇÃO GERAL" in cmd and "JÃO SEQUELA" in cmd,"Mobile COMANDOS: Jao nomeado certo")
chk("Frente: garra" in cmd and "ombro ·" not in cmd,"Mobile COMANDOS: resumo frente com garra do Darkness, sem ombro solto")
for nome in ["RAFAEL","GIL","PV"]:
    chk(f'"{nome}"' in trecho(m,"val deLutador","val cor = when"),f"Mobile COMANDOS: linha do {nome} colorida como lutador")
chk("Camiseta branca + corrente" not in m and "Macacão laranja" not in m,"Mobile ficha/skin: Gil cinza-escuro e PV bege/verde")
chk("cabelão, corrente e camiseta cinza-escuro" in m,"Mobile ficha Gil bate com sprite")
# custos mobile reais no texto
for s in ["ESPECIAL (30)","BAIXO+ESPECIAL (50)","FRENTE+ESPECIAL / TRÁS+ESPECIAL (20","Teleporte (20)","Sem Mimimi Técnico (25","Contra-Ataque de Judô (25","com 70 de energia","MODO MAX","com 50 de energia"]:
    chk(s in cmd,f"Mobile COMANDOS custo presente: {s}")
chk("projétil: BATUTA (Punho Sísmico) e JÃO (Diagnóstico Seco" in cmd,"Mobile: projetil so Batuta/Jao, Darkness sem projetil")
chk("Jhonatan Beat Box fica fora" in cmd,"Mobile: Jhonatan fora declarado")
# --- 3DS COMANDOS pag2 ---
pag2=trecho(d,"static void desenharComandosTopo","/* 0.3.8 hitbox")
for s in ["GIRO SAMAMBAIA TOTAL","BEAT FINAL DA TURMA","NÃO PARA DE FALAR","FORMATAÇÃO GERAL","GIL KURTINHO TOTAL","PV NO TALO"]:
    chk(s in pag2,f"3DS COMANDOS super nome inteiro: {s}")
for s in ["Sem Mimimi","Fala Mais","Subida Limpa","Mergulho de Cotovelo","Upgrade","Compasso","Virada","Tornado"]:
    chk(s in pag2,f"3DS COMANDOS novos nomeados: {s}")
chk("Novos: fichas no menu" not in pag2,"3DS COMANDOS: novos nao resumidos sem nome")
chk('"TREVA"' not in d,"3DS desafios: especial do Darkness nao e TREVA (sem projetil)")
chk('"MARCHA"' not in d,"3DS desafios: frente do PV nao e MARCHA")
chk("macacão laranja" not in d and "Macacão Laranja" not in d,"3DS ficha/skin PV sem macacao laranja")
chk("cabelão, corrente e camiseta cinza-escuro" in d,"3DS ficha Gil camiseta cinza-escuro (branca e do Jao)")
# --- R36S ajuda selecao/card ---
est=trecho(r,"static const char* COMANDO_ESTILO","/* 1.33.0 golpe de desespero")
chk("FRENTE TORNADO 40" in est or "TORNADO (40" in est or "+10" in est,"R36S PV: frente tornado custa 40 (30+10), nao 30")
chk("CUTUCADA" in est and "COMPASSO" in est and "FALA MAIS" in est,"R36S Rafael: nomes reais das 3 variantes")
chk("RUSH DE JOELHO" in est and "MERGULHO" in est,"R36S PV: nomes reais joelho/mergulho")
card=trecho(r,"static const char* CARD_ESTILO","static const char* CARD_HISTORIA")
chk("joelhada voadora" not in card,"R36S card PV: rush baixo nao e joelhada voadora")
# Jhonatan nao jogavel nas ajudas (so fora/aguardando)
chk("JHONATAN" not in cmd,"Mobile COMANDOS sem JHONATAN jogavel")
print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
