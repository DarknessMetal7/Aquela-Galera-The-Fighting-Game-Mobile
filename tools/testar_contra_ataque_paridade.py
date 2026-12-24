#!/usr/bin/env python3
"""Auditoria paridade contra-ataque + escala de combo nas 3 versoes.
Mobile 0.40.0/code99, 3DS 0.34.0, R36S v1.16.0 (som proprio).
Regra unica: acertar na preparacao (startup) = +20% dano, +3f
hitstun, +1f hitstop, aviso CONTRA-ATAQUE!, som proprio nas 3
(estalo agudo subindo, so acerto de verdade); combo decresce
100/90/80/68/56/45%; contador ACERTOS! em pt-BR (nunca HITS!)."""
import pathlib, re
H = pathlib.Path.home()
KT = (H/'workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/'
      'darknessmetal7/guigofighters/MainActivity.kt').read_text()
GR = (H/'workspace/jogo-luta-3ds/mobile/app/build.gradle.kts').read_text()
DS = (H/'workspace/jogo-luta-3ds/3ds/source/main.c').read_text()
R3 = (H/'workspace/r36s-ports/aquela-galera/src/main.c').read_text()
falhas = []
def ok(c, n):
    print(('OK  ' if c else 'FALHA ') + n)
    if not c: falhas.append(n)

ok('versionCode = 100' in GR and '"0.41.0"' in GR, 'Mobile 0.41.0 code 100')
ok('0.32.0 (CPU LE A PREPARACAO' in KT, 'historico Mobile 0.32.0')
ok('#define VERSAO_JOGO "0.35.0"' in DS, '3DS VERSAO_JOGO 0.35.0 na tela')
ok('0.26.0 (CPU LE A PREPARACAO' in DS, 'historico 3DS 0.26.0')
ok('1.8.0: CPU LE A PREPARACAO' in R3, 'cabecalho R36S 1.8.0')
ok('#define VERSAO "1.17.0"' in R3, 'R36S VERSAO 1.17.0 na tela')

# contra-ataque nas 3
ok('dano *= 1.20f' in KT and 'CONTRA-ATAQUE!' in KT, 'Mobile +20% + aviso')
ok('contraAtaque && !defendeu && !escudado) contraT = 0.9f' in KT,
   'Mobile aviso so em acerto de verdade')
ok('dano=(dano*6+4)/5;hitstun+=3' in DS and
   'textoContornoM("CONTRA-ATAQUE!"' in DS, '3DS +20% +3f + aviso')
ok('l->atkTotal-l->atkTimer<l->atkStartup' in DS and
   'l->tauntTimer==0' in DS, '3DS so na preparacao, provocacao nao')
ok('somarPontos(200)' in DS, '3DS +200 pontos Arcade')
ok('put8(contraTimer);put8(contraDono)' in DS and
   'contraTimer=get8(b,&p)' in DS, '3DS snapshot PvP leva o aviso')
ok('dmg=(dmg*6+4)/5; hitstun+=3' in R3 and
   '"CONTRA-ATAQUE!"' in R3, 'R36S +20% +3f + aviso')
ok('d->actT<golpeLutador(d).startup' in R3, 'R36S so na preparacao')
ok('(contraAtaque?1:0)' in DS and '(contraAtaque?1:0)' in R3 and
   'if (contraAtaque && !defendeu) 1 else 0' in KT,
   'hitstop +1f nas 3')

# som proprio nas 3 (0.40.0/0.34.0/1.16.0): estalo subindo,
# prioridade abaixo da punicao e acima do cruzado
ok('"contraAtaque" -> { dur = 0.20; f0 = 3.0; f1 = 5.2' in KT and
   'somLutador(atacante, "contraAtaque", 1f)' in KT,
   'Mobile som proprio do contra-ataque')
AH = (H/'workspace/jogo-luta-3ds/3ds/source/audio.h').read_text()
AC = (H/'workspace/jogo-luta-3ds/3ds/source/audio.c').read_text()
ok('SOM_CONTRA_ATAQUE' in AH and 'contraAtaqueSom=fecharRender' in AC
   and 'contraAtaque?SOM_CONTRA_ATAQUE' in DS,
   '3DS SOM_CONTRA_ATAQUE sintetizado e tocado')
