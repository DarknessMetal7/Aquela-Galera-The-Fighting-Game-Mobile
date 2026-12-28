#!/usr/bin/env python3
"""Auditoria intro/titulo 2026-12-27 (host, nao e aparelho).

Defeito alvo: no Mobile desenhado e no 3DS, os baloes da intro
(Darkness/Batuta/Nuscas/Piu, um por vez depois do soco) seguiam a
camera subindo; o ultimo (Piu) terminava com a fala cortada embaixo
(3DS: texto em y=555 numa tela virtual de 540) e o personagem ja
fora da tela (Mobile). No R36S os baloes acabam antes da camera.
Correcao: passo/duracao dos baloes 0,62/0,58 -> 0,52/0,48 nas duas,
mesma ordem/falas; fim do Piu em 5,59s com balao e personagem
inteiros na tela. Tambem confere presenca (10 amigos, Jhonatan
fora), titulo visivel, nada no canto e pular sem travar."""
import pathlib, re
M = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read_text(errors='ignore')
D = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c').read_text(errors='ignore')
R = pathlib.Path('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c').read_text(errors='ignore')
falhas = []
def ok(nome, cond):
    print(('OK   ' if cond else 'FALHA'), nome)
    if not cond: falhas.append(nome)

def suav(u):
    u = max(0.0, min(1.0, u)); return 1 - (1 - u) ** 3

def tempos(src, pad):
    m = re.search(pad, src)
    return (float(m.group(1)), float(m.group(2))) if m else (None, None)

# Mobile: iniBalao = 3.55f + k * PASSO ; t < iniBalao + DUR
mp, md = tempos(M, r'val iniBalao = 3\.55f \+ k \* ([\d.]+)f\s*\n\s*if \(t > iniBalao && t < iniBalao \+ ([\d.]+)f\)')
# 3DS: float ini=3.55f+k*PASSO; if(t>ini&&t<ini+DUR)
dp, dd = tempos(D, r'float ini=3\.55f\+k\*([\d.]+)f;\s*\n\s*if\(t>ini&&t<ini\+([\d.]+)f\)')
ok('tempos dos baloes lidos Mobile/3DS', None not in (mp, md, dp, dd))
ok('passo/duracao iguais Mobile=3DS', mp == dp and md == dd)

# fim do ultimo balao (k=3): balao inteiro e personagem na tela
for nome, passo, dur, cam_ini, cam_dur, cam_max, dy, alt in [
        ('Mobile', mp, md, 4.8, 3.2, 400, -272, 231),
        ('3DS', dp, dd, 4.6, 3.0, 360, -230, 218)]:
    fim = 3.55 + 3 * passo + dur
    cam = suav((fim - cam_ini) / cam_dur) * cam_max
    chao = 468 + cam
    bal_y = chao + dy
    # Mobile balao: caixa y-26..y+8 ; 3DS balaoM: caixa y-56..y+18, fala y+13
    caixa_fim = bal_y + (8 if nome == 'Mobile' else 18)
    fala_y = bal_y + (-2 if nome == 'Mobile' else 13)
    topo_personagem = chao - alt
    print(f'  {nome}: fim Piu t={fim:.2f} camY={cam:.0f} balaoY={bal_y:.0f} '
          f'caixa_fim={caixa_fim:.0f} falaY={fala_y:.0f} topo={topo_personagem:.0f}')
    ok(f'{nome}: balao do Piu inteiro na tela no fim (caixa<=540)',
       caixa_fim <= 540 and fala_y <= 540)
    ok(f'{nome}: Piu ainda visivel no fim do balao (topo<540)',
       topo_personagem < 540)
    ok(f'{nome}: baloes um por vez sem sobrepor (dur<=passo)', dur <= passo)

# R36S: baloes acabam em INTRO_CAMERA_T (antes da camera subir)
ok('R36S: balao some quando a camera sobe (introBalao<INTRO_CAMERA_T)',
   'if(t<INTRO_PREOCUPA_T||t>=INTRO_CAMERA_T) return -1;' in R)

# presenca: 10 amigos, Jhonatan fora, nas tres intros desenhadas
ok('Mobile intro: fundo Jao/Rafael/Gil/PV (7,9,10,11), amigos 0-3, Alex5/Mushi4',
   'val fundo = listOf(7, 9, 10, 11)' in M
   and 'val amigos = listOf(0, 1, 2, 3)' in M
   and 'desenharPoseIntro(c, 5, poseAlex' in M
   and 'desenharPoseIntro(c, 4, poseMushi' in M)
ok('3DS intro: fundo {7,9,10,11}, amigos {0,1,2,3}, faixa ORDEM_SELECAO 11 sem Jhonatan(8)',
   'static const int fundo[4]={7,9,10,11};' in D
   and 'static const int amigos[4]={0,1,2,3};' in D
   and '0,1,2,3,4,5,7,9,10,11,6' in D)
ok('R36S intro: tras {6,8,9,10} sem Jhonatan(7), frente 0-5',
   'static const int TRAS[4]={6,8,9,10};' in R
   and '"JÃO SEQUELA","JHONATAN BEAT BOX",' in R)
ok('falas/ordem iguais nas tres (Darkness/Batuta/Nuscas/Piu)',
   all(s in M and s in D and s in R
       for s in ['"Alex, calma!"', '"Eita!"', '"Carregando..."', '"Qua?!"']))

# titulo visivel + nada no canto + pular
ok('Mobile: logo centro intro/titulo, TOQUE NA TELA OU APERTE START, sem texto no canto',
   'TOQUE NA TELA OU APERTE START' in M
   and 'sem texto no canto/topo da intro' in M
   and 'desenharLogo(c, 192f, 322f)' in M)
ok('3DS: logo titulo, TOQUE OU APERTE START, sem placa/texto no canto',
   'TOQUE OU APERTE START' in D
   and 'sem placa/texto na cena nem no canto' in D)
ok('R36S: logo titulo, TOQUE OU APERTE START, sem escrito no canto',
   'TOQUE OU APERTE START' in R and 'sem escrito no canto' in R)
ok('pular: Mobile video toque/tecla/voltar+vigia, desenhada >0,25s; 3DS qualquer botao; R36S A avanca/B pula',
   'intro_video_sem_preparar' in M and 'KEYCODE_BUTTON_START' in M
   and 'Tela.INTRO -> if (tempoTela > 0.25f)' in M
   and 'if(down||++introTimer>636)' in D
   and 'introConfirma(); }' in R and 'introPulaMenu(); } /* B pula */' in R)
ok('anda sozinha: Mobile 10,6s, 3DS 636f, R36S titulo 575f',
   'Tela.INTRO -> if (tempoTela >= 10.6f) irPara(Tela.TITULO)' in M
   and '++introTimer>636' in D and '#define INTRO_TITULO_T 575' in R)

print('FALHAS', len(falhas))
raise SystemExit(1 if falhas else 0)
