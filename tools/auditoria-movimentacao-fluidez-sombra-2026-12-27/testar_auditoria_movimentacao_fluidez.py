#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Sombra (2026-12-27).

Prova: clips proprios de corrida/dash/freada/pouso/andar-tras/
virar-defesa com a mesma pose repetida 3-18 quadros (andar-tras
18/18 travado) e troca de estilo do Mobile sem esperar estar
livre (blockstun/tonto/rolamento/levantar) e sem taunt curto,
divergindo de 3DS (ocupado+taunt 22f) e R36S (act livre+taunt).
Correcao so com pose existente; ticks/hit/hurt intactos.
"""
import re, os, sys
ROOT = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
SRC = open(f'{ROOT}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt').read()

def balanced(s, i):
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '(': depth += 1
        elif s[j] == ')':
            depth -= 1
            if depth == 0: return s[i+1:j]
    raise ValueError('parenteses')

clips = {}
for m in re.finditer(r'val (CLIP_\w+) by lazy \{ ClipAnim\("([^"]+)", listOf\(', SRC):
    body = balanced(SRC, m.end() - 1)
    frames = []
    for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
        fbody = balanced(body, body.index('(', fm.start()))
        frames.append(dict(pose=fm.group(1), ticks=int(fm.group(2)),
                           hit=('hit =' in fbody)))
    clips[m.group(1)] = frames

falhas = []
def check(cond, msg):
    print(('OK   ' if cond else 'FALHA') + ' ' + msg)
    if not cond: falhas.append(msg)

def runs(fr):
    out, i = [], 0
    while i < len(fr):
        j = i
        while j + 1 < len(fr) and fr[j+1]['pose'] == fr[i]['pose']: j += 1
        if j > i: out.append((i, j, fr[i]['pose']))
        i = j + 1
    return out

names = [n for n in clips if n.endswith('_SOMBRA')]
check(len(names) == 49 and sum(len(clips[n]) for n in names) == 696,
      f'Sombra inventario 49 clips/696 quadros ({len(names)}/{sum(len(clips[n]) for n in names)})')
check(not any(f['hit'] for n in names for f in clips[n]),
      'Sombra sem golpe proprio com hit (copia o estilo)')

for n in ['CLIP_CORRIDA_INICIO_SOMBRA','CLIP_CORRIDA_INICIO_PARADO_SOMBRA',
          'CLIP_VIRAR_CORRIDA_SOMBRA','CLIP_DASH_FRENTE_SOMBRA',
          'CLIP_FREDA_SOMBRA','CLIP_POUSO_CORRIDA_SOMBRA',
          'CLIP_ANDAR_TRAS_SOMBRA','CLIP_VIRAR_DEFESA_SOMBRA',
          'CLIP_CORRER_SOMBRA','CLIP_ANDAR_SOMBRA']:
    fr = clips[n]
    check(not [r for r in runs(fr) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({[r for r in runs(fr) if r[1]-r[0]>=2]})')

poses = ['correr2','correr3','correr4','correr5','correr6',
         'so8_correr_manto_baixo','so3_correr_passada_baixa',
         't_correr_aereo','so4_correr_manto_voando','so2_correr_manto',
         'so7_correr_inclinado_manto','so5_correr_inclinado_manto',
         'so4_andar_tras_passo_manto','t_andar_passagem',
         't_andar_calcanhar','so2_andar_passada',
         'so3_andar_passo_cruzado','so5_andar_passo_manto',
         'so8_andar_manto_arrastando','so7_andar_passo_manto',
         'so2_bloquear_cruzado','so3_bloquear_manto_frente',
         'so2_pouso_meio','so5_pouso_manto_aberto',
         'so2_transformacao_inicio','so2_transformacao_meio']
base = f'{ROOT}/app/src/main/assets/sprites/sombra/skin1'
faltam = [p for p in poses if not os.path.exists(f'{base}/{p}.png')]
check(not faltam, f'sombra poses existem (faltam {faltam})')

# troca de estilo: espera livre igual 3DS/R36S + taunt curto 22f
i = SRC.index('private fun atualizarAssombrado')
bloco = SRC[i:SRC.index('private fun comecarRound', i)]
check('l.ocupado()' in bloco, 'troca espera ocupado() (blockstun/tonto/rolamento)')
check('l.levantarT > 0f' in bloco, 'troca espera levantar')
check('l.dancaT > 0f' in bloco, 'troca espera taunt/unico')
check('l.correndo = false' in bloco and 'l.dashT = 0f' in bloco,
      'troca cancela corrida/dash igual irmas')
check('l.ataque = 4' in bloco and '22f / 60f' in bloco,
      'troca entra taunt curto 22f igual 3DS/R36S')
check('avisoAssombradoTexto = ""' in SRC,
      'nada escrito do que copiou (aviso sem texto)')

gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 454' in gradle and 'versionName = "0.391.0"' in gradle,
      'Mobile 0.391.0/code454')
check('VERSAO_JOGO = "0.391.0"' in SRC, 'VERSAO_JOGO 0.391.0')

print(f'\nFALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
