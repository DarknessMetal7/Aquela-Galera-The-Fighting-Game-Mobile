#!/usr/bin/env python3
"""Auditoria da RECUPERACAO AEREA (air tech) em paridade:
Mobile 0.43.0/code102, 3DS 0.37.0, R36S v1.19.0. CHUTE
(B no 3DS) apertado CAINDO no ar em hitstun/derrubado
recupera no ar: invuln curto 11f, cambalhota pra longe,
sem atacar ate pousar, combo do atacante acaba; UMA vez
por voo + cooldown 3s/180f; subindo/K.O./no chao nao
sai; aviso RECUPERAÇÃO AÉREA! e som proprio nas 3; CPU
decide UMA vez por voo, chance por dificuldade, nunca
sempre; treino/PvP nao sorteiam; COMANDOS ensina pt-BR;
snapshot aditivo Mobile/3DS; teste headless R36S cobre
o comportamento; spoilers 246-248/170-172/125-127."""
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
ok('versionCode = 102' in gradle and
   'versionName = "0.43.0"' in gradle, 'Mobile 0.43.0/code102')
ok('#define VERSAO_JOGO "0.37.0"' in ds, '3DS 0.37.0')
ok('#define VERSAO "1.19.0"' in r36, 'R36S v1.19.0')
ok(port['attr']['desc'].startswith('v1.19.0: RECUPERACAO AEREA'),
   'port.json v1.19.0 no topo')
# So caindo no ar em hitstun, uma vez por voo, cooldown 3s
ok('l.y <= 40f' in mob and 'l.vy >= 0f' in mob and
   'l.recAereaCd = 3f' in mob and 'l.recAereaUsada' in mob,
   'Mobile: caindo/hitstun/uma vez/cooldown 3s')
ok('l->y<=18' in ds and 'l->vy>=0' in ds and
   'l->recAereaCd=180' in ds and 'l->recAereaUsada' in ds,
   '3DS: caindo/hitstun/uma vez/cooldown 180f')
ok('f->y>=-30' in r36 and 'f->vy<=0' in r36 and
   'f->recAereaCd=180' in r36 and 'f->recAereaUsada' in r36,
   'R36S: caindo/apanhando/uma vez/cooldown 180f')
# Invuln curto, sem atacar ate pousar, combo acaba
ok('l.invulnT = max(l.invulnT, 0.18f)' in mob and
   'l.ataqueAereoFeito = true' in mob and
   'comboT = 0f; comboHits = 0' in mob,
   'Mobile: invuln 0,18s/sem atacar/combo acaba')
ok('l->invuln<11' in ds and 'l->y>0&&l->recAereaUsada' in ds and
   'comboHits=0;comboTimer=0;' in ds,
   '3DS: invuln 11f/sem atacar/combo acaba')
ok('f->invulnT=11' in r36 and 'f->y<0&&f->recAereaUsada' in r36 and
   'o->combo=0; o->comboT=0;' in r36,
   'R36S: invuln 11f/sem atacar/combo acaba')
# CPU: uma decisao por voo, chance por dificuldade
ok('!l.recAereaDecidido' in mob and
   '0 -> 0.15f; 2 -> 0.70f; else -> 0.40f' in mob,
   'Mobile CPU 15/40/70% uma vez por voo')
ok('!l->iaRecAerea' in ds and
   'chRecAerea[3]={15,40,70}' in ds,
   '3DS CPU 15/40/70% uma vez por voo')
ok('!f->aiRecAerea' in r36 and
   'int chanceRecAerea=15+dificuldadeAtual()*9;' in r36 and
   'if(chanceRecAerea>70) chanceRecAerea=70;' in r36,
   'R36S CPU 15+9*dif teto 70 uma vez por voo')
# Treino/PvP nao sorteiam
ok('modo != Modo.TREINO' in mob and '!ehPvp()' in mob,
   'Mobile treino/PvP nao sorteiam')
ok('modo!=MODO_PVP&&modo!=MODO_TREINO' in ds,
   '3DS treino/PvP nao sorteiam')
ok('modo!=MODO_TREINO&&!f->aiRecAerea' in r36,
   'R36S treino nao sorteia')
# Aviso + som proprio
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('RECUPERAÇÃO AÉREA!' in txt, f'{nome}: aviso')
ok('"recAerea" ->' in mob, 'Mobile som proprio')
ok('SOM_REC_AEREA' in audh and 'recAereaSom' in aud,
   '3DS som proprio')
ok('somRecAerea' in r36, 'R36S som proprio')
# COMANDOS ensina em pt-BR nas tres
ok('RECUPERAÇÃO AÉREA: lançado/atingido no ar, aperte CHUTE'
   in mob, 'Mobile COMANDOS ensina')
ok('RECUPERAÇÃO AÉREA: lançado/atingido no ar, aperte B'
   in ds, '3DS COMANDOS ensina')
ok('RECUPERAÇÃO AÉREA: LANCADO NO AR, APERTE CHUTE' in r36,
   'R36S pausa/COMANDOS ensina')
# Snapshot aditivo Mobile/3DS
ok('recAereaAvisoT' in mob and 'getOrNull(25)' in mob,
   'Mobile snapshot aditivo campo 25')
ok('put8(recAereaTimerAviso);put8(recAereaDono)' in ds,
   '3DS snapshot aditivo no fim')
# Teste headless R36S + spoilers
ok('recuperacao aerea 1.19.0:' in r36, 'R36S teste headless')
for rel in ['jogo-luta-3ds/mobile/renders/246-recuperacao-aerea-darkness-alex.png',
            'jogo-luta-3ds/mobile/renders/247-recuperacao-aerea-batuta-nuscas.png',
            'jogo-luta-3ds/mobile/renders/248-recuperacao-aerea-cpu-mushi-piu.png',
            'jogo-luta-3ds/3ds/renders/170-recuperacao-aerea-alex-batuta.png',
            'jogo-luta-3ds/3ds/renders/171-recuperacao-aerea-piu-darkness.png',
            'jogo-luta-3ds/3ds/renders/172-recuperacao-aerea-cpu-nuscas-mushi.png',
            'r36s-ports/aquela-galera/renders/125-recuperacao-aerea-mushi-alex.png',
            'r36s-ports/aquela-galera/renders/126-recuperacao-aerea-piu-batuta.png',
            'r36s-ports/aquela-galera/renders/127-recuperacao-aerea-cpu-darkness-nuscas.png']:
    ok((H/'workspace'/rel).exists(), f'spoiler {rel.split("/")[-1]}')
print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
