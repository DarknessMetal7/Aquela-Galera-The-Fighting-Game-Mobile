#!/usr/bin/env python3
"""Auditoria do ATAQUE CRUZADO (crossup) em paridade:
Mobile 0.36.0/code95, 3DS 0.30.0, R36S v1.12.0.
Golpe aereo que cruza o centro do defensor avisa + som;
defesa = longe do oponente no contato (blockstun cruzado
exige trocar a guarda); CPU troca a guarda 25/55/85% e
tambem usa o cruzado; COMANDOS ensina; snapshot aditivo."""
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

ok('versionCode = 95' in gradle and
   'versionName = "0.36.0"' in gradle, 'Mobile 0.36.0/code95')
ok('#define VERSAO_JOGO "0.30.0"' in ds, '3DS 0.30.0')
ok('#define VERSAO "1.12.0"' in r36, 'R36S v1.12.0')
ok(port['attr']['desc'].startswith('v1.12.0: ATAQUE CRUZADO'),
   'port.json v1.12.0 no topo')

# Deteccao: aereo + ja cruzou o centro (virado oposto)
ok('val cruzado = !atacante.noChao() && tipo in 1..2 &&' in mob,
   'Mobile detecta cruzado aereo soco/chute')
ok('int cruzado=o->y>0&&tipo<=1&&' in ds,
   '3DS detecta cruzado aereo soco/chute')
ok('int cruzado = !ehProjetil && a->y<0 && tipo<=1 &&' in r36,
   'R36S detecta cruzado aereo sem projetil')

# Defesa longe do oponente no contato
ok('(!cruzado || alvo.segurandoTras)' in mob,
   'Mobile blockstun cruzado exige trocar a guarda')
ok('int tras=(o->x>=l->x?(h&KEY_LEFT):(h&KEY_RIGHT))!=0;' in ds,
   '3DS tras pelo lado do oponente (nao virado travado)')
ok('int backDef = o->x>=f->x? in->l : in->r;' in r36 and
   'f->blocking = backDef' in r36,
   'R36S guarda pelo lado do oponente (nao facing)')

# CPU troca a guarda 25/55/85, nunca sempre
ok('0 -> 0.25f; 2 -> 0.85f; else -> 0.55f' in mob,
   'Mobile CPU troca 25/55/85%')
ok('chTroca[3]={25,55,85}' in ds, '3DS CPU troca 25/55/85%')
ok('int chanceTroca=25+dificuldadeAtual()*10;' in r36,
   'R36S CPU troca 25+10*dif (25/55/85)')

# CPU usa o cruzado (pulo por cima + chute aereo tardio)
ok('cpuPuloCruzado' in mob and 'atacar(j2, 2)' in mob,
   'Mobile CPU usa cruzado')
ok('iaCruzado' in ds and 'chute=1;l->iaCruzado=0;' in ds,
   '3DS CPU usa cruzado')
ok('aiCruzado' in r36 and 'in->kick=1; f->aiCruzado=0;' in r36,
   'R36S CPU usa cruzado')

# Aviso + som proprio nas tres
for nome, txt in [('Mobile', mob), ('3DS', ds), ('R36S', r36)]:
    ok('ATAQUE CRUZADO!' in txt, f'{nome}: aviso ATAQUE CRUZADO!')
ok('"cruzado" ->' in mob, 'Mobile som proprio')
ok('SOM_CRUZADO' in audh and 'cruzadoSom' in aud,
   '3DS som proprio')
ok('somCruzado' in r36, 'R36S som proprio')
ok('pontuacaoArcade += 150' in mob and
   'somarPontos(150)' in ds, 'Mobile/3DS +150 pontos Arcade')

# COMANDOS ensina em pt-BR nas tres
ok('ATAQUE CRUZADO: pulo que passa por cima' in mob,
   'Mobile COMANDOS ensina')
ok('ATAQUE CRUZADO: pulo por cima bate do outro lado' in ds,
   '3DS COMANDOS ensina')
ok('ATAQUE CRUZADO: PULO POR CIMA BATE DO OUTRO LADO' in r36,
   'R36S pausa/comandos ensina')

# PvP snapshot aditivo (Mobile/3DS; R36S nao tem PvP)
ok('campos.getOrNull(19)' in mob, 'Mobile snapshot campo aditivo')
ok('put8(cruzadoTimer)' in ds and 'cruzadoTimer=get8' in ds,
   '3DS snapshot campo aditivo')

# Headless R36S cobre o cruzado
ok('ataque cruzado 1.12.0' in r36, 'R36S teste headless cruzado')

renders = [
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '225-cruzado-chute-piu-alex.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '226-cruzado-garra-darkness-nuscas.png', (960, 540)),
 ('workspace/jogo-luta-3ds/mobile/renders/'
  '227-cruzado-cpu-batuta-piu.png', (960, 540)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '149-cruzado-soco-mushi-piu.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '150-cruzado-chute-alex-darkness.png', (800, 480)),
 ('workspace/jogo-luta-3ds/3ds/renders/'
  '151-cruzado-cpu-nuscas-batuta.png', (800, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '104-cruzado-garra-darkness-alex.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '105-cruzado-chute-piu-mushi.png', (640, 480)),
 ('workspace/r36s-ports/aquela-galera/renders/'
  '106-cruzado-cpu-alex-nuscas.png', (640, 480)),
]
for rel, tam in renders:
    p = H/rel
    ok(p.exists() and Image.open(p).size == tam,
       f'render {p.name} {tam}')

print(f'\n{len(falhas)} falha(s)' if falhas else
      '\nOK ataque cruzado: Mobile 0.36.0 / 3DS 0.30.0 / '
      'R36S v1.12.0, guarda trocada, CPU 25/55/85%')
raise SystemExit(1 if falhas else 0)
