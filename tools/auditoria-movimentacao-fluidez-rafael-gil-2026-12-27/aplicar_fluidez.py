#!/usr/bin/env python3
"""Aplica a correcao de fluidez Rafael+Gil (so pose existente).

Ativo 4/5 (primeira pose repetida no fim, blend no ativo) ->
ativo 5/5 sem blend, pose propria/saida existente do mesmo golpe;
corrida repetida -> ciclo existente. Rafael cambaleio bebado (Chin)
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

RC = ['correr2', 'correr3', 'correr4', 'correr5', 'correr6',
      'rf7_correr_cambaleio', 'rf4_correr_cambaleando', 't_correr_aereo']
GC = ['correr2', 'correr3', 'correr4', 'correr5', 'correr6',
      'gl7_correr_cabelo', 'gl4_correr_cabelo_voando', 't_correr_aereo']

TROCAS = [
    # Rafael golpes: blend/repetida no ativo -> pose propria existente
    ('CLIP_CHUTE_AEREO_RAFAEL', 11, 'rf6_chute_aereo_girando'),
    ('CLIP_CHUTE_RAFAEL', 9, 't_chute_joelho'),
    ('CLIP_CHUTE_RAFAEL', 10, 'rf7_chute_cambaleio_prep'),
    ('CLIP_CHUTE_RAFAEL', 11, 'rf8_chute_cambaleio_saida'),
    ('CLIP_EMPURRAO_CD_RAFAEL', 10, 'rf7_empurrao_cd_prep'),
    ('CLIP_EMPURRAO_CD_RAFAEL', 11, 'rf8_empurrao_cd_cambaleio_saida'),
    ('CLIP_ESPECIAL_RAFAEL', 12, 'rf6_especial_prep_giro'),
    ('CLIP_ESPECIAL_RAFAEL', 13, 'rf8_especial_cambaleio_prep'),
    ('CLIP_FORTE_RAFAEL', 12, 'rf7_forte_prep'),
    ('CLIP_FORTE_RAFAEL', 13, 'rf8_forte_cambaleio_saida'),
    ('CLIP_FRENTE_RAFAEL', 12, 'rf4_andar_cambaleando'),
    ('CLIP_FRENTE_RAFAEL', 13, 'rf7_andar_passo'),
    ('CLIP_RASTEIRA_RAFAEL', 11, 'rf8_rasteira_cambaleio_saida'),
    ('CLIP_RECUO_RAFAEL', 12, 'rf7_recuo_cambaleio_prep'),
    ('CLIP_RECUO_RAFAEL', 13, 'rf8_recuo_cambaleio_saida'),
    ('CLIP_SOCO_AEREO_RAFAEL', 10, 'rf8_soco_aereo_cambaleio_saida'),
    ('CLIP_SOCO_BAIXO_RAFAEL', 10, 'rf6_soco_baixo_girando'),
    ('CLIP_SOCO_RAFAEL', 10, 'rf8_soco_cambaleio_saida'),
    ('CLIP_SUPER_RAFAEL', 12, 'rf6_super_prep_cambaleio'),
    ('CLIP_SUPER_RAFAEL', 13, 'rf8_super_cambaleio_prep'),
    ('CLIP_UNICO_RAFAEL', 12, 'rf7_chute_cambaleio_prep'),
    ('CLIP_UNICO_RAFAEL', 13, 'rf8_chute_cambaleio_saida'),
    # Gil golpes
    ('CLIP_CHUTE_AEREO_GIL', 11, 'gl6_chute_aereo_estendido'),
    ('CLIP_CHUTE_GIL', 9, 't_chute_joelho'),
    ('CLIP_CHUTE_GIL', 10, 'gl7_chute_prep'),
    ('CLIP_CHUTE_GIL', 11, 'gl8_chute_saida'),
    ('CLIP_EMPURRAO_CD_GIL', 10, 'gl7_empurrao_cd_prep'),
    ('CLIP_EMPURRAO_CD_GIL', 11, 'gl8_empurrao_cd_saida'),
    ('CLIP_ESPECIAL_GIL', 12, 'gl6_especial_prep_giro'),
    ('CLIP_ESPECIAL_GIL', 13, 'gl8_especial_prep'),
    ('CLIP_FORTE_GIL', 12, 'gl7_forte_prep'),
    ('CLIP_FORTE_GIL', 13, 'gl8_forte_saida'),
    ('CLIP_FRENTE_GIL', 12, 'gl4_andar_passo'),
    ('CLIP_FRENTE_GIL', 13, 'gl7_andar_passo'),
    ('CLIP_RASTEIRA_GIL', 11, 'gl8_rasteira_saida'),
    ('CLIP_RECUO_GIL', 12, 'gl7_recuo_prep'),
    ('CLIP_RECUO_GIL', 13, 'gl8_recuo_saida'),
    ('CLIP_SOCO_AEREO_GIL', 10, 'gl8_soco_aereo_saida'),
    ('CLIP_SOCO_BAIXO_GIL', 10, 'gl6_soco_baixo_estendido'),
    ('CLIP_SOCO_GIL', 10, 'gl8_soco_saida'),
    ('CLIP_SUPER_GIL', 12, 'gl6_super_prep_agachado'),
    ('CLIP_SUPER_GIL', 13, 'gl8_super_prep'),
    ('CLIP_UNICO_GIL', 12, 'gl7_chute_prep'),
    ('CLIP_UNICO_GIL', 13, 'gl8_chute_saida'),
]
for clip, ini, ciclo, n in [
        ('CLIP_CORRIDA_INICIO_RAFAEL', 0, RC, 6),
        ('CLIP_CORRIDA_INICIO_PARADO_RAFAEL', 3, RC, 7),
        ('CLIP_VIRAR_CORRIDA_RAFAEL', 0, RC, 5),
        ('CLIP_VIRAR_CORRIDA_RAFAEL', 6, RC[5:], 3),
        ('CLIP_POUSO_CORRIDA_RAFAEL', 6, RC, 5),
        ('CLIP_FREDA_RAFAEL', 0, RC, 4),
        ('CLIP_DASH_FRENTE_RAFAEL', 6, RC, 5),
        ('CLIP_CORRIDA_INICIO_GIL', 0, GC, 6),
        ('CLIP_CORRIDA_INICIO_PARADO_GIL', 3, GC, 7),
        ('CLIP_VIRAR_CORRIDA_GIL', 0, GC, 6),
        ('CLIP_VIRAR_CORRIDA_GIL', 7, GC[6:], 2),
        ('CLIP_POUSO_CORRIDA_GIL', 6, GC, 5),
        ('CLIP_FREDA_GIL', 0, GC, 4),
        ('CLIP_DASH_FRENTE_GIL', 6, GC, 5)]:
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

src = src.replace('VERSAO_JOGO = "0.388.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_PIU_MUSHI',
                  'VERSAO_JOGO = "0.389.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_RAFAEL_GIL_2026_12_27: '
                  'golpes do Rafael (bebado Chin) e do Gil com ativo 4/5 (primeira pose repetida '
                  'no fim, blend no ativo) -> ativo 5/5 sem blend nos 26 golpes, corrida '
                  'inicio/virar/pouso/freada/dash dos dois com a mesma pose de correr 4-7 '
                  'quadros; poses existentes do mesmo movimento, ticks/hitbox/dano intactos. '
                  'Anterior: AUDITORIA_MOVIMENTACAO_FLUIDEZ_PIU_MUSHI', 1)
open(PATH, 'w').write(src)

gradle_path = f'{ROOT}/app/build.gradle.kts'
g = open(gradle_path).read()
g = g.replace('versionCode = 451', 'versionCode = 452', 1)
g = g.replace('versionName = "0.388.0"', 'versionName = "0.389.0"', 1)
open(gradle_path, 'w').write(g)
print(f'total alteracoes: {mudou}')
