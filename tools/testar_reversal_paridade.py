#!/usr/bin/env python3
"""Auditoria do REVERSAL DE LEVANTAR em paridade: Mobile
0.41.0/code100, 3DS 0.35.0, R36S v1.17.0. ESPECIAL neutro
apertado caido no chao ou levantando arma o reversal e sai
no 1o frame livre (custo normal de cada versao: Mobile 30,
R36S 30/garra 10, 3DS X neutro sem custo); sem energia nao
sai nem avisa onde ha custo; K.O./no ar nao arma; aviso
REVERSAL! e som proprio nas 3; CPU decide uma vez por
derrubada (se nao rolou), chance por dificuldade, nunca
sempre; treino/PvP nao sorteiam; COMANDOS ensina pt-BR;
snapshot aditivo Mobile/3DS; teste headless R36S cobre o
comportamento; spoilers 240-242/164-166/119-121 existem."""
import pathlib, json
H = pathlib.Path.home()
falhas = []
def ok(cond, msg):
    print(('OK  ' if cond else 'FALHA ') + msg)
    if not cond:
        falhas.append(msg)
mob = (H/'workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/'
       'darknessmetal7/guigofighters/MainActivity.kt').read_text()
gradle = (H/'workspace/jogo-luta-3ds/mobile/app/'
          'build.gradle.kts').read_text()
ds = (H/'workspace/jogo-luta-3ds/3ds/source/main.c').read_text()
aud = (H/'workspace/jogo-luta-3ds/3ds/source/audio.c').read_text()
audh = (H/'workspace/jogo-luta-3ds/3ds/source/audio.h').read_text()
r36 = (H/'workspace/r36s-ports/aquela-galera/src/main.c').read_text()
port = json.loads((H/'workspace/r36s-ports/aquela-galera/'
                   'port.json').read_text())
ok('versionCode = 100' in gradle and
   'versionName = "0.41.0"' in gradle, 'Mobile 0.41.0/code100')
ok('#define VERSAO_JOGO "0.35.0"' in ds, '3DS 0.35.0')
ok('#define VERSAO "1.17.0"' in r36, 'R36S v1.17.0')
ok(port['attr']['desc'].startswith('v1.17.0: REVERSAL'),
   'port.json v1.17.0 no topo')
# Arma caido/levantando, K.O./no ar nao
ok('(!l.caido && l.levantarT <= 0f)' in mob and
   'l.vida <= 0f || !l.noChao()' in mob, 'Mobile arma caido/levantando')
ok('l->quedaTimer<=0||l->y!=0||l->hp<=0' in ds,
   '3DS arma caido/levantando, K.O./no ar nao')
ok('(f->act!=ACT_DOWN&&f->act!=ACT_GETUP)' in r36 and
   'f->y!=0||f->hp<=0' in r36, 'R36S arma caido/levantando')
# Sai no 1o frame livre
ok('l.reversalArmado && fase == 1 && !l.ocupado()' in mob and
   'atacar(l, 3)' in mob, 'Mobile sai no 1o frame livre (tipo 3)')
ok('l->reversalArmado&&!ocupado(l)' in ds and
   'atacar(l,POSE_ESPECIAL,0)' in ds, '3DS sai no 1o frame livre')
ok('if(f->reversalArmado){ f->reversalArmado=0;' in r36 and
   'comecaGolpe(f,ACT_SPECIAL)' in r36, 'R36S sai no 1o frame livre')
# CPU: uma decisao, se nao rolou, chance por dificuldade
ok('0 -> 0.15f; 2 -> 0.70f; else -> 0.40f' in mob and
   'l.rolamentoT <= 0f' in mob and 'l.energia >= 30f' in mob,
   'Mobile CPU 15/40/70% se nao rolou, com energia')
ok('chReversal[3]={15,40,70}' in ds and
   'l->rolamentoTimer==0' in ds, '3DS CPU 15/40/70% se nao rolou')
ok('int chanceReversal=15+dificuldadeAtual()*9;' in r36 and
   'if(chanceReversal>70) chanceReversal=70;' in r36 and
   'f->energy>=custoEspecial(f)' in r36,
   'R36S CPU 15+9*dif teto 70, com energia')
# Treino/PvP nao sorteiam
ok('modo != Modo.TREINO' in mob and '!ehPvp()' in mob,
   'Mobile treino/PvP nao sorteiam')
ok('modo!=MODO_PVP&&modo!=MODO_TREINO&&!l->iaReversal' in ds,
   '3DS treino/PvP nao sorteiam')
ok('modo!=MODO_TREINO&&!f->aiReversal' in r36,
   'R36S treino nao sorteia')
# Aviso + som proprio
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('REVERSAL!' in txt, f'{nome}: aviso REVERSAL!')
ok('"reversal" ->' in mob, 'Mobile som proprio')
ok('SOM_REVERSAL' in audh and 'reversalSom' in aud, '3DS som proprio')
ok('somReversal' in r36, 'R36S som proprio')
# COMANDOS ensina em pt-BR nas tres
ok('REVERSAL DE LEVANTAR: derrubado, aperte ESPECIAL' in mob,
   'Mobile COMANDOS ensina')
ok('REVERSAL DE LEVANTAR: derrubado, aperte X' in ds,
   '3DS COMANDOS ensina')
ok('REVERSAL: DERRUBADO, APERTE ESPECIAL' in r36,
   'R36S pausa/COMANDOS ensina')
# Snapshot aditivo Mobile/3DS
ok('reversalAvisoT' in mob and 'getOrNull(23)' in mob,
   'Mobile snapshot aditivo campo 23')
ok('put8(reversalTimerAviso);put8(reversalDono); /* 0.35.0' in ds,
   '3DS snapshot aditivo no fim')
# Teste headless R36S + spoilers
ok('reversal 1.17.0:' in r36, 'R36S teste headless do reversal')
for rel in ['jogo-luta-3ds/mobile/renders/240-reversal-darkness-alex.png',
            'jogo-luta-3ds/mobile/renders/241-reversal-mushi-batuta.png',
            'jogo-luta-3ds/mobile/renders/242-reversal-cpu-piu-nuscas.png',
            'jogo-luta-3ds/3ds/renders/164-reversal-alex-mushi.png',
            'jogo-luta-3ds/3ds/renders/165-reversal-nuscas-piu.png',
            'jogo-luta-3ds/3ds/renders/166-reversal-cpu-batuta-darkness.png',
            'r36s-ports/aquela-galera/renders/119-reversal-alex-piu.png',
            'r36s-ports/aquela-galera/renders/120-reversal-darkness-mushi.png',
            'r36s-ports/aquela-galera/renders/121-reversal-cpu-batuta-nuscas.png']:
    ok((H/'workspace'/rel).exists(), f'spoiler {rel.split("/")[-1]}')
print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
