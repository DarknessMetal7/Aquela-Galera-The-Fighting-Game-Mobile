#!/usr/bin/env python3
"""Auditoria da PUNICAO em paridade: Mobile 0.39.0/code98,
3DS 0.33.0, R36S v1.15.0. Acertar quem esta na recuperacao
do proprio golpe (errou ou foi defendido) = PUNIU! +10%
dano, +2f hitstun, +1f hitstop, aviso e som proprios;
provocacao/armadura/escudo/combo/defendido nao contam.
CPU que defende golpe de recuperacao longa decide uma vez
no contato (conta de frames) e pune ao sair do blockstun,
nunca sempre; giro do Nuscas/garras nao entram; treino/PvP
nao sorteiam; COMANDOS ensina; snapshot aditivo Mobile/3DS;
teste headless R36S cobre o comportamento."""
import pathlib, json
from PIL import Image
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
ok('versionCode = 98' in gradle and
   'versionName = "0.39.0"' in gradle, 'Mobile 0.39.0/code98')
ok('#define VERSAO_JOGO "0.33.0"' in ds, '3DS 0.33.0')
ok('#define VERSAO "1.15.0"' in r36, 'R36S v1.15.0')
ok(port['attr']['desc'].startswith('v1.15.0: PUNIÇÃO'),
   'port.json v1.15.0 no topo')
# Reconhecimento: recuperacao, sem provocacao/combo
ok('alvo.decorridoAtaque() >=' in mob and
   'alvo.ataqueStartup + alvo.ataqueAtivoT' in mob and
   '!continuaCombo' in mob and 'dano *= 1.10f' in mob,
   'Mobile PUNIU +10% na recuperacao')
ok('l->atkTotal-l->atkTimer>=l->atkStartup+l->atkActive' in ds
   and 'dano=(dano*11+5)/10;hitstun+=2;' in ds,
   '3DS PUNIU +10% +2f na recuperacao')
ok('d->actT>=golpeLutador(d).startup+golpeLutador(d).active'
   in r36 and 'dmg=(dmg*11+5)/10; hitstun+=2;' in r36,
   'R36S PUNIU +10% +2f na recuperacao')
# CPU pune golpe defendido: uma decisao, conta de frames
ok('atacante.ataqueT - alvo.blockstun >=' in mob and
   '0 -> 0.20f; 2 -> 0.80f; else -> 0.50f' in mob and
   'alvo.punirCpu =' in mob and 'if (j2.punirCpu)' in mob,
   'Mobile CPU pune defendido 20/50/80%')
ok('o->atkTimer-l->blockstun>=' in ds and
   'chPunir[3]={25,55,85}' in ds and 'l->iaPunir=rand()%100<' in ds
   and 'if(!humano&&l->iaPunir)' in ds,
   '3DS CPU pune defendido 25/55/85%')
ok('golpeLutador(a).total-a->actT-d->stunT>=' in r36 and
   'int chancePunir=22+dificuldadeAtual()*9;' in r36 and
   'if(chancePunir>80) chancePunir=80;' in r36 and
   'd->aiPunir=rnd(100)<chancePunir;' in r36,
   'R36S CPU pune defendido 22+9*dif teto 80')
# Giro do Nuscas/garras fora; treino/PvP nao sorteiam
ok('atacante.garraEtapa == 0' in mob and
   'atacante.def.nome == "NUSCAS"' in mob,
   'Mobile giro/garras nao entram')
ok('o->garraEtapa==0' in ds and
   'o->quem==2&&o->atkMov==MOV_ESPECIAL' in ds,
   '3DS giro/garras nao entram')
ok('a->garraEtapa==0' in r36 and
   'a->ch==2&&a->act==ACT_SPECIAL' in r36,
   'R36S giro/garras nao entram')
# Aviso + som proprio
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('PUNIU!' in txt, f'{nome}: aviso PUNIU!')
ok('"puniu" ->' in mob, 'Mobile som proprio')
ok('SOM_PUNIU' in audh and 'puniuSom' in aud, '3DS som proprio')
ok('somPuniu' in r36, 'R36S som proprio')
# COMANDOS ensina em pt-BR nas tres
ok('PUNIÇÃO: acertar quem está na recuperação' in mob,
   'Mobile COMANDOS ensina')
ok('PUNIÇÃO: acertar quem está na recuperação' in ds,
   '3DS COMANDOS ensina')
ok('PUNICAO: ACERTE QUEM ESTA NA RECUPERACAO' in r36,
   'R36S pausa/comandos ensina')
# Pausa R36S cabe na tela (ultima linha y<=470)
ok('textoCSombra(320,464,1,"PUNICAO' in r36 and
   'textoCSombra(320,484' not in r36,
   'R36S pausa sem linha fora da tela')
# PvP snapshot aditivo (Mobile/3DS; R36S nao tem PvP)
ok('campos.getOrNull(22)' in mob, 'Mobile snapshot campo aditivo')
ok('put8(puniuTimerAviso)' in ds and
   'puniuTimerAviso=get8' in ds, '3DS snapshot campo aditivo')
ok('punicao 1.15.0' in r36, 'R36S teste headless punicao')
renders = [
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '234-punicao-darkness-alex.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '235-punicao-mushi-batuta.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '236-punicao-cpu-piu-nuscas.png', (960, 540)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '158-punicao-alex-mushi.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '159-punicao-nuscas-piu.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '160-punicao-cpu-batuta-darkness.png', (800, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '113-punicao-piu-alex.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '114-punicao-darkness-mushi.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '115-punicao-cpu-batuta-nuscas.png', (640, 480)),
]
for rel, tam in renders:
    p = H/rel
    ok(p.exists() and Image.open(p).size == tam,
       f'render {p.name} {tam}')
print(f'\n{len(falhas)} falha(s)' if falhas else
      '\nOK punicao: Mobile 0.39.0 / 3DS 0.33.0 / '
      'R36S v1.15.0, CPU pune defendido por dificuldade')
raise SystemExit(1 if falhas else 0)
