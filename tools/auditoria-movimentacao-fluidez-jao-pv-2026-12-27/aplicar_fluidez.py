#!/usr/bin/env python3
"""Aplica a correcao de fluidez Jao+PV (so pose existente).

Ativo 4/5 (primeira pose repetida no fim, blend no ativo) ->
ativo 5/5 sem blend, pose propria/saida existente do mesmo golpe;
corrida repetida -> ciclo existente. PV estilo Joe (tornado/quique)
preservado nas poses proprias. Ticks/hit/hurt intactos, escY do
quadro mantido. Idempotente.
"""
import re, os
ROOT = os.path.expanduser('~/workspace/jogo-luta-3ds/mobile')
PATH = f'{ROOT}/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt'
src = open(PATH).read()

def balanced(s, i):
    depth = 0
    for j in range(i, len(s)):
        if s[j] == '(': depth += 1
        elif s[j] == ')':
            depth -= 1
            if depth == 0: return j
    raise ValueError

def frame_spans(name):
    m = re.search(r'val ' + name + r' by lazy \{ ClipAnim\("[^"]+", listOf\(', src)
    assert m, name
    a = m.end() - 1
    body = src[a:balanced(src, a)]
    spans = []
    for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
        s = a + fm.start()
        e = balanced(src, src.index('(', s))
        spans.append((s, e + 1, fm.group(1)))
    return spans

JC = ['correr2', 'correr3', 'correr4', 'correr5', 'correr6',
      'j7_correr_passo', 'ja2_correr_passada', 't_correr_aereo']
PC = ['correr2', 'correr3', 'correr4', 'correr5', 'correr6',
      'pv3_correr_passada', 'pv8_correr_inclinado', 't_correr_aereo']

