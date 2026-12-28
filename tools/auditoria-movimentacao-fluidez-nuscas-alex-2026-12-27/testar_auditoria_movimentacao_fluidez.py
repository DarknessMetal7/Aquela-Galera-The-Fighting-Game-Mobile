#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Nuscas+Alex (2026-12-27).

Prova: fase ativa dos golpes repetindo a mesma pose 3x (ativo 3/5),
corrida inicio/parado/virar/pouso/freada/dash com a mesma pose de
correr 4-7 quadros. Correcao so com pose existente do mesmo
movimento, ticks/hitbox/dano intactos. 3DS/R36S: tabelas por tick
proprias conferidas sem run>=3 (giro/avanco/sumico/correr).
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

# Inventario (nao pode encolher)
for who, pat in [('Nuscas', 'NUSCAS'), ('Alex', 'ALEX')]:
    names = [n for n in clips if pat in n]
    check(len(names) == 62 and sum(len(clips[n]) for n in names) == 942,
          f'{who} inventario 62 clips/942 quadros ({len(names)}/{sum(len(clips[n]) for n in names)})')

# Golpes: ativo 5/5 distinto e sem run>=3 no clip inteiro
GOLPES = [n for n in clips if re.match(r'CLIP_(NUSCAS|ALEX)_', n)
          and any(f['hit'] for f in clips[n])]
check(len(GOLPES) == 26, f'26 golpes com hit ({len(GOLPES)})')
for n in sorted(GOLPES):
    fr, act = clips[n], ativo(clips[n])
    check(not [r for r in runs(fr) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({[r for r in runs(fr) if r[1]-r[0]>=2]})')
    check(len(set(f["pose"] for f in act)) == len(act) == 5,
          f'{n} ativo distintas {len(set(f["pose"] for f in act))}/{len(act)}')

# Corrida inicio/parado/virar/pouso/freada/dash: sem run>=3
for n in ['CLIP_CORRIDA_INICIO_NUSCAS', 'CLIP_CORRIDA_INICIO_PARADO_NUSCAS',
          'CLIP_VIRAR_CORRIDA_NUSCAS', 'CLIP_POUSO_CORRIDA_NUSCAS',
          'CLIP_FREDA_NUSCAS', 'CLIP_DASH_FRENTE_NUSCAS',
          'CLIP_CORRIDA_INICIO_ALEX', 'CLIP_CORRIDA_INICIO_PARADO_ALEX',
          'CLIP_VIRAR_CORRIDA_ALEX', 'CLIP_POUSO_CORRIDA_ALEX',
          'CLIP_FREDA_ALEX', 'CLIP_DASH_FRENTE_ALEX']:
    check(not [r for r in runs(clips[n]) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({runs(clips[n])})')

# Poses trocadas existem no asset do lutador
for lutador, poses in [
    ('nuscas', ['n_giro_alto', 'n_giro_baixo', 't_giro_inicio', 't_giro_meio',
                'm_n_giro_alto_idle3', 'u_n_empurrao01', 'u_n_empurrao02',
                'n8_empurrao_cd_saida', 'agachar2', 'agachar3',
                'n7_pular_subindo_guarda', 'n5_pular_joelhos_dobrados',
                'n7_correr_inclinado_frente', 't_correr_aereo',
                'n2_correr_impulso_baixo', 'n5_correr_inclinado',
                'u_n_correr01', 'u_n_correr02', 'u_n_correr03']),
    ('alex', ['a_corte', 't_corte_prep', 't_corte_subindo',
              'a6_corte_costas_prep_torcao', 'u_a_sumico01', 'u_a_sumico02',
              'u_a_sumico03', 'a_sumico', 'agachar2', 'agachar3',
              'a7_correr_inclinado_frente', 't_correr_aereo',
              'a2_correr_impulso_baixo', 'a5_correr_inclinado',
              'a3_correr_contato_chao', 'u_a_correr01', 'u_a_correr02',
              'u_a_correr03'])]:
    base = f'{ROOT}/app/src/main/assets/sprites/{lutador}/skin1'
    faltam = [p for p in poses if not os.path.exists(f'{base}/{p}.png')]
    check(not faltam, f'{lutador} poses existem (faltam {faltam})')

# Versao
gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 450' in gradle and 'versionName = "0.387.0"' in gradle,
      'Mobile 0.387.0/code450')
check('VERSAO_JOGO = "0.387.0"' in SRC, 'VERSAO_JOGO 0.387.0')

print(f'\nFALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
