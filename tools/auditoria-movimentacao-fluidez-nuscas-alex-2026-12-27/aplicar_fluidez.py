#!/usr/bin/env python3
"""Aplica a correcao de fluidez Nuscas+Alex (so pose existente).

Troca pose repetida na fase ativa / corrida por pose existente do
mesmo movimento; escY do quadro mantido (fatorPose cuida do canvas,
mesmo metodo da rodada Darkness/Batuta). Ticks/hit/hurt intactos.
Idempotente: rodar de novo nao muda nada.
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

NC = ['n7_correr_inclinado_frente', 't_correr_aereo',
      'n2_correr_impulso_baixo', 'n5_correr_inclinado',
      'u_n_correr01', 'u_n_correr02', 'u_n_correr03']
AC = ['a7_correr_inclinado_frente', 't_correr_aereo',
      'a2_correr_impulso_baixo', 'a5_correr_inclinado',
      'a3_correr_contato_chao', 'u_a_correr01', 'u_a_correr02',
      'u_a_correr03']

TROCAS = [
    # Nuscas golpes: ativo u_giro/u_correr 3x -> giro/empurrao existente
    ('CLIP_NUSCAS_CHUTE_RODADO', 7, 'n_giro_alto'),
    ('CLIP_NUSCAS_CHUTE_RODADO', 9, 't_giro_meio'),
    ('CLIP_NUSCAS_CHUTE_RODADO', 11, 'n_giro_baixo'),
    ('CLIP_NUSCAS_CHUTE_RODADO_FORTE', 9, 'n_giro_alto'),
    ('CLIP_NUSCAS_CHUTE_RODADO_FORTE', 11, 't_giro_meio'),
    ('CLIP_NUSCAS_CHUTE_RODADO_FORTE', 13, 'n_giro_baixo'),
    ('CLIP_NUSCAS_EMPURRAO_CD', 2, 'u_defender'),
    ('CLIP_NUSCAS_EMPURRAO_CD', 7, 'u_n_empurrao01'),
    ('CLIP_NUSCAS_EMPURRAO_CD', 9, 'u_n_empurrao02'),
    ('CLIP_NUSCAS_EMPURRAO_CD', 11, 'n8_empurrao_cd_saida'),
    ('CLIP_NUSCAS_GIRO_AVANCANDO', 9, 't_giro_inicio'),
    ('CLIP_NUSCAS_GIRO_AVANCANDO', 11, 't_giro_meio'),
    ('CLIP_NUSCAS_GIRO_AVANCANDO', 13, 'n_giro_alto'),
    ('CLIP_NUSCAS_GIRO_MUDA_LADO', 9, 'n_giro_baixo'),
    ('CLIP_NUSCAS_GIRO_MUDA_LADO', 11, 't_giro_meio'),
    ('CLIP_NUSCAS_GIRO_MUDA_LADO', 13, 'n_giro_alto'),
    ('CLIP_NUSCAS_GIRO_RECUO', 9, 't_giro_meio'),
    ('CLIP_NUSCAS_GIRO_RECUO', 11, 'n_giro_baixo'),
    ('CLIP_NUSCAS_GIRO_RECUO', 13, 't_giro_inicio'),
    ('CLIP_NUSCAS_GIRO_TROCA_LADO', 9, 'n_giro_alto'),
    ('CLIP_NUSCAS_GIRO_TROCA_LADO', 11, 'n_giro_baixo'),
    ('CLIP_NUSCAS_GIRO_TROCA_LADO', 13, 'm_n_giro_alto_idle3'),
    ('CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL', 11, 't_giro_meio'),
    ('CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL', 13, 'n_giro_alto'),
    ('CLIP_NUSCAS_SOCO_BAIXO', 10, 'agachar2'),
    ('CLIP_NUSCAS_SOCO_BAIXO', 12, 'agachar3'),
    ('CLIP_NUSCAS_CHUTE_AEREO', 3, 'n7_pular_subindo_guarda'),
    ('CLIP_NUSCAS_SOCO_AEREO', 3, 'n5_pular_joelhos_dobrados'),
    ('CLIP_NUSCAS_RASTEIRA', 4, 'agachar2'),
    ('CLIP_NUSCAS_SOCO_GIRATORIO', 2, 'u_b_soco_prep_soco67'),
    # Alex golpes: ativo a_corte_costas/a_entrada 3x -> corte/sumico existente
    ('CLIP_ALEX_AVANCO_BAIXO', 9, 'a_corte'),
    ('CLIP_ALEX_AVANCO_BAIXO', 11, 't_corte_prep'),
    ('CLIP_ALEX_AVANCO_BAIXO', 13, 't_corte_subindo'),
    ('CLIP_ALEX_AVANCO_BAIXO_FORTE', 9, 't_corte_subindo'),
    ('CLIP_ALEX_AVANCO_BAIXO_FORTE', 11, 'a_corte'),
    ('CLIP_ALEX_AVANCO_BAIXO_FORTE', 13, 't_corte_prep'),
    ('CLIP_ALEX_AVANCO_RAPIDO', 9, 'a_corte'),
    ('CLIP_ALEX_AVANCO_RAPIDO', 11, 't_corte_prep'),
    ('CLIP_ALEX_AVANCO_RAPIDO', 13, 't_corte_subindo'),
    ('CLIP_ALEX_CORTE_COSTAS', 13, 'a6_corte_costas_prep_torcao'),
    ('CLIP_ALEX_SUMICO_COSTAS', 11, 'u_a_sumico02'),
    ('CLIP_ALEX_SUMICO_COSTAS', 13, 'u_a_sumico03'),
    ('CLIP_ALEX_SUMICO_CURTO', 4, 'a_idle2'),
    ('CLIP_ALEX_SUMICO_CURTO', 9, 'u_a_sumico01'),
    ('CLIP_ALEX_SUMICO_CURTO', 11, 'a_sumico'),
    ('CLIP_ALEX_SUMICO_CURTO', 13, 'u_a_sumico03'),
    ('CLIP_ALEX_SOCO_BAIXO', 1, 'agachar2'),
    ('CLIP_ALEX_SOCO_BAIXO', 10, 'agachar3'),
    ('CLIP_CORRIDA_INICIO_ALEX', 7, 'a_b_correr_pular67'),
    ('CLIP_ALEX_EMPURRAO_CD', 2, 'a7_correr_inclinado_frente'),
    ('CLIP_ALEX_RASTEIRA', 2, 'agachar2'),
]
# Corrida familia: mesma pose 4-7 quadros -> ciclo existente
for clip, ini, ciclo in [
        ('CLIP_CORRIDA_INICIO_NUSCAS', 1, NC), ('CLIP_CORRIDA_INICIO_PARADO_NUSCAS', 4, NC),
        ('CLIP_VIRAR_CORRIDA_NUSCAS', 5, NC), ('CLIP_POUSO_CORRIDA_NUSCAS', 7, NC),
        ('CLIP_FREDA_NUSCAS', 1, NC), ('CLIP_DASH_FRENTE_NUSCAS', 8, NC),
        ('CLIP_CORRIDA_INICIO_ALEX', 1, AC), ('CLIP_CORRIDA_INICIO_PARADO_ALEX', 4, AC),
        ('CLIP_VIRAR_CORRIDA_ALEX', 1, AC), ('CLIP_POUSO_CORRIDA_ALEX', 7, AC),
        ('CLIP_FREDA_ALEX', 1, AC), ('CLIP_DASH_FRENTE_ALEX', 8, AC)]:
    n = {'CLIP_CORRIDA_INICIO_NUSCAS': 5, 'CLIP_CORRIDA_INICIO_PARADO_NUSCAS': 6,
         'CLIP_VIRAR_CORRIDA_NUSCAS': 5, 'CLIP_POUSO_CORRIDA_NUSCAS': 4,
         'CLIP_FREDA_NUSCAS': 3, 'CLIP_DASH_FRENTE_NUSCAS': 3,
         'CLIP_CORRIDA_INICIO_ALEX': 5, 'CLIP_CORRIDA_INICIO_PARADO_ALEX': 6,
         'CLIP_VIRAR_CORRIDA_ALEX': 5, 'CLIP_POUSO_CORRIDA_ALEX': 4,
         'CLIP_FREDA_ALEX': 3, 'CLIP_DASH_FRENTE_ALEX': 3}[clip]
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

# Versao 0.386.0/code449 -> 0.387.0/code450 (idempotente)
src = src.replace('VERSAO_JOGO = "0.386.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_DARKNESS_BATUTA',
                  'VERSAO_JOGO = "0.387.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_NUSCAS_ALEX_2026_12_27: '
                  'giros/chute rodado/empurrao CD do Nuscas e avanco/sumico do Alex com a mesma '
                  'pose 3x na fase ativa (ativo 3/5->5/5), corrida inicio/virar/pouso/freada/dash '
                  'dos dois com a mesma pose de correr 4-7 quadros; poses existentes do mesmo '
                  'movimento, ticks/hitbox/dano intactos. Anterior: '
                  'AUDITORIA_MOVIMENTACAO_FLUIDEZ_DARKNESS_BATUTA', 1)
open(PATH, 'w').write(src)
print(f'total alteracoes: {mudou}')
