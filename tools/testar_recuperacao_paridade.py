#!/usr/bin/env python3
"""Auditoria da recuperacao em 2 tempos (Mobile 0.34.1 /
3DS 0.29.0 / R36S v1.11.0; 0.34.1/v1.10.1 = respingo roxo limpo): o membro volta pelo preparo e
assenta na guarda nas 3 versoes, sem mudar ticks totais da
recuperacao, hitbox (so quadros ativos), frame data nem
sprites. Confere tambem os spoilers novos."""
import pathlib, re, zipfile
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
r36 = (H/'workspace/r36s-ports/aquela-galera/src/main.c').read_text()

ok('versionCode = 94' in gradle and 'versionName = "0.35.0"' in gradle,
   'Mobile 0.35.0/code94')
ok('#define VERSAO_JOGO "0.29.0"' in ds, '3DS 0.29.0')
ok('#define VERSAO "1.11.0"' in r36, 'R36S v1.11.0')

# Mobile: clips de golpe com 6 quadros, volta pelo preparo
for nome, base, ticks_rec in [('SOCO', 'soco', 5), ('CHUTE', 'chute', 6),
                              ('ESPECIAL', 'especial', 7)]:
    bloco = re.search(rf'val CLIP_{nome} = ClipAnim\("{base}", listOf\((.*?)\)'
                      r', loop = false\)', mob, re.S).group(1)
    qs = re.findall(r'QuadroAnim\("(\w+)", (\d+)', bloco)
    poses = [q[0] for q in qs]
    ok(poses == [base+'2', base+'2', base, base, base+'2', 'idle2'],
       f'Mobile {base}: 6 quadros {poses}')
    ok(int(qs[4][1]) + int(qs[5][1]) == ticks_rec,
       f'Mobile {base}: ticks da recuperacao somam {ticks_rec} (antes)')
    ok(bloco.count('hit = HIT_') == 2,
       f'Mobile {base}: hitbox so nos 2 quadros ativos')
    dxs = [float(x) for x in re.findall(r'dx = (-?[\d.]+)f', bloco)]
    ok(dxs[5] < dxs[4] < dxs[3],
       f'Mobile {base}: dx da volta intermediario {dxs[3]}->{dxs[4]}'
       f'->{dxs[5]}')
ok('indiceFaseFrac(clip, 4, 6,' in mob,
   'Mobile: recuperacao mapeada nos quadros 4-5 pelos ticks')

# 3DS: idem, com fronteira meioRecuperacao compartilhada
for nome, volta, ticks_rec in [('SOCO', 'FR_SOCO2', 3),
                               ('CHUTE', 'FR_CHUTE2', 4),
                               ('ESPECIAL', 'FR_ESP2', 4)]:
    bloco = re.search(rf'CLIP_{nome}_Q\[6\]=\{{(.*?)}};', ds, re.S).group(1)
    linhas = re.findall(r'CQ\((\w+),(\d+),(-?\d+)', bloco)
    ok(len(linhas) == 6 and linhas[4][0] == volta
       and linhas[5][0] == 'FR_IDLE2',
       f'3DS {nome}: 6 quadros, volta {volta} -> guarda')
    ok(int(linhas[4][1]) + int(linhas[5][1]) == ticks_rec,
       f'3DS {nome}: ticks da recuperacao somam {ticks_rec} (antes)')
    dxs = [int(x[2]) for x in linhas]
    ok(dxs[5] < dxs[4] < dxs[3],
       f'3DS {nome}: dx da volta intermediario {dxs[3]}->{dxs[4]}'
       f'->{dxs[5]}')
    ok(bloco.count(',0,0,0,0)') == 4,
       f'3DS {nome}: sem hitbox fora dos quadros ativos')
ok('meioRecuperacao(l->pose' in ds and 'int b[7]' in ds
   and 'qi>5' in ds and 'qi==5' in ds,
   '3DS: fronteira da recuperacao igual no quadro e no inbetween')
ok('{"soco",CLIP_SOCO_Q,6,0}' in ds
   and '{"chute",CLIP_CHUTE_Q,6,0}' in ds
   and '{"especial",CLIP_ESPECIAL_Q,6,0}' in ds,
   '3DS: CLIPS com 6 quadros nos golpes')

# R36S: guarda idle2 no fim da recuperacao, agachado intacto
ok('f->actT>=16?POSE_IDLE2' in r36, 'R36S soco assenta na guarda')
ok('f->actT>=25?POSE_IDLE2' in r36, 'R36S chute assenta na guarda')
ok(r36.count('f->actT>=g.total-4) return POSE_IDLE2') == 2,
   'R36S especial e garra assentam na guarda')
ok('f->actT<4||f->actT>=12?POSE_AGACH:POSE_AGACH2' in r36
   and 'f->actT<8||f->actT>=19?POSE_AGACH:POSE_AGACH2' in r36,
   'R36S golpe agachado continua agachado na volta')

spr_m = list((H/'workspace/jogo-luta-3ds/mobile/app/src/main/assets/'
              'sprites').rglob('*.png'))
spr_r = list((H/'workspace/r36s-ports/aquela-galera/gamedata/'
              'sprites').rglob('*.png'))
ok(len(spr_m) == 180, f'Mobile 180 sprites skin1 ({len(spr_m)})')
ok(len(spr_r) == 180, f'R36S 180 sprites skin1 ({len(spr_r)})')
gfx = zipfile.ZipFile(H/'workspace/jogo-luta-3ds/3ds/gfx.zip')
ok(len(gfx.namelist()) == 304, '3DS gfx.zip 304 arquivos sem mudanca')

for rel, tam in [
  ('jogo-luta-3ds/mobile/renders/217-recuperacao-garra-darkness-alex.png', (960, 540)),
  ('jogo-luta-3ds/mobile/renders/218-recuperacao-chute-piu-mushi.png', (960, 540)),
  ('jogo-luta-3ds/mobile/renders/219-recuperacao-soco-batuta-nuscas.png', (960, 540)),
  ('jogo-luta-3ds/mobile/renders/220-recuperacao-chute-alex-piu.png', (960, 540)),
  ('jogo-luta-3ds/3ds/renders/142-recuperacao-soco-mushi-nuscas.png', (800, 480)),
  ('jogo-luta-3ds/3ds/renders/143-recuperacao-chute-nuscas-batuta.png', (800, 480)),
  ('jogo-luta-3ds/3ds/renders/144-recuperacao-soco-piu-alex.png', (800, 480)),
  ('r36s-ports/aquela-galera/renders/97-recuperacao-garra-darkness-mushi.png', (640, 480)),
  ('r36s-ports/aquela-galera/renders/98-recuperacao-soco-alex-nuscas.png', (640, 480)),
  ('r36s-ports/aquela-galera/renders/99-recuperacao-chute-batuta-piu.png', (640, 480))]:
    p = H/'workspace'/rel
    ok(p.exists() and Image.open(p).size == tam, f'render {rel}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}')
    raise SystemExit(1)
print('OK paridade: recuperacao em 2 tempos nas 3 versoes, '
      'renders 217-220/142-144/97-99')
