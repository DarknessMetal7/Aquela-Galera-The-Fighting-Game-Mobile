#!/usr/bin/env python3
"""Auditoria: CPU LE A PREPARACAO nas 3 versoes.
Mobile 0.32.0/code90, 3DS 0.26.0, R36S v1.8.0.
Regra unica: CPU interrompe preparacao lenta de perto so quando
a conta de frames fecha (golpe rapido ativo antes do startup
acabar, com margem), dentro do alcance, chance por dificuldade;
nao soca armadura/invulneravel/sumico; pune recuperacao de
whiff e provocacao colada. VERSAO do R36S corrigida (era 1.7.3
preso na tela, deveria acompanhar a versao do pacote)."""
import pathlib, re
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
ok('0.32.0 (CPU LE A PREPARACAO' in KT, 'historico Mobile 0.32.0')
ok('#define VERSAO_JOGO "0.29.0"' in DS, '3DS VERSAO_JOGO 0.29.0 na tela')
ok('0.26.0 (CPU LE A PREPARACAO' in DS, 'historico 3DS 0.26.0')
ok('#define VERSAO "1.11.0"' in R3, 'R36S VERSAO 1.11.0 na tela')
ok('#define VERSAO "1.7.3"' not in R3, 'R36S sem VERSAO velho 1.7.3')
ok('1.8.0: CPU LE A PREPARACAO' in R3, 'cabecalho R36S 1.8.0')
ok('v1.8.0' in PJ, 'port.json R36S v1.8.0')

# leitura da preparacao: conta de frames + alcance + dificuldade
ok('restanteStartup >= startupRapidoCpu + 0.030f' in KT
   and 'dist <= 152f' in KT, 'Mobile conta de frames + alcance')
ok('0 -> 0.18f; 2 -> 0.82f; else -> 0.52f' in KT,
   'Mobile chance por dificuldade 18/52/82')
ok('j1.invulnT <= 0f && j1.contraT <= 0f' in KT,
   'Mobile nao soca invulneravel/postura do Mushi')
ok('restaStartup>=FRAMES[l->quem][MOV_SOCO].startup+2' in DS
   and 'dist<=63' in DS, '3DS conta de frames + alcance')
ok('chContra[3]={12,42,72}' in DS, '3DS chance por dificuldade 12/42/72')
ok('o->invuln==0&&o->armaduraTimer==0' in DS
   and 'o->atkMov!=MOV_TRAS' in DS,
   '3DS nao soca armadura/invulneravel/recuo')
ok('restaStartup>=golpeDe(ACT_PUNCH,0,0).startup+2' in R3
   and 'dist<=108' in R3, 'R36S conta de frames + alcance')
ok('chanceLeitura=16+dificuldade*9' in R3,
   'R36S chance por dificuldade')
ok('!(o->ch==1&&o->act==ACT_SPECIAL)' in R3
   and 'o->ch==5&&o->act==ACT_SPECIAL&&o->actT<13' in R3,
   'R36S nao soca armadura do Batuta nem sumico do Alex')

# punicao de recuperacao / provocacao
ok('dist<73&&!o->atkConectou' in DS, '3DS pune whiff ate 72px')
ok('!o->hasHit' in R3 and 'ACT_TAUNT' in R3
   and 'aiLeitura' in R3, 'R36S pune whiff/provocacao, 1 leitura')
ok('j1.ataque == 4' in KT, 'Mobile pune provocacao de perto')

# comandos ensinam; pt-BR e regras visuais intactas
ok('especial lento de perto pode ser interrompido' in KT,
   'Mobile comandos ensinam a leitura')
ok('especial lento de perto pode ser interrompido' in DS,
   '3DS comandos ensinam a leitura')
for nome, src in (('Mobile', KT), ('3DS', DS), ('R36S', R3)):
    codigo = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    codigo = '\n'.join(l for l in codigo.splitlines()
                       if not l.strip().startswith(('*', '//')))
    ok('CONTRA-ATAQUE!' in codigo and 'HITS!' not in codigo,
       f'{nome} aviso pt-BR, sem HITS!')
    ok('raposa' not in codigo.lower(), f'{nome} sem raposa no codigo')

# spoilers novos nos tamanhos certos
from PIL import Image
for rel, tam in [
  ('jogo-luta-3ds/mobile/renders/209-cpu-le-preparacao-mushi-alex.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/210-cpu-le-preparacao-piu-darkness.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/211-cpu-le-preparacao-alex-nuscas.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/212-cpu-pune-recuperacao-nuscas-mushi.png',(960,540)),
  ('jogo-luta-3ds/3ds/renders/136-cpu-le-preparacao-piu-batuta.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/137-cpu-le-preparacao-mushi-darkness.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/138-cpu-pune-recuperacao-alex-piu.png',(800,480)),
  ('r36s-ports/aquela-galera/renders/91-cpu-le-preparacao-mushi-piu.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/92-cpu-le-preparacao-alex-darkness.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/93-cpu-pune-provocacao-nuscas-alex.png',(640,480))]:
    p = H/'workspace'/rel
    ok(p.exists() and Image.open(p).size == tam, f'render {rel}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}'); raise SystemExit(1)
print('OK paridade: CPU le a preparacao + pune recuperacao '
      'nas 3 versoes, renders 209-212/136-138/91-93')
