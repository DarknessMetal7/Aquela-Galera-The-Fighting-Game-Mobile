#!/usr/bin/env python3
"""Auditoria: CPU ANTI-AEREO DEDICADO nas 3 versoes.
Introduzido em Mobile 0.33.0/3DS 0.27.0/R36S v1.9.0;
versoes atuais 0.35.0/code94, 0.29.0, v1.11.0 (defesa perfeita).
Regra unica: le a trajetoria do pulo de APROXIMACAO (pulo pra
tras/vertical longe ignorado), UMA decisao por pulo com chance
por dificuldade (nunca perfeita), ferramenta pela distancia/
altura, cedo demais espera sem whiffar, tarde demais defende
EM PE. No 3DS o soco/garra e o anti-aereo (hitbox alta) e o
chute baixo so pega pulo baixo de longe; Mobile/R36S chute de
longe e soco/garra de perto. Sprites/HUD A/logo intocados."""
import pathlib, re, zipfile
H = pathlib.Path.home()
KT = (H/'workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/'
      'darknessmetal7/guigofighters/MainActivity.kt').read_text()
GR = (H/'workspace/jogo-luta-3ds/mobile/app/build.gradle.kts').read_text()
DS = (H/'workspace/jogo-luta-3ds/3ds/source/main.c').read_text()
R3 = (H/'workspace/r36s-ports/aquela-galera/src/main.c').read_text()
PJ = (H/'workspace/r36s-ports/aquela-galera/port.json').read_text()
falhas = []
def ok(c, n):
    print(('OK  ' if c else 'FALHA ') + n)
    if not c: falhas.append(n)

# versoes nas 3 (tela + cabecalho + pacote)
ok('versionCode = 94' in GR and '"0.35.0"' in GR, 'Mobile 0.35.0 code 94')
ok('0.33.0 (CPU ANTI-AEREO' in KT, 'historico Mobile 0.33.0 no cabecalho')
ok('#define VERSAO_JOGO "0.29.0"' in DS, '3DS VERSAO_JOGO 0.29.0 na tela')
ok('0.27.0 (CPU ANTI-AEREO' in DS, 'historico 3DS 0.27.0 no cabecalho')
ok('#define VERSAO "1.11.0"' in R3, 'R36S VERSAO 1.11.0 na tela')
ok('1.9.0: CPU ANTI-AEREO DEDICADO' in R3, 'cabecalho R36S 1.9.0')
ok('v1.9.0' in PJ, 'port.json R36S v1.9.0')

# trajetoria: so aproximacao, uma decisao por pulo, chance
ok('(j2.x - j1.x) * j1.vx > 0f' in KT and 'cpuAntiAereo' in KT
   and 'if (j1.noChao()) cpuAntiAereo = 0' in KT,
   'Mobile le trajetoria, 1 decisao por pulo')
ok('0 -> 0.20f; 2 -> 0.85f; else -> 0.55f' in KT,
   'Mobile chance anti-aereo 20/55/85')
ok('dist > 128f) 2 else 1' in KT
   and 'fechaAa <= startupAa + ativoAa * 0.8f' in KT,
   'Mobile chute longe / soco perto, janela ativa cobre chegada')
ok('tardeAa' in KT and 'j2.agachado = false' in KT,
   'Mobile tarde demais defende em pe')
ok('(l->x-o->x)*o->vx>0' in DS and 'iaAntiAereo' in DS
   and 'if(o->y==0)l->iaAntiAereo=0' in DS,
   '3DS le trajetoria, 1 decisao por pulo')
ok('chAA[3]={18,52,82}' in DS, '3DS chance anti-aereo 18/52/82')
ok('dist>58&&o->y<=44' in DS
   and 'fechaAa<=fdAa->startup+fdAa->active-1' in DS,
   '3DS soco/garra anti-aereo, chute so pulo baixo de longe')
ok('l->iaDefBaixo=l->iaAntiAereo==3?0' in DS,
   '3DS tarde demais defende em pe (nunca agachado)')
ok('(f->x-o->x)*o->vx>0' in R3 and 'aiAntiAereo' in R3
   and 'if(o->y==0) f->aiAntiAereo=0' in R3,
   'R36S le trajetoria, 1 decisao por pulo (antes so defendia)')
ok('chanceAa=18+dificuldade*11' in R3,
   'R36S chance anti-aereo por dificuldade (dif1=29, dif6=84)')
ok('dist>105&&alturaAa<150' in R3
   and 'fechaAa>gAa.startup+gAa.active-2' in R3,
   'R36S chute longe / soco perto, cedo demais vigia sem whiff')
ok('tardeAa=dist<48&&alturaAa<62&&o->vy>0' in R3,
   'R36S tarde demais defende em pe')
ok('cpu anti-aereo 1.9.0' in R3 and 'nTras!=0' in R3
   and 'nCedo!=0' in R3 and 'nRepete!=0' in R3,
   'R36S teste headless mede anti-aereo (tras/cedo/repete = 0)')

# comandos ensinam; regras visuais intactas
ok('Pulo de aproximação pode tomar ANTI-AÉREO' in KT,
   'Mobile comandos ensinam o anti-aereo')
ok('pulo de aproximacao pode tomar anti-aereo' in DS,
   '3DS comandos ensinam o anti-aereo')
for nome, src in (('Mobile', KT), ('3DS', DS), ('R36S', R3)):
    codigo = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    codigo = '\n'.join(l for l in codigo.splitlines()
                       if not l.strip().startswith(('*', '//')))
    ok('CONTRA-ATAQUE!' in codigo and 'HITS!' not in codigo,
       f'{nome} aviso pt-BR, sem HITS!')
    ok('raposa' not in codigo.lower(), f'{nome} sem raposa no codigo')
spr_m = list((H/'workspace/jogo-luta-3ds/mobile/app/src/main/assets/'
              'sprites').rglob('*.png'))
spr_r = list((H/'workspace/r36s-ports/aquela-galera/gamedata/'
              'sprites').rglob('*.png'))
ok(len(spr_m) == 180, f'Mobile 180 sprites skin1 ({len(spr_m)})')
ok(len(spr_r) == 180, f'R36S 180 sprites skin1 ({len(spr_r)})')
gfx = zipfile.ZipFile(H/'workspace/jogo-luta-3ds/3ds/gfx.zip')
ok(len(gfx.namelist()) == 304, '3DS gfx.zip 304 arquivos sem mudanca')

# spoilers novos nos tamanhos certos
from PIL import Image
for rel, tam in [
  ('jogo-luta-3ds/mobile/renders/213-cpu-anti-aereo-piu-alex.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/214-cpu-anti-aereo-nuscas-darkness.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/215-cpu-anti-aereo-alex-batuta.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/216-cpu-defende-pulo-mushi-nuscas.png',(960,540)),
  ('jogo-luta-3ds/3ds/renders/139-cpu-anti-aereo-piu-batuta.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/140-cpu-anti-aereo-alex-darkness.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/141-cpu-defende-pulo-nuscas-mushi.png',(800,480)),
  ('r36s-ports/aquela-galera/renders/94-cpu-anti-aereo-mushi-piu.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/95-cpu-anti-aereo-alex-darkness.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/96-cpu-anti-aereo-piu-nuscas.png',(640,480))]:
    p = H/'workspace'/rel
    ok(p.exists() and Image.open(p).size == tam, f'render {rel}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}'); raise SystemExit(1)
print('OK paridade: CPU anti-aereo dedicado nas 3 versoes, '
      'renders 213-216/139-141/94-96')