TROCAS = [
    # Jao golpes: blend/repetida no ativo -> pose propria existente
    ('CLIP_CHUTE_AEREO_JAO', 11, 'j6_chute_aereo_estendido'),
    ('CLIP_CHUTE_JAO', 10, 'j7_chute_prep'),
    ('CLIP_CHUTE_JAO', 11, 'j8_chute_saida'),
    ('CLIP_EMPURRAO_CD_JAO', 10, 'j7_empurrao_cd_prep'),
    ('CLIP_EMPURRAO_CD_JAO', 11, 'j8_empurrao_cd_saida'),
    ('CLIP_ESPECIAL_JAO', 12, 'j6_especial_prep_giro'),
    ('CLIP_ESPECIAL_JAO', 13, 'j8_especial_prep'),
    ('CLIP_FORTE_JAO', 12, 'j7_forte_prep'),
    ('CLIP_FORTE_JAO', 13, 'j8_forte_saida'),
    ('CLIP_FRENTE_JAO', 12, 'j4_andar_passo'),
    ('CLIP_FRENTE_JAO', 13, 'j7_andar_passo'),
    ('CLIP_RASTEIRA_JAO', 11, 'j8_rasteira_saida'),
    ('CLIP_RECUO_JAO', 12, 'j7_recuo_prep'),
    ('CLIP_RECUO_JAO', 13, 'j8_recuo_saida'),
    ('CLIP_SOCO_AEREO_JAO', 10, 'j8_soco_aereo_saida'),
    ('CLIP_SOCO_BAIXO_JAO', 10, 'j6_soco_baixo_estendido'),
    ('CLIP_SOCO_JAO', 10, 'j8_soco_saida'),
    ('CLIP_SUPER_JAO', 12, 'j6_super_prep_agachado'),
    ('CLIP_SUPER_JAO', 13, 'j8_super_prep'),
    ('CLIP_UNICO_JAO', 12, 'j7_chute_prep'),
    ('CLIP_UNICO_JAO', 13, 'j8_chute_saida'),
    # PV golpes (Joe: tornado/quique nas poses proprias pv3/pv5)
    ('CLIP_CHUTE_AEREO_PV', 11, 'pv7_chute_aereo_estendido'),
    ('CLIP_CHUTE_PV', 9, 't_chute_joelho'),
    ('CLIP_CHUTE_PV', 10, 'pv8_chute_prep'),
    ('CLIP_CHUTE_PV', 11, 'pv9_chute_saida'),
    ('CLIP_EMPURRAO_CD_PV', 10, 'pv8_empurrao_cd_prep'),
    ('CLIP_EMPURRAO_CD_PV', 11, 'pv9_empurrao_cd_saida'),
    ('CLIP_ESPECIAL_PV', 12, 'pv7_especial_prep_giro'),
    ('CLIP_ESPECIAL_PV', 13, 'pv9_especial_prep'),
    ('CLIP_FORTE_PV', 12, 'pv8_forte_prep'),
    ('CLIP_FORTE_PV', 13, 'pv9_forte_saida'),
    ('CLIP_FRENTE_PV', 12, 'pv5_andar_passo'),
    ('CLIP_FRENTE_PV', 13, 'pv8_andar_passo'),
    ('CLIP_RASTEIRA_PV', 11, 'pv9_rasteira_saida'),
    ('CLIP_RECUO_PV', 12, 'pv8_recuo_prep'),
    ('CLIP_RECUO_PV', 13, 'pv9_recuo_saida'),
    ('CLIP_SOCO_AEREO_PV', 10, 'pv9_soco_aereo_saida'),
    ('CLIP_SOCO_BAIXO_PV', 10, 'pv7_soco_baixo_estendido'),
    ('CLIP_SOCO_PV', 10, 'pv9_soco_saida'),
    ('CLIP_SUPER_PV', 12, 'pv7_super_prep_agachado'),
    ('CLIP_SUPER_PV', 13, 'pv9_super_prep'),
    ('CLIP_UNICO_PV', 12, 'pv8_chute_prep'),
    ('CLIP_UNICO_PV', 13, 'pv9_chute_saida'),
]
for clip, ini, ciclo, n in [
        ('CLIP_CORRIDA_INICIO_JAO', 0, JC + JC[:2], 10),
        ('CLIP_CORRIDA_INICIO_PARADO_JAO', 3, JC, 7),
        ('CLIP_VIRAR_CORRIDA_JAO', 0, JC[5:], 3),
        ('CLIP_VIRAR_CORRIDA_JAO', 4, JC, 6),
        ('CLIP_POUSO_CORRIDA_JAO', 6, JC, 5),
        ('CLIP_FREDA_JAO', 0, JC, 4),
        ('CLIP_DASH_FRENTE_JAO', 6, JC, 5),
        ('CLIP_CORRIDA_INICIO_PV', 0, PC + PC[:2], 10),
        ('CLIP_CORRIDA_INICIO_PARADO_PV', 3, PC, 7),
        ('CLIP_VIRAR_CORRIDA_PV', 0, PC, 6),
        ('CLIP_VIRAR_CORRIDA_PV', 7, PC[5:], 3),
        ('CLIP_POUSO_CORRIDA_PV', 6, PC, 5),
        ('CLIP_FREDA_PV', 0, PC, 4),
        ('CLIP_DASH_FRENTE_PV', 6, PC, 5)]:
    for k in range(n):
        TROCAS.append((clip, ini + k, ciclo[k]))

mudou = 0
for clip, idx, pose in TROCAS:
    spans = frame_spans(clip)
    s, e, atual = spans[idx]
    if atual == pose:
        continue
    texto = src[s:e].replace(f'QuadroAnim("{atual}"', f'QuadroAnim("{pose}"', 1)
    src = src[:s] + texto + src[e:]
    mudou += 1
    print(f'{clip}[{idx}] {atual} -> {pose}')

src = src.replace('VERSAO_JOGO = "0.389.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_RAFAEL_GIL',
                  'VERSAO_JOGO = "0.390.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_JAO_PV_2026_12_27: '
                  'golpes do Jao e do PV (estilo Joe) com ativo 4/5 (primeira pose repetida '
                  'no fim, blend no ativo) -> ativo 5/5 sem blend nos 26 golpes, corrida '
                  'inicio/virar/pouso/freada/dash dos dois com a mesma pose de correr 4-7 '
                  'quadros; poses existentes do mesmo movimento, ticks/hitbox/dano intactos. '
                  'Anterior: AUDITORIA_MOVIMENTACAO_FLUIDEZ_RAFAEL_GIL', 1)
open(PATH, 'w').write(src)

gradle_path = f'{ROOT}/app/build.gradle.kts'
g = open(gradle_path).read()
g = g.replace('versionCode = 452', 'versionCode = 453', 1)
g = g.replace('versionName = "0.389.0"', 'versionName = "0.390.0"', 1)
open(gradle_path, 'w').write(g)
print(f'total alteracoes: {mudou}')
