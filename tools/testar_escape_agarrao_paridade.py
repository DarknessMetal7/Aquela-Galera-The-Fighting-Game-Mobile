#!/usr/bin/env python3
"""Auditoria do ESCAPE DE AGARRÃO (throw tech) em paridade:
Mobile 0.37.0/code96, 3DS 0.31.0, R36S v1.13.0.
SOCO/A defendendo ou no blockstun arma 10f; agarrão que
conecta na janela nao da dano nem derruba, os dois se
afastam, aviso + som proprios, defensor trava 6f, quem
agarrou fica punivel; CPU defendendo escapa por
dificuldade, nunca sempre; COMANDOS ensina; snapshot
aditivo Mobile/3DS."""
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
ok('versionCode = 96' in gradle and
   'versionName = "0.37.0"' in gradle, 'Mobile 0.37.0/code96')
ok('#define VERSAO_JOGO "0.31.0"' in ds, '3DS 0.31.0')
ok('#define VERSAO "1.13.0"' in r36, 'R36S v1.13.0')
ok(port['attr']['desc'].startswith('v1.13.0: ESCAPE DE AGARRÃO'),
   'port.json v1.13.0 no topo')
# Arma o escape: soco/A defendendo ou no blockstun, 10f
ok('j1.escapeAgarraoT = 10f / 60f' in mob and
   'j2.escapeAgarraoT = 10f / 60f' in mob,
   'Mobile SOCO defendendo arma 10f (local e amigo PvP)')
ok('l->escapeTimer=10' in ds, '3DS A defendendo arma 10f')
ok('f->escapeT=10' in r36, 'R36S SOCO defendendo arma 10f')
# Escape no contato do agarrão, sem dano/queda, trava 6f
ok('agarrao && alvo.noChao() && alvo.hitstun <= 0f' in mob and
   'alvo.blockstun = 6f / 60f' in mob,
   'Mobile escape no chao, trava 6f')
ok('altura==3&&l->y==0&&l->hitstun==0' in ds and
   'l->blockstun=6' in ds and 'return 1;' in ds,
   '3DS escape altura 3, trava 6f, retorno defesa')
ok('altura==ALT_AGARRAO&&d->y==0' in r36 and
   'd->stunT=6' in r36, 'R36S escape ALT_AGARRAO, trava 6f')
# CPU defendendo escapa por dificuldade, nunca sempre
ok('0 -> 0.15f; 2 -> 0.70f; else -> 0.40f' in mob,
   'Mobile CPU escapa 15/40/70%')
ok('chEscape[3]={15,40,70}' in ds, '3DS CPU escapa 15/40/70%')
ok('int chanceEscape=15+dificuldadeAtual()*9;' in r36 and
   'if(chanceEscape>70) chanceEscape=70;' in r36,
   'R36S CPU escapa 15+9*dif teto 70')
# Aviso + som proprio + pontos
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('ESCAPOU DO AGARRÃO!' in txt, f'{nome}: aviso ESCAPOU DO AGARRÃO!')
ok('"escapeAgarrao" ->' in mob, 'Mobile som proprio')
ok('SOM_ESCAPE_AGARRAO' in audh and 'escapeAgarraoSom' in aud,
   '3DS som proprio')
ok('somEscapeAgarrao' in r36, 'R36S som proprio')
ok('pontuacaoArcade += 100' in mob and
   'if(idx==0)somarPontos(100)' in ds,
   'Mobile/3DS +100 pontos Arcade')
# COMANDOS ensina em pt-BR nas tres
ok('ESCAPE DE AGARRÃO: agarrão fura a defesa, mas apertar SOCO' in mob,
   'Mobile COMANDOS ensina')
ok('ESCAPE DE AGARRÃO: aperte A defendendo' in ds,
   '3DS COMANDOS ensina')
ok('ESCAPE DE AGARRÃO: APERTE SOCO DEFENDENDO' in r36,
   'R36S pausa/comandos ensina')
# PvP snapshot aditivo (Mobile/3DS; R36S nao tem PvP)
ok('campos.getOrNull(20)' in mob, 'Mobile snapshot campo aditivo')
ok('put8(escapeTimerAviso)' in ds and 'escapeTimerAviso=get8' in ds,
   '3DS snapshot campo aditivo')
ok('escape de agarrao 1.13.0' in r36, 'R36S teste headless escape')
renders = [
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '228-escape-agarrao-mushi-alex.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '229-escape-agarrao-batuta-darkness.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '230-escape-agarrao-cpu-nuscas-piu.png', (960, 540)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '152-escape-agarrao-mushi-piu.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '153-escape-agarrao-batuta-nuscas.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '154-escape-agarrao-cpu-nuscas-alex.png', (800, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '107-escape-agarrao-mushi-darkness.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '108-escape-agarrao-mushi-batuta.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '109-escape-agarrao-cpu-mushi-alex.png', (640, 480)),
]
for rel, tam in renders:
    p = H/rel
    ok(p.exists() and Image.open(p).size == tam,
       f'render {p.name} {tam}')
print(f'\n{len(falhas)} falha(s)' if falhas else
      '\nOK escape de agarrão: Mobile 0.37.0 / 3DS 0.31.0 / '
      'R36S v1.13.0, janela 10f, CPU 15/40/70%')
raise SystemExit(1 if falhas else 0)