ok('somContraAtaque' in R3 and 'else if(contraAtaque) somContraAtaque()' in R3,
   'R36S somContraAtaque tocado')

# escala de combo identica 100/90/80/68/56/45
ok(all(s in KT for s in ('1 -> 0.90f','2 -> 0.80f','3 -> 0.68f',
   '4 -> 0.56f','else -> 0.45f')), 'Mobile escala 90/80/68/56/45')
for nome, src in (('3DS', DS), ('R36S', R3)):
    ok('comboHits==1?90:comboHits==2?80:comboHits==3?68' in src
       or 'a->combo==1?90:a->combo==2?80:a->combo==3?68' in src,
       f'{nome} escala 90/80/68/56/45')
ok('100-comboHits*10' not in DS, '3DS sem escala antiga 70/60/50')

# pt-BR: ACERTOS! nas 3, HITS! em nenhuma (fora comentario historico)
for nome, src in (('Mobile', KT), ('3DS', DS), ('R36S', R3)):
    codigo = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    codigo = '\n'.join(l for l in codigo.splitlines()
                       if not l.strip().startswith(('*','//')))
    ok('ACERTOS!' in codigo and 'HITS!' not in codigo,
       f'{nome} contador ACERTOS! pt-BR')
    ok('raposa' not in codigo.lower(), f'{nome} sem raposa no codigo')

# comandos ensinam a mecanica
ok('CONTRA-ATAQUE (+20% de dano)' in KT, 'Mobile comandos ensinam')
ok('Contra-ataque: acertar na preparacao = +20%' in DS,
   '3DS comandos ensinam')
ok('CONTRA-ATAQUE: ACERTE QUEM ESTA PREPARANDO O GOLPE = +20%' in R3,
   'R36S pausa/comandos ensina (1.16.0)')

# renders novos existem nos tamanhos certos
from PIL import Image
for rel, tam in [
  ('jogo-luta-3ds/mobile/renders/205-contra-ataque-darkness-alex.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/206-contra-ataque-nuscas-mushi.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/207-contra-ataque-batuta-piu.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/208-contra-ataque-alex-darkness.png',(960,540)),
  ('jogo-luta-3ds/3ds/renders/133-contra-ataque-mushi-alex.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/134-contra-ataque-nuscas-piu.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/135-combo-acertos-batuta-nuscas.png',(800,480)),
  ('r36s-ports/aquela-galera/renders/88-contra-ataque-darkness-mushi.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/89-contra-ataque-piu-alex.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/90-combo-acertos-alex-batuta.png',(640,480)),
  ('jogo-luta-3ds/mobile/renders/237-contra-ataque-som-alex-darkness.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/238-contra-ataque-som-mushi-batuta.png',(960,540)),
  ('jogo-luta-3ds/mobile/renders/239-contra-ataque-som-cpu-piu-nuscas.png',(960,540)),
  ('jogo-luta-3ds/3ds/renders/161-contra-ataque-som-alex-mushi.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/162-contra-ataque-som-nuscas-piu.png',(800,480)),
  ('jogo-luta-3ds/3ds/renders/163-contra-ataque-som-cpu-batuta-darkness.png',(800,480)),
  ('r36s-ports/aquela-galera/renders/116-contra-ataque-som-alex-piu.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/117-contra-ataque-som-darkness-mushi.png',(640,480)),
  ('r36s-ports/aquela-galera/renders/118-contra-ataque-som-cpu-batuta-nuscas.png',(640,480))]:
    p = H/'workspace'/rel
    ok(p.exists() and Image.open(p).size == tam, f'render {rel}')

print()
if falhas:
    print(f'{len(falhas)} FALHA(S): {falhas}'); raise SystemExit(1)
print('OK paridade: contra-ataque + escala de combo + ACERTOS! '
      'nas 3 versoes + som proprio, renders 237-239/161-163/116-118')
