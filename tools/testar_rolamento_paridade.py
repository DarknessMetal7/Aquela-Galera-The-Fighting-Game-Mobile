#!/usr/bin/env python3
"""Auditoria do ROLAMENTO DE RECUPERACAO (recovery roll) em
paridade: Mobile 0.38.0/code97, 3DS 0.32.0, R36S v1.14.0.
CHUTE/B caido no chao, antes de levantar, rola pra longe do
oponente e levanta antes; sem apertar levanta igual a antes;
K.O./no ar/levantando nao rola; CPU caida com o jogador
perto (oki) rola por dificuldade, uma decisao por
derrubada, nunca sempre; COMANDOS ensina; snapshot aditivo
Mobile/3DS; teste headless R36S cobre o comportamento."""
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
ok('versionCode = 97' in gradle and
   'versionName = "0.38.0"' in gradle, 'Mobile 0.38.0/code97')
ok('#define VERSAO_JOGO "0.32.0"' in ds, '3DS 0.32.0')
ok('#define VERSAO "1.14.0"' in r36, 'R36S v1.14.0')
ok(port['attr']['desc'].startswith('v1.14.0: ROLAMENTO'),
   'port.json v1.14.0 no topo')
# Gatilho: chute/B caido, janela antes de levantar, sem K.O.
ok('tentarRolamento(j1, j2)' in mob and
   'l.caidoT > 0.65f' in mob and 'l.vida <= 0f' in mob,
   'Mobile CHUTE caido rola (janela/K.O.)')
ok('tentarRolamento(j2, j1)' in mob,
   'Mobile amigo PvP rola no host')
ok('(down&KEY_B)&&tentarRolamento(idx)' in ds and
   'l->quedaTimer<=23' in ds and 'l->hp<=0' in ds,
   '3DS B caido rola (janela/K.O.)')
ok('in->pkick&&!ehCPU(p)&&tentaRolamento(p)' in r36 and
   'f->actT>20' in r36 and 'f->hp<=0' in r36,
   'R36S CHUTE caido rola (janela/K.O.)')
# Levanta antes rolando pra longe; sem apertar, igual a antes
ok('if (l.caidoT < 0.45f) l.caidoT = 0.45f' in mob and
   'l.vx = dirFora * 430f' in mob,
   'Mobile levanta antes, longe')
ok('if(l->quedaTimer>32)l->quedaTimer=32;' in ds and
   'l->x+=l->rolamentoDir*2.6f' in ds,
   '3DS levanta antes, longe')
ok('if(f->actT<18) f->actT=18;' in r36 and
   'f->rolamentoDir*4.6f' in r36,
   'R36S levanta antes, longe')
# CPU uma decisao por derrubada, por dificuldade, nunca sempre
ok('0 -> 0.20f; 2 -> 0.75f; else -> 0.45f' in mob and
   'rolamentoDecidido = true' in mob,
   'Mobile CPU rola 20/45/75% uma vez')
ok('chRolamento[3]={20,45,75}' in ds and
   'l->iaRolamento=1;' in ds, '3DS CPU rola 20/45/75% uma vez')
ok('int chanceRolamento=22+dificuldadeAtual()*9;' in r36 and
   'if(chanceRolamento>75) chanceRolamento=75;' in r36 and
   'f->aiRolamento=1;' in r36,
   'R36S CPU rola 22+9*dif teto 75 uma vez')
# Aviso + som proprio
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('ROLAMENTO!' in txt, f'{nome}: aviso ROLAMENTO!')
ok('"rolamento" ->' in mob, 'Mobile som proprio')
ok('SOM_ROLAMENTO' in audh and 'rolamentoSom' in aud,
   '3DS som proprio')
ok('somRolamento' in r36, 'R36S som proprio')
# COMANDOS ensina em pt-BR nas tres
ok('ROLAMENTO DE RECUPERAÇÃO: derrubado, aperte CHUTE' in mob,
   'Mobile COMANDOS ensina')
ok('ROLAMENTO DE RECUPERAÇÃO: derrubado, aperte B' in ds,
   '3DS COMANDOS ensina')
ok('ROLAMENTO: DERRUBADO, APERTE CHUTE CAIDO' in r36,
   'R36S pausa/comandos ensina')
# PvP snapshot aditivo (Mobile/3DS; R36S nao tem PvP)
ok('campos.getOrNull(21)' in mob, 'Mobile snapshot campo aditivo')
ok('put8(rolamentoTimerAviso)' in ds and
   'rolamentoTimerAviso=get8' in ds,
   '3DS snapshot campo aditivo')
ok('rolamento 1.14.0' in r36, 'R36S teste headless rolamento')
renders = [
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '231-rolamento-alex-darkness.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '232-rolamento-mushi-batuta.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '233-rolamento-cpu-piu-nuscas.png', (960, 540)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '155-rolamento-darkness-mushi.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '156-rolamento-nuscas-alex.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '157-rolamento-cpu-batuta-piu.png', (800, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '110-rolamento-alex-mushi.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '111-rolamento-piu-darkness.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '112-rolamento-cpu-nuscas-batuta.png', (640, 480)),
]
for rel, tam in renders:
    p = H/rel
    ok(p.exists() and Image.open(p).size == tam,
       f'render {p.name} {tam}')
print(f'\n{len(falhas)} falha(s)' if falhas else
      '\nOK rolamento: Mobile 0.38.0 / 3DS 0.32.0 / '
      'R36S v1.14.0, CPU 20/45/75% uma decisao por derrubada')
raise SystemExit(1 if falhas else 0)
