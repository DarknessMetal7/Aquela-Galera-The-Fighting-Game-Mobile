#!/usr/bin/env python3
"""Auditoria intro/historia/final 2026-12-27: checagens nas 3 versoes.
Nao prova aparelho; prova fluxo/guardas/listas no codigo atual.
Defeito alvo: listas de quem usa a cena de historia propria no final
divergem entre cenas/versoes (campeao cai no clip de vitoria reciclado
mesmo tendo cena propria dos 11)."""
import pathlib, re, sys
M = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read_text(errors='ignore')
D = pathlib.Path('/home/hatch/workspace/jogo-luta-3ds/3ds/source/main.c').read_text(errors='ignore')
R = pathlib.Path('/home/hatch/workspace/r36s-ports/aquela-galera/src/main.c').read_text(errors='ignore')
falhas = []
def ok(nome, cond):
    print(('OK   ' if cond else 'FALHA'), nome)
    if not cond: falhas.append(nome)
def cadeias(s, var, espacado):
    """listas de numeros das cadeias var==n||var==n... (4+ itens)"""
    sep = r' \|\| ' if espacado else r'\|\|'
    eq = ' == ' if espacado else '=='
    pad = re.escape(var) + eq + r'(\d+)((?:' + sep + re.escape(var) + eq + r'\d+){4,})'
    out = []
    for m in re.finditer(pad, s):
        out.append([int(m.group(1))] + [int(x) for x in re.findall(r'== ?(\d+)', m.group(2))])
    return out

# ---- INTRO ----
ok('mobile: video intro zOrder+skip toque/tecla/voltar+vigia 4s fallback desenhada',
   'vv.setZOrderMediaOverlay(true)' in M and 'intro_video_sem_preparar' in M
   and 'paraIntroDesenhada = true' in M and 'KEYCODE_BUTTON_START' in M)
ok('mobile: intro desenhada 10,6s, pula >0,25s, logo+TOQUE, sem texto no canto',
   'Tela.INTRO -> if (tempoTela >= 10.6f) irPara(Tela.TITULO)' in M
   and 'TOQUE NA TELA OU APERTE START' in M
   and 'sem texto no canto/topo da intro' in M)
ok('3ds: intro 636f=10,6s pula em qualquer botao, sem texto no canto',
   '++introTimer>636' in D and 'sem placa/texto na cena nem no canto' in D
   and 'TOQUE OU APERTE START' in D)
ok('r36s: intro titulo 575f, A avanca/B pula, sem escrito no canto',
   '#define INTRO_TITULO_T 575' in R and 'introPulaMenu' in R
   and 'sem escrito no canto' in R and 'TOQUE OU APERTE START' in R)

# ---- HISTORIA INICIO / INTERLUDIO ----
ok('mobile: historia inicio 6s/interludio 4s, toque/PULAR comecam a luta',
   '(if (historiaInterludio) 4f else 6f)' in M
   and 'historiaInterludio = true' in M and 'historiaProximoIdx =' in M)
ok('3ds: historia 360f/interludio 240f, A comeca B pula, guarda 12f',
   '(historiaInterludio?240:360)' in D and 'abrirHistoriaInterludio' in D
   and 'historiaInicioTimer>12' in D)
ok('r36s: historia 360f/interludio 240f, A comeca B pula, guarda 12f',
   '(historiaInterludio?240:360)' in R and 'abreHistoriaInterludio' in R
   and 'historiaInicioT>12' in R)
ok('historia propria dos 11 existe nas tres (clip/tabela)',
   all(n in M for n in ['CLIP_HISTORIA_DARKNESS','CLIP_HISTORIA_SOMBRA','CLIP_HISTORIA_PV'])
   and 'CLIP_CENA_HISTORIA_SOMBRA' in D and 'CLIP_CENA_HISTORIA_PV' in D
   and 'CENA_HISTORIA_SOMBRA' in R and 'CENA_HISTORIA_PV' in R)

# ---- FINAL: fluxo ----
ok('mobile: final 4 cenas 5/6/5/4,5s, avanca/pula pro ending, autosave armado',
   'duracoesCutscene = listOf(5f, 6f, 5f, 4.5f)' in M
   and 'terminarCutscene()' in M and 'salvarAoVoltarMenuPendente = true' in M)
ok('3ds: final ENDING_DUR 300/360/300/270, B pula pra tela FINAL',
   'ENDING_DUR[4]={300,360,300,270}' in D and 'endingCena=4;endingTimer=0;' in D)
ok('r36s: final 4 cenas total 1230f, A avanca B pula, autosave armado',
   'FINAL_CENA_INICIO[FINAL_CENAS+1]={0,270,600,930,1230}' in R
   and 'finalPula' in R and 'salvarAoVoltarMenu=1' in R)

# ---- FINAL: cena propria do campeao em TODAS as cenas (defeito alvo) ----
# Mobile/3DS IDs: 0..7,9,10,11 = 11 jogaveis (8 Jhonatan fora, 6 Sombra)
TODOS = [0,1,2,3,4,5,6,7,9,10,11]
m_end = cadeias(M, 'endingIdx', True)
ok('mobile: cena 1 do final usa historia propria dos 11 (incl. Sombra 6)',
   len(m_end) >= 2 and all(sorted(c) == TODOS for c in m_end))
d_end = cadeias(D, 'endingQuem', False)
ok('3ds: cena 1 do final usa historia propria dos 11 (incl. PV 11)',
   len(d_end) >= 2 and all(sorted(c) == TODOS for c in d_end))
# R36S IDs: ativos 0..6,8,9,10 + selShadow (Sombra); cenas 2/3 usam id==
r_id = cadeias(R, 'id', False)
ok('r36s: cenas 2/3 do final usam historia propria dos ativos (incl. Jao 6/Gil 9/PV 10)',
   len(r_id) >= 2 and all(sorted(c) == [0,1,2,3,4,5,6,8,9,10] for c in r_id))

# ---- textos cabem (maior linha de historia/final) ----
def maior_linha(seg):
    return max((len(x) for x in re.findall(r'"([^"]*)"', seg)), default=0)
i = M.find('fun textosHistoriaInicio'); j = M.find('\n    private fun ', i + 10)
ok('mobile: linhas de historia <= 48 chars (painel 516px, fonte 21)',
   maior_linha(M[i:j]) <= 48)
i = M.find('fun textosEnding'); j = M.find('fun textosHistoriaInicio', i)
ok('mobile: linhas do final <= 48 chars (legenda 924px, fonte 20)',
   maior_linha(M[i:j]) <= 48)

print(f"\nFALHAS {len(falhas)}")
sys.exit(1 if falhas else 0)
