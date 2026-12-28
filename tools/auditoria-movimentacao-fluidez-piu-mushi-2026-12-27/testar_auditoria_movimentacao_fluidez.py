#!/usr/bin/env python3
"""Auditoria movimentacao/fluidez Piu+Mushi (2026-12-27).

Prova: fase ativa dos golpes repetindo a mesma pose (Piu ativo
3/5 e 4/5; Mushi ativo 1/5 em 9 golpes, mesma pose 5x),
corrida inicio/parado/virar/pouso/freada/dash com a mesma pose
de correr 4-9 quadros. Correcao so com pose existente do mesmo
movimento, ticks/hitbox/dano intactos. 3DS (78 clips por tick)
e R36S (tabelas QuadroClip) conferidos sem run>=3.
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

for who, pat, nq in [('Piu', 'PIU', 942), ('Mushi', 'MUSHI', 912)]:
    names = [n for n in clips if pat in n]
    check(len(names) == 62 and sum(len(clips[n]) for n in names) == nq,
          f'{who} inventario 62 clips/{nq} quadros ({len(names)}/{sum(len(clips[n]) for n in names)})')

GOLPES = [n for n in clips if re.match(r'CLIP_(PIU|MUSHI)_', n)
          and any(f['hit'] for f in clips[n])]
check(len(GOLPES) == 26, f'26 golpes com hit ({len(GOLPES)})')
for n in sorted(GOLPES):
    fr, act = clips[n], ativo(clips[n])
    check(not [r for r in runs(fr) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({[r for r in runs(fr) if r[1]-r[0]>=2]})')
    check(len(set(f["pose"] for f in act)) == len(act) == 5,
          f'{n} ativo distintas {len(set(f["pose"] for f in act))}/{len(act)}')

for n in ['CLIP_CORRIDA_INICIO_PIU', 'CLIP_CORRIDA_INICIO_PARADO_PIU',
          'CLIP_VIRAR_CORRIDA_PIU', 'CLIP_POUSO_CORRIDA_PIU',
          'CLIP_FREDA_PIU', 'CLIP_DASH_FRENTE_PIU',
          'CLIP_CORRIDA_INICIO_MUSHI', 'CLIP_CORRIDA_INICIO_PARADO_MUSHI',
          'CLIP_VIRAR_CORRIDA_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI',
          'CLIP_FREDA_MUSHI', 'CLIP_DASH_FRENTE_MUSHI']:
    check(not [r for r in runs(clips[n]) if r[1] - r[0] >= 2],
          f'{n} sem run>=3 ({runs(clips[n])})')

for lutador, poses in [
    ('piu', ['p3_beat_final_prep', 'u_p_empurrao01', 'u_p_empurrao03',
             'p8_empurrao_cd_saida', 'p7_esforco_carga_punhos',
             'u_p_aponta01', 'p3_esforco_soltando',
             'p4_rodado_esforcado_prep', 't_chute_joelho',
             'u_p_aereo01', 'p8_soco_aereo_saida', 'u_p_aereo03',
             'u_p_soco01', 'agachar2', 'u_p_soco02',
             'p4_soco_esforcado_prep', 'p7_soco_esforcado_prep_coice',
             'p7_recuo_tropecando_bracos', 'p3_rodado_curto_saida',
             'p3_rodado_forte_saida', 'p7_correr_inclinado_frente',
             't_correr_aereo', 'p2_correr_impulso', 'p5_correr_inclinado',
             'u_p_correr01', 'u_p_correr02', 'u_p_correr03',
             'p3_correr_passada_longa']),
    ('mushi', ['mu6_avanco_agarrao_prep', 'u_m_avanco02', 'm_agarra',
               't_agarrao_fechando', 'mu5_contra_ataque_postura',
               'u_m_contra01', 'mu2_contra_ataque_meio', 'u_m_contra02',
               'mu6_judo_longe_prep', 'u_m_judo01', 'm_judo', 'u_m_judo02',
               'mu6_palma_aerea_descendo', 'u_m_aereo02', 't_palma_aerea',
               'mu4_palma_aerea_descendo', 'mu4_palma_baixa_esticada',
               'm_palma', 'mu2_palma_baixa_meio', 'mu6_palma_baixa_esticada',
               'mu4_palma_judo_prep', 't_palma_estendendo',
               'mu5_palma_judo_esticada', 't_palma_dupla_prep',
               'mu8_postura_recuo_passo', 'bloquear2',
               'mu8_bloquear_firme', 'bloquear3', 'mu4_projecao_prep',
               't_projecao_meio', 'mu5_projecao_arremesso',
               'mu7_projecao_prep', 'mu4_queda_pesada_prep',
               'mu5_queda_pesada_corpo', 'mu2_queda_pesada_meio',
               'u_m_queda01', 'mu6_chute_aereo_esticado',
               'mu5_chute_aereo_perna_alta', 'mu8_chute_aereo_saida',
               'mu7_chute_judo_prep', 'u_m_chute01', 'mu3_chute_judo_retorno',
               'mu7_empurrao_cd_prep', 'u_m_empurrao01', 'mu8_empurrao_saida',
               'mu5_rasteira_perna_esticada', 'u_m_rasteira01',
               'mu8_rasteira_saida', 'mu7_correr_inclinado', 't_correr_aereo',
               'mu2_correr_impulso', 'mu5_correr_inclinado', 'u_m_correr01',
               'u_m_correr02', 'u_m_correr03', 'mu3_correr_passada_longa'])]:
    base = f'{ROOT}/app/src/main/assets/sprites/{lutador}/skin1'
    faltam = [p for p in poses if not os.path.exists(f'{base}/{p}.png')]
    check(not faltam, f'{lutador} poses existem (faltam {faltam})')

gradle = open(f'{ROOT}/app/build.gradle.kts').read()
check('versionCode = 451' in gradle and 'versionName = "0.388.0"' in gradle,
      'Mobile 0.388.0/code451')
check('VERSAO_JOGO = "0.388.0"' in SRC, 'VERSAO_JOGO 0.388.0')

print(f'\nFALHAS {len(falhas)}')
sys.exit(1 if falhas else 0)
