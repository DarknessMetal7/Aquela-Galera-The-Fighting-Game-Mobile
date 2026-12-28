#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Rafael+Gil (2026-12-27).

Prova: ativo dos 26 golpes 4/5 (primeira pose repetida no fim e
blend derivado no ativo em varios), corrida inicio/parado/virar/
pouso/freada/dash com a mesma pose de correr 4-7 quadros.
Correcao so com pose existente do mesmo movimento (Rafael estilo
bebado Chin: cambaleio nas poses proprias), ticks/hitbox/dano
intactos. 3DS/R36S conferidos a parte sem run>=3.
"""
import re, os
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

for who, pat in [('Rafael', 'RAFAEL'), ('Gil', 'GIL')]:
    names = [n for n in clips if pat in n]
    check(len(names) == 62 and sum(len(clips[n]) for n in names) == 942,
          f'{who} inventario 62 clips/942 quadros ({len(names)}/{sum(len(clips[n]) for n in names)})')

GOLPES = [n for n in clips if re.match(r'CLIP_\w+_(RAFAEL|GIL)$', n)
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

for suf in ['RAFAEL', 'GIL']:
    for base in ['CLIP_CORRIDA_INICIO_', 'CLIP_CORRIDA_INICIO_PARADO_',
                 'CLIP_VIRAR_CORRIDA_', 'CLIP_POUSO_CORRIDA_',
                 'CLIP_FREDA_', 'CLIP_DASH_FRENTE_']:
        n = base + suf
        check(not [r for r in runs(clips[n]) if r[1] - r[0] >= 2],
              f'{n} sem run>=3 ({runs(clips[n])})')

for lutador, poses in [
    ('rafael', ['rf6_chute_aereo_girando', 't_chute_joelho',
                'rf7_chute_cambaleio_prep', 'rf8_chute_cambaleio_saida',
                'rf7_empurrao_cd_prep', 'rf8_empurrao_cd_cambaleio_saida',
                'rf6_especial_prep_giro', 'rf8_especial_cambaleio_prep',
                'rf7_forte_prep', 'rf8_forte_cambaleio_saida',
                'rf4_andar_cambaleando', 'rf7_andar_passo',
                'rf8_rasteira_cambaleio_saida', 'rf7_recuo_cambaleio_prep',
                'rf8_recuo_cambaleio_saida', 'rf8_soco_aereo_cambaleio_saida',
                'rf6_soco_baixo_girando', 'rf8_soco_cambaleio_saida',
                'rf6_super_prep_cambaleio', 'rf8_super_cambaleio_prep',
                'correr2', 'correr3', 'correr4', 'correr5', 'correr6',
                'rf7_correr_cambaleio', 'rf4_correr_cambaleando',
                't_correr_aereo']),
    ('gil', ['gl6_chute_aereo_estendido', 't_chute_joelho',
             'gl7_chute_prep', 'gl8_chute_saida', 'gl7_empurrao_cd_prep',
             'gl8_empurrao_cd_saida', 'gl6_especial_prep_giro',
             'gl8_especial_prep', 'gl7_forte_prep', 'gl8_forte_saida',
             'gl4_andar_passo', 'gl7_andar_passo', 'gl8_rasteira_saida',
             'gl7_recuo_prep', 'gl8_recuo_saida', 'gl8_soco_aereo_saida',
             'gl6_soco_baixo_estendido', 'gl8_soco_saida',
             'gl6_super_prep_agachado', 'gl8_super_prep',
             'correr2', 'correr3', 'correr4', 'correr5', 'correr6',
             'gl7_correr_cabelo', 'gl4_correr_cabelo_voando',
             't_correr_aereo'])]:
    base = f'{ROOT}/app/src/main/assets/sprites/{lutador}/skin1'
    faltam = [p for p in poses if not os.path.exists(f'{base}/{p}.png')]
    check(not faltam, f'{lutador} poses existem (faltam {faltam})')

gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 452' in gradle and 'versionName = "0.389.0"' in gradle,
      'Mobile 0.389.0/code452')
check('VERSAO_JOGO = "0.389.0"' in SRC, 'VERSAO_JOGO 0.389.0')

print(f'\nFALHAS {len(falhas)}')
