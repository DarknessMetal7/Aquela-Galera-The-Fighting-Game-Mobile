#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Jao+PV (2026-12-27).

Prova: ativo dos 26 golpes 4/5 (primeira pose repetida no fim e
blend derivado no ativo em varios), corrida inicio/parado/virar/
pouso/freada/dash com a mesma pose de correr 4-7 quadros.
Correcao so com pose existente do mesmo movimento (PV estilo Joe:
tornado/quique nas poses proprias pv3/pv5), ticks/hitbox/dano
intactos. 3DS/R36S conferidos a parte sem run>=3.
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
            if depth == 0: return s[i+1:j], j
    raise ValueError('parenteses')

clips = {}
for m in re.finditer(r'val (CLIP_\w+) by lazy \{ ClipAnim\("([^"]+)", listOf\(', SRC):
    body, end = balanced(SRC, m.end() - 1)
    frames = []
    for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
        fbody, _ = balanced(body, body.index('(', fm.start()))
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

def ativo(fr):
    idx = [k for k, f in enumerate(fr) if f['hit']]
    return fr[idx[0]:idx[-1]+1] if idx else []

for who, pat in [('Jao', 'JAO'), ('PV', 'PV')]:
    names = [n for n in clips if pat in n]
    check(len(names) == 62 and sum(len(clips[n]) for n in names) == 942,
          f'{who} inventario 62 clips/942 quadros ({len(names)}/{sum(len(clips[n]) for n in names)})')

GOLPES = [n for n in clips if re.match(r'CLIP_\w+_(JAO|PV)$', n)
          and any(f['hit'] for f in clips[n])]
check(len(GOLPES) == 26, f'26 golpes com hit ({len(GOLPES)})')
for n in sorted(GOLPES):
    fr, act = clips[n], ativo(clips[n])
    check(not [r for r in runs(fr) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({[r for r in runs(fr) if r[1]-r[0]>=2]})')
    check(len(set(f["pose"] for f in act)) == len(act) == 5,
          f'{n} ativo distintas {len(set(f["pose"] for f in act))}/{len(act)}')
    check(not [f["pose"] for f in act if '_b_' in f["pose"]],
          f'{n} ativo sem blend ({[f["pose"] for f in act if "_b_" in f["pose"]]})')

for suf in ['JAO', 'PV']:
    for base in ['CLIP_CORRIDA_INICIO_', 'CLIP_CORRIDA_INICIO_PARADO_',
                 'CLIP_VIRAR_CORRIDA_', 'CLIP_POUSO_CORRIDA_',
                 'CLIP_FREDA_', 'CLIP_DASH_FRENTE_']:
        n = base + suf
        check(not [r for r in runs(clips[n]) if r[1] - r[0] >= 2],
              f'{n} sem run>=3 ({runs(clips[n])})')

for lutador, poses in [
    ('joao', ['j6_chute_aereo_estendido', 'j7_chute_prep', 'j8_chute_saida',
              'j7_empurrao_cd_prep', 'j8_empurrao_cd_saida',
              'j6_especial_prep_giro', 'j8_especial_prep', 'j7_forte_prep',
              'j8_forte_saida', 'j4_andar_passo', 'j7_andar_passo',
              'j8_rasteira_saida', 'j7_recuo_prep', 'j8_recuo_saida',
              'j8_soco_aereo_saida', 'j6_soco_baixo_estendido',
              'j8_soco_saida', 'j6_super_prep_agachado', 'j8_super_prep',
              'correr2', 'correr3', 'correr4', 'correr5', 'correr6',
              'j7_correr_passo', 'ja2_correr_passada', 't_correr_aereo']),
    ('pv', ['pv7_chute_aereo_estendido', 't_chute_joelho', 'pv8_chute_prep',
            'pv9_chute_saida', 'pv8_empurrao_cd_prep', 'pv9_empurrao_cd_saida',
            'pv7_especial_prep_giro', 'pv9_especial_prep', 'pv8_forte_prep',
            'pv9_forte_saida', 'pv5_andar_passo', 'pv8_andar_passo',
            'pv9_rasteira_saida', 'pv8_recuo_prep', 'pv9_recuo_saida',
            'pv9_soco_aereo_saida', 'pv7_soco_baixo_estendido',
            'pv9_soco_saida', 'pv7_super_prep_agachado', 'pv9_super_prep',
            'correr2', 'correr3', 'correr4', 'correr5', 'correr6',
            'pv3_correr_passada', 'pv8_correr_inclinado', 't_correr_aereo'])]:
    base = f'{ROOT}/app/src/main/assets/sprites/{lutador}/skin1'
    faltam = [p for p in poses if not os.path.exists(f'{base}/{p}.png')]
    check(not faltam, f'{lutador} poses existem (faltam {faltam})')

gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 453' in gradle and 'versionName = "0.390.0"' in gradle,
      'Mobile 0.390.0/code453')
check('VERSAO_JOGO = "0.390.0"' in SRC, 'VERSAO_JOGO 0.390.0')

print(f'\nFALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
