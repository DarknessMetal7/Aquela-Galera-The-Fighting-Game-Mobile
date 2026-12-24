#!/usr/bin/env python3
"""Auditoria da DEFESA PERFEITA (just defend) em paridade:
Mobile 0.35.0/code94, 3DS 0.29.0, R36S v1.11.0.
Janela 6 frames, chip 0, blockstun e empurrao pela metade,
faisca azul/branca + aviso + som, agarrão fura, CPU tenta
atrasando a guarda com chance por dificuldade, COMANDOS
ensina, snapshot PvP aditivo, spoilers novos existem."""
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

ok('versionCode = 94' in gradle and
   'versionName = "0.35.0"' in gradle, 'Mobile 0.35.0/code94')
ok('#define VERSAO_JOGO "0.29.0"' in ds, '3DS 0.29.0')
ok('#define VERSAO "1.11.0"' in r36, 'R36S v1.11.0')
ok(port['attr']['desc'].startswith('v1.11.0: DEFESA PERFEITA'),
   'port.json v1.11.0 no topo')

# Janela de 6 frames nas tres
ok('alvo.guardaIdade in 1..6' in mob, 'Mobile janela 1..6f')
ok('l->guardaIdade>=1&&l->guardaIdade<=6' in ds, '3DS janela 1..6f')
ok('d->guardaIdade>=1&&d->guardaIdade<=6' in r36, 'R36S janela 1..6f')
# Idade renova ao soltar (999) nas tres
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('guardaIdade = 999' in txt or 'guardaIdade=999' in txt,
       f'{nome}: soltar renova a janela (999)')

# Chip zero / blockstun metade / empurrao metade
ok('defesaPerfeita -> 0f' in mob, 'Mobile chip 0')
ok('max(3f / 60f, trava * 0.30f)' in mob,
   'Mobile blockstun metade (30% x 60%, min 3f)')
ok('if (defesaPerfeita) 0.425f' in mob,
   'Mobile empurrao metade (0.425 x 0.85)')
ok('else l->hp-=dano>4?1:0' in ds, '3DS chip 0 na perfeita')
ok('blockstun/2>3?blockstun/2:3' in ds, '3DS blockstun metade min 3')
ok('emp*=0.5f' in ds, '3DS empurrao metade')
ok('int chip=perfeita?0:dmg/10' in r36, 'R36S chip 0')
ok('blockstun/2>3?blockstun/2:3' in r36, 'R36S blockstun metade min 3')
ok('perfeita?0.425f:0.85f' in r36, 'R36S empurrao metade')

# Agarrão continua furando
ok('val agarrao = atacante.golpeAgarrao' in mob and
   '!ignorarDefesa && !agarrao' in mob, 'Mobile agarrão fura')
ok('altura!=3&&tras' in ds, '3DS agarrão (altura 3) fura')
ok('altura==ALT_AGARRAO) return 0' in r36, 'R36S agarrão fura')

# Aviso + faisca azul/branca + som
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('DEFESA PERFEITA!' in txt, f'{nome}: aviso DEFESA PERFEITA!')
ok('Color.rgb(125, 211, 252)' in mob and
   'faiscasImpacto(contatoX' in mob, 'Mobile faisca azul/branca')
ok('"defesaPerfeita"' in mob, 'Mobile som proprio')
ok('C2D_Color32(125,211,252,255)' in ds and
   'soltarFaiscas(ix,iy,COL_WHITE)' in ds, '3DS faisca azul/branca')
ok('SOM_DEFESA_PERFEITA' in audh and 'SOM_DEFESA_PERFEITA' in aud,
   '3DS som proprio')
ok('fxImpactoEx(contatoX,contatoY,dir,4,0,1)' in r36,
   'R36S faisca branca extra (azul ja e a cor 3)')
ok('somDefesaPerfeita' in r36, 'R36S som proprio')

# CPU tenta atrasando a guarda, chance por dificuldade
ok('0 -> 0.10f; 2 -> 0.55f; else -> 0.30f' in mob and
   'cpuGuardaEspera' in mob, 'Mobile CPU 10/30/55% atrasando')
ok('chPerfeita[3]={10,30,55}' in ds and
   'iaGuardaEspera' in ds, '3DS CPU 10/30/55% atrasando')
ok('chancePerf=10+dificuldade*8' in r36 and
   'aiGuardaEspera' in r36, 'R36S CPU min(55,10+8*dif)% atrasando')

# COMANDOS ensina em pt-BR nas tres
ok('DEFESA PERFEITA: comece a defender até 6 frames' in mob,
   'Mobile COMANDOS ensina')
ok('DEFESA PERFEITA: comece a defender' in ds,
   '3DS COMANDOS ensina')
ok('DEFESA PERFEITA: COMECE A DEFENDER ATE 6 FRAMES' in r36,
   'R36S pausa/comandos ensina')

# PvP snapshot aditivo (Mobile/3DS; R36S nao tem PvP)
ok('campos.getOrNull(18)' in mob, 'Mobile snapshot campo aditivo')
ok('put8(defesaPerfeitaTimer)' in ds and
   'defesaPerfeitaTimer=get8' in ds, '3DS snapshot campo aditivo')

# Spoilers novos existem e tem o tamanho da versao
renders = [
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '222-defesa-perfeita-soco-alex-nuscas.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '223-defesa-perfeita-chute-piu-alex.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '224-defesa-perfeita-cpu-darkness-alex.png', (960, 540)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '146-defesa-perfeita-soco-mushi-piu.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '147-defesa-perfeita-chute-nuscas-batuta.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '148-defesa-perfeita-cpu-alex-darkness.png', (800, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '101-defesa-perfeita-garra-darkness-mushi.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '102-defesa-perfeita-chute-alex-nuscas.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '103-defesa-perfeita-cpu-batuta-piu.png', (640, 480)),
]
for rel, tam in renders:
    p = H/rel
    ok(p.exists() and Image.open(p).size == tam,
       f'render {p.name} {tam}')

print(f'\n{len(falhas)} falha(s)' if falhas else
      '\nOK defesa perfeita: Mobile 0.35.0 / 3DS 0.29.0 / '
      'R36S v1.11.0, janela 6f, chip 0, metade/metade')
raise SystemExit(1 if falhas else 0)
