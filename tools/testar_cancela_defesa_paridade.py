#!/usr/bin/env python3
"""Auditoria do CANCELA DEFESA (guard cancel KOF) em
paridade: Mobile 0.42.0/code101, 3DS 0.36.0, R36S
v1.18.0. ESPECIAL neutro apertado NO blockstun, com o
atacante perto e 30 de energia, cancela a defesa:
defensor livre com invuln curto, atacante perde o golpe
e e empurrado pra longe SEM dano (trava 13f no chao);
cooldown 2,5s/150f; sem energia/longe/sem blockstun nao
sai nem gasta; aviso CANCELA DEFESA! e som proprio nas
3; CPU decide UMA vez por sequencia, chance por
dificuldade, nunca sempre; treino/PvP nao sorteiam;
COMANDOS ensina pt-BR; snapshot aditivo Mobile/3DS;
teste headless R36S cobre o comportamento; spoilers
243-245/167-169/122-124 existem."""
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
ok('versionCode = 101' in gradle and
   'versionName = "0.42.0"' in gradle, 'Mobile 0.42.0/code101')
ok('#define VERSAO_JOGO "0.36.0"' in ds, '3DS 0.36.0')
ok('#define VERSAO "1.18.0"' in r36, 'R36S v1.18.0')
ok(port['attr']['desc'].startswith('v1.18.0: CANCELA DEFESA'),
   'port.json v1.18.0 no topo')
# So no blockstun, perto, 30 de energia, cooldown
ok('l.blockstun <= 0f' in mob and 'l.energia < 30f' in mob and
   'abs(outro.x - l.x) >= 320f' in mob and
   'l.cancelaDefesaCd = 2.5f' in mob,
   'Mobile: blockstun/perto/30/cooldown 2,5s')
ok('l->blockstun<=0' in ds and 'l->energia<30' in ds and
   'fabsf(o->x-l->x)>=135' in ds and
   'l->cancelaDefesaCd=150' in ds,
   '3DS: blockstun/perto/30/cooldown 150f')
ok('f->act!=ACT_BLOCK' in r36 and 'f->energy<30' in r36 and
   'fabsf(o->x-f->x)>=230' in r36 and
   'f->cancelaDefesaCd=150' in r36,
   'R36S: blockstun/perto/30/cooldown 150f')
# Defensor livre com invuln; atacante empurrado sem dano
ok('l.blockstun = 0f' in mob and 'l.invulnT = max(l.invulnT, 0.18f)'
   in mob and 'outro.hitstun = max(outro.hitstun, 0.22f)' in mob,
   'Mobile: livre+invuln, atacante trava 0,22s')
ok('l->blockstun=0' in ds and 'l->invuln<11' in ds and
   'o->hitstun<13' in ds, '3DS: livre+invuln 11f, trava 13f')
ok('f->act=ACT_NONE' in r36 and 'f->invulnT=11' in r36 and
   'o->stunT=o->y==0?13:6' in r36,
   'R36S: livre+invuln 11f, trava 13f')
# CPU: uma decisao por sequencia, chance por dificuldade
ok('!l.cancelaDefesaDecidido' in mob and
   '0 -> 0.10f; 2 -> 0.65f; else -> 0.35f' in mob,
   'Mobile CPU 10/35/65% uma vez por sequencia')
ok('!l->iaCancelaDefesa' in ds and
   'chCancela[3]={10,35,65}' in ds,
   '3DS CPU 10/35/65% uma vez por sequencia')
ok('!f->aiCancelaDefesa' in r36 and
   'int chanceCancela=10+dificuldadeAtual()*9;' in r36 and
   'if(chanceCancela>65) chanceCancela=65;' in r36,
   'R36S CPU 10+9*dif teto 65 uma vez por sequencia')
# Treino/PvP nao sorteiam
ok('modo != Modo.TREINO' in mob and '!ehPvp()' in mob,
   'Mobile treino/PvP nao sorteiam')
ok('modo!=MODO_PVP&&modo!=MODO_TREINO' in ds,
   '3DS treino/PvP nao sorteiam')
ok('modo!=MODO_TREINO&&!f->aiCancelaDefesa' in r36,
   'R36S treino nao sorteia')
# Aviso + som proprio
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('CANCELA DEFESA!' in txt, f'{nome}: aviso CANCELA DEFESA!')
ok('"cancelaDefesa" ->' in mob, 'Mobile som proprio')
ok('SOM_CANCELA_DEFESA' in audh and 'cancelaDefesaSom' in aud,
   '3DS som proprio')
ok('somCancelaDefesa' in r36, 'R36S som proprio')
# COMANDOS ensina em pt-BR nas tres
ok('CANCELA DEFESA: defendendo (no blockstun), aperte ESPECIAL'
   in mob, 'Mobile COMANDOS ensina')
ok('CANCELA DEFESA: defendendo (no blockstun), aperte X' in ds,
   '3DS COMANDOS ensina')
ok('CANCELA DEFESA: NO BLOCKSTUN, APERTE ESPECIAL' in r36,
   'R36S pausa/COMANDOS ensina')
# Snapshot aditivo Mobile/3DS
ok('cancelaDefesaAvisoT' in mob and 'getOrNull(24)' in mob,
   'Mobile snapshot aditivo campo 24')
ok('put8(cancelaDefesaTimerAviso);put8(cancelaDefesaDono)' in ds,
   '3DS snapshot aditivo no fim')
# Teste headless R36S + spoilers
ok('cancela defesa 1.18.0:' in r36, 'R36S teste headless')
for rel in ['jogo-luta-3ds/mobile/renders/243-cancela-defesa-darkness-alex.png',
            'jogo-luta-3ds/mobile/renders/244-cancela-defesa-mushi-batuta.png',
            'jogo-luta-3ds/mobile/renders/245-cancela-defesa-cpu-piu-nuscas.png',
            'jogo-luta-3ds/3ds/renders/167-cancela-defesa-alex-mushi.png',
            'jogo-luta-3ds/3ds/renders/168-cancela-defesa-nuscas-piu.png',
            'jogo-luta-3ds/3ds/renders/169-cancela-defesa-cpu-batuta-darkness.png',
            'r36s-ports/aquela-galera/renders/122-cancela-defesa-alex-piu.png',
            'r36s-ports/aquela-galera/renders/123-cancela-defesa-darkness-mushi.png',
            'r36s-ports/aquela-galera/renders/124-cancela-defesa-cpu-batuta-nuscas.png']:
    ok((H/'workspace'/rel).exists(), f'spoiler {rel.split("/")[-1]}')
print('FALHAS:', len(falhas))
raise SystemExit(1 if falhas else 0)
