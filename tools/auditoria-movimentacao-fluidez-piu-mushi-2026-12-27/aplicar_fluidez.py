#!/usr/bin/env python3
"""Aplica a correcao de fluidez Piu+Mushi (so pose existente).

Troca pose repetida na fase ativa / corrida por pose existente do
mesmo movimento; escY do quadro mantido. Ticks/hit/hurt intactos.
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

PC = ['p7_correr_inclinado_frente', 't_correr_aereo', 'p2_correr_impulso',
      'p5_correr_inclinado', 'u_p_correr01', 'u_p_correr02',
      'u_p_correr03', 'p3_correr_passada_longa']
MC = ['mu7_correr_inclinado', 't_correr_aereo', 'mu2_correr_impulso',
      'mu5_correr_inclinado', 'u_m_correr01', 'u_m_correr02',
      'u_m_correr03', 'mu3_correr_passada_longa']

TROCAS = [
    # Piu golpes: ativo repetido -> pose propria existente
    ('CLIP_PIU_BEAT_FINAL', 12, 'p3_beat_final_prep'),
    ('CLIP_PIU_EMPURRAO_CD', 7, 'u_p_empurrao01'),
    ('CLIP_PIU_EMPURRAO_CD', 8, 'u_p_empurrao03'),
    ('CLIP_PIU_EMPURRAO_CD', 10, 'p8_empurrao_cd_saida'),
    ('CLIP_PIU_ESFORCO', 9, 'p7_esforco_carga_punhos'),
    ('CLIP_PIU_ESFORCO', 11, 'u_p_aponta01'),
    ('CLIP_PIU_ESFORCO', 13, 'p3_esforco_soltando'),
    ('CLIP_PIU_RODADO_ESFORCADO', 12, 'p4_rodado_esforcado_prep'),
    ('CLIP_PIU_RODADO_ESFORCADO', 13, 't_chute_joelho'),
    ('CLIP_PIU_SOCO_AEREO', 6, 'u_p_aereo01'),
    ('CLIP_PIU_SOCO_AEREO', 7, 'p8_soco_aereo_saida'),
    ('CLIP_PIU_SOCO_AEREO', 9, 'u_p_aereo03'),
    ('CLIP_PIU_SOCO_BAIXO', 6, 'u_p_soco01'),
    ('CLIP_PIU_SOCO_BAIXO', 7, 'agachar2'),
    ('CLIP_PIU_SOCO_BAIXO', 9, 'u_p_soco02'),
    ('CLIP_PIU_SOCO_ESFORCADO', 6, 'p4_soco_esforcado_prep'),
    ('CLIP_PIU_SOCO_ESFORCADO', 7, 'u_p_soco01'),
    ('CLIP_PIU_SOCO_ESFORCADO', 9, 'p7_soco_esforcado_prep_coice'),
    # Piu: blend no ativo -> pose propria existente
    ('CLIP_PIU_RECUO_TROPECANDO', 13, 'p7_recuo_tropecando_bracos'),
    ('CLIP_PIU_RODADO_CURTO', 13, 'p3_rodado_curto_saida'),
    ('CLIP_PIU_RODADO_FORTE', 13, 'p3_rodado_forte_saida'),
    # Mushi golpes: ativo 1/5 (mesma pose 5x) -> poses do golpe
    ('CLIP_MUSHI_AVANCO_AGARRAO', 6, 'mu6_avanco_agarrao_prep'),
    ('CLIP_MUSHI_AVANCO_AGARRAO', 7, 'u_m_avanco02'),
    ('CLIP_MUSHI_AVANCO_AGARRAO', 8, 'm_agarra'),
    ('CLIP_MUSHI_AVANCO_AGARRAO', 9, 't_agarrao_fechando'),
    ('CLIP_MUSHI_CONTRA_ATAQUE', 6, 'mu5_contra_ataque_postura'),
    ('CLIP_MUSHI_CONTRA_ATAQUE', 7, 'u_m_contra01'),
    ('CLIP_MUSHI_CONTRA_ATAQUE', 8, 'mu2_contra_ataque_meio'),
    ('CLIP_MUSHI_CONTRA_ATAQUE', 9, 'u_m_contra02'),
    ('CLIP_MUSHI_JUDO_LONGE', 6, 'mu6_judo_longe_prep'),
    ('CLIP_MUSHI_JUDO_LONGE', 7, 'u_m_judo01'),
    ('CLIP_MUSHI_JUDO_LONGE', 8, 'm_judo'),
    ('CLIP_MUSHI_JUDO_LONGE', 9, 'u_m_judo02'),
    ('CLIP_MUSHI_PALMA_AEREA', 6, 'mu6_palma_aerea_descendo'),
    ('CLIP_MUSHI_PALMA_AEREA', 7, 'u_m_aereo02'),
    ('CLIP_MUSHI_PALMA_AEREA', 8, 't_palma_aerea'),
    ('CLIP_MUSHI_PALMA_AEREA', 9, 'mu4_palma_aerea_descendo'),
    ('CLIP_MUSHI_PALMA_BAIXA', 6, 'mu4_palma_baixa_esticada'),
    ('CLIP_MUSHI_PALMA_BAIXA', 7, 'm_palma'),
    ('CLIP_MUSHI_PALMA_BAIXA', 8, 'mu2_palma_baixa_meio'),
    ('CLIP_MUSHI_PALMA_BAIXA', 9, 'mu6_palma_baixa_esticada'),
    ('CLIP_MUSHI_PALMA_JUDO', 6, 'mu4_palma_judo_prep'),
    ('CLIP_MUSHI_PALMA_JUDO', 7, 't_palma_estendendo'),
    ('CLIP_MUSHI_PALMA_JUDO', 8, 'mu5_palma_judo_esticada'),
    ('CLIP_MUSHI_PALMA_JUDO', 9, 't_palma_dupla_prep'),
    ('CLIP_MUSHI_POSTURA_RECUO', 6, 'mu8_postura_recuo_passo'),
    ('CLIP_MUSHI_POSTURA_RECUO', 7, 'bloquear2'),
    ('CLIP_MUSHI_POSTURA_RECUO', 8, 'mu8_bloquear_firme'),
    ('CLIP_MUSHI_POSTURA_RECUO', 9, 'bloquear3'),
    ('CLIP_MUSHI_PROJECAO', 6, 'mu4_projecao_prep'),
    ('CLIP_MUSHI_PROJECAO', 7, 't_projecao_meio'),
    ('CLIP_MUSHI_PROJECAO', 8, 'mu5_projecao_arremesso'),
    ('CLIP_MUSHI_PROJECAO', 9, 'mu7_projecao_prep'),
    ('CLIP_MUSHI_QUEDA_PESADA', 6, 'mu4_queda_pesada_prep'),
    ('CLIP_MUSHI_QUEDA_PESADA', 7, 'mu5_queda_pesada_corpo'),
    ('CLIP_MUSHI_QUEDA_PESADA', 8, 'mu2_queda_pesada_meio'),
    ('CLIP_MUSHI_QUEDA_PESADA', 9, 'u_m_queda01'),
    # Mushi golpes: ativo 3/5 -> pose do golpe
    ('CLIP_MUSHI_CHUTE_AEREO', 7, 'mu6_chute_aereo_esticado'),
    ('CLIP_MUSHI_CHUTE_AEREO', 8, 'mu5_chute_aereo_perna_alta'),
    ('CLIP_MUSHI_CHUTE_AEREO', 10, 'mu8_chute_aereo_saida'),
    ('CLIP_MUSHI_CHUTE_JUDO', 7, 'mu7_chute_judo_prep'),
    ('CLIP_MUSHI_CHUTE_JUDO', 8, 'u_m_chute01'),
    ('CLIP_MUSHI_CHUTE_JUDO', 10, 'mu3_chute_judo_retorno'),
    ('CLIP_MUSHI_EMPURRAO_CD', 7, 'mu7_empurrao_cd_prep'),
    ('CLIP_MUSHI_EMPURRAO_CD', 8, 'u_m_empurrao01'),
    ('CLIP_MUSHI_EMPURRAO_CD', 10, 'mu8_empurrao_saida'),
    ('CLIP_MUSHI_RASTEIRA_JUDO', 7, 'mu5_rasteira_perna_esticada'),
    ('CLIP_MUSHI_RASTEIRA_JUDO', 8, 'u_m_rasteira01'),
    ('CLIP_MUSHI_RASTEIRA_JUDO', 10, 'mu8_rasteira_saida'),
]
for clip, ini, ciclo, n in [
        ('CLIP_CORRIDA_INICIO_PIU', 1, PC, 8),
        ('CLIP_CORRIDA_INICIO_PARADO_PIU', 4, PC, 6),
        ('CLIP_VIRAR_CORRIDA_PIU', 1, PC, 6),
        ('CLIP_POUSO_CORRIDA_PIU', 7, PC, 4),
        ('CLIP_FREDA_PIU', 1, PC, 3),
        ('CLIP_CORRIDA_INICIO_MUSHI', 1, MC, 8),
        ('CLIP_CORRIDA_INICIO_PARADO_MUSHI', 4, MC, 6),
        ('CLIP_VIRAR_CORRIDA_MUSHI', 1, MC, 5),
        ('CLIP_POUSO_CORRIDA_MUSHI', 7, MC, 4),
        ('CLIP_FREDA_MUSHI', 1, MC, 6),
        ('CLIP_DASH_FRENTE_MUSHI', 5, MC, 6)]:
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

src = src.replace('VERSAO_JOGO = "0.387.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_NUSCAS_ALEX',
                  'VERSAO_JOGO = "0.388.0" /* AUDITORIA_MOVIMENTACAO_FLUIDEZ_PIU_MUSHI_2026_12_27: '
                  'golpes do Piu com ativo 3/5-4/5 e do Mushi com ativo 1/5 (mesma pose 5x em '
                  '9 golpes) -> ativo 5/5 nos 26 golpes, corrida inicio/virar/pouso/freada/dash '
                  'dos dois com a mesma pose de correr 4-9 quadros; poses existentes do mesmo '
                  'movimento, ticks/hitbox/dano intactos. Anterior: '
                  'AUDITORIA_MOVIMENTACAO_FLUIDEZ_NUSCAS_ALEX', 1)
open(PATH, 'w').write(src)
print(f'total alteracoes: {mudou}')
