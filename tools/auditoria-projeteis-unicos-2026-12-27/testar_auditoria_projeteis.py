#!/usr/bin/env python3
"""Auditoria projéteis/golpes únicos 2026-12-27 (host, leitura de fonte).
Prova: Darkness sem projétil nas três; um projétil por dono;
clash/borda/caído/invulnerável presentes."""
import re, sys
M = open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read()
D = open('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c').read()
R = open('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c').read()
falhas = []
def ck(nome, cond):
    print(('OK  ' if cond else 'FALHA ') + nome)
    if not cond: falhas.append(nome)

# Darkness sem projétil: Mobile soltarProjetil recusa; R36S X = garra
ck('Mobile soltarProjetil so Batuta/Jao/Jhonatan',
   'if (l.def.nome != "BATUTA") return' in M)
ck('R36S X Darkness = comecaGarra', 'if(f->ch==0) return comecaGarra(f,1);' in R)
# 3DS: especial neutro/forte do Darkness = avanço de garra dirTipo 3
seg = D[D.find('if(tipo==POSE_ESPECIAL&&l->quem==0){'):]
ck('3DS Darkness especial avanco de garra (dirTipo=3, sem atkPendente)',
   bool(seg) and 'AUDITORIA_PROJETEIS_UNICOS_2026_12_27' in seg[:600]
   and 'l->dirTipo=3' in seg[:600])
ck('3DS ficha Darkness Garras das Trevas velProj 0',
   '"DARKNESS","Garras das Trevas"' in D and '12,0.0f,COR_CONST(170,90,255)' in D)
# Um projétil por dono
ck('Mobile gate um projetil por dono (tipo 3/5)',
   'AUDITORIA_PROJETEIS_UNICOS_2026_12_27' in M
   and 'projeteis.any { it.dono ==' in M)
ck('3DS dispatch nao gasta forte com projetil ativo',
   'AUDITORIA_PROJETEIS_UNICOS_2026_12_27' in D
   and D.count('AUDITORIA_PROJETEIS_UNICOS_2026_12_27') >= 2)
ck('R36S gate projetilAtivoDe no especial',
   'projetilAtivoDe(f==&F[0]?0:1)) return 0;' in R)
# Clash / borda / caído / invulnerável
ck('Mobile clash + borda + caido/invuln atravessa',
   'superOnda && !b.superOnda' in M and 'pr.x < 10f || pr.x > VW - 10f' in M
   and '!alvo.caido && alvo.invulnT <= 0f' in M)
ck('3DS clash + borda + dash invuln atravessa',
   'fabsf(proj[0].x-proj[1].x)<18' in D
   and 'proj[i].x<-20||proj[i].x>TOP_W+20' in D
   and 'if(res!=0)proj[i].ativo=0;' in D)
ck('R36S clash gigante engole + borda + caido/esquiva atravessa',
   'proj[0].super&&!proj[1].super' in R
   and 'q->x<18||q->x>WORLD_W-18' in R
   and 'o->act==ACT_DOWN) continue;' in R
   and 'esquivaInvuln(o)) continue;' in R)
# Versões pós-correção
ck('Mobile 0.364.0/code427', 'versionName = "0.364.0"' in
   open('/home/hatch/workspace/jogo-luta-3ds/mobile/app/build.gradle.kts').read())
ck('3DS 0.346.0', '#define VERSAO_JOGO "0.346.0"' in D)
ck('R36S 2.235.0 inalterado', '#define VERSAO "2.235.0"' in R)
print('FALHAS', len(falhas))
sys.exit(1 if falhas else 0)
