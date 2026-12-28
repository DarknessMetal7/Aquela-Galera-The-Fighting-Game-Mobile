#!/usr/bin/env python3
"""Aplica a correcao de fluidez (so pose existente/ordem/tempo visual).

- Troca pose repetida consecutiva por pose existente do mesmo
  movimento, escY do quadro mantido (fatorPose cuida do canvas).
- Bloquear: segunda metade espelha as transformacoes da primeira
  (vai-e-volta), emenda do loop sem salto. Ticks/hit/hurt intactos.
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

def clip_span(name):
    m = re.search(r'val ' + name + r' by lazy \{ ClipAnim\("[^"]+", listOf\(', src)
    assert m, name
    return m.end() - 1, balanced(src, m.end() - 1)  # '(' do listOf .. ')'

def frame_spans(name):
    a, b = clip_span(name)
    body = src[a:b]
    spans = []
    for fm in re.finditer(r'QuadroAnim\("([^"]+)",\s*(\d+)', body):
        s = a + fm.start()
        e = balanced(src, src.index('(', s))
        spans.append((s, e + 1, fm.group(1)))
    return spans

def set_param(text, key, value):
    pat = re.compile(r'\b' + key + r'\s*=\s*-?[\d.]+f?')
    if pat.search(text):
        return pat.sub(f'{key} = {value}', text, count=1)
    # insere antes do fechamento, depois do ultimo parametro
    return text[:-1] + f', {key} = {value})'

def get_param(text, key, default=0.0):
    m = re.search(r'\b' + key + r'\s*=\s*(-?[\d.]+)f?', text)
    return float(m.group(1)) if m else default

def fmt(v):
    return ('%.4f' % v).rstrip('0').rstrip('.') + 'f'

# (clip, indice, pose nova, razao escY = fatorPose antiga/nova)
TROCAS = [
    # Darkness golpes: ativo repetido -> poses existentes do golpe
    ('CLIP_GARRA_BAIXA', 7, 't_garra_baixa', 1.0),
    ('CLIP_GARRA_BAIXA', 8, 'y_garra_baixa_varrida', 1.0),
    ('CLIP_GARRA_BAIXA', 9, 's_garra_baixa_prep', 1.0),
    ('CLIP_GARRA_BAIXA', 10, 'q_garra_baixa_prep', 1.0),
    ('CLIP_GARRA_REKKA1', 10, 't_garra_horizontal', 1.0),
    ('CLIP_GARRA_REKKA1', 11, 't_garra_cruzada', 1.0),
    ('CLIP_GARRA_REKKA1', 12, 't_garra_meio', 1.0),
    ('CLIP_GARRA_REKKA1', 18, 'x_garra_curta_recupera', 1.0),
    ('CLIP_TELEPORTE_SOMBRIO', 10, 't_especial_disparo', 1.0),
    ('CLIP_TELEPORTE_SOMBRIO', 11, 't_especial_meio', 1.0),
    ('CLIP_TELEPORTE_SOMBRIO', 12, 't_especial_carga', 1.0),
    ('CLIP_GARRA_AEREA_CRUZADA', 8, 't_garra_aerea', 1.0),
    ('CLIP_GARRA_AEREA_CRUZADA', 9, 't_garra_cruzada', 1.0),
    ('CLIP_GARRA_EMPURRAO_CD', 8, 't_chute_alto', 1.0),
    ('CLIP_GARRA_EMPURRAO_CD', 9, 'k_chute_medio_extensao', 1.0),
    ('CLIP_GARRA_RECUO', 11, 't_garra_horizontal', 1.0),
    ('CLIP_GARRA_RECUO', 12, 't_garra_recupera', 1.0),
    # Darkness corrida inicio/virar: mesma pose 6-7 quadros
    ('CLIP_CORRIDA_INICIO_DARKNESS', 1, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_CORRIDA_INICIO_DARKNESS', 2, 'y_correr_passagem', 1.0),
    ('CLIP_CORRIDA_INICIO_DARKNESS', 3, 'k_correr_suspensao', 1.0),
    ('CLIP_CORRIDA_INICIO_DARKNESS', 4, 't_correr_impulso', 1.0),
    ('CLIP_CORRIDA_INICIO_DARKNESS', 5, 'r_correr_passada_garras', 1.0),
    ('CLIP_CORRIDA_INICIO_DARKNESS', 8, 'y_correr_contato', 1.0),  # blend->y aprox.
    ('CLIP_CORRIDA_INICIO_PARADO_DARKNESS', 4, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_DARKNESS', 5, 'y_correr_passagem', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_DARKNESS', 6, 'k_correr_suspensao', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_DARKNESS', 7, 't_correr_impulso', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_DARKNESS', 8, 'r_correr_passada_garras', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 1, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 2, 'y_correr_passagem', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 3, 'k_correr_suspensao', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 4, 't_correr_impulso', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 5, 'r_correr_passada_garras', 1.0),
    ('CLIP_VIRAR_CORRIDA_DARKNESS', 9, 'y_correr_contato', 1.0),
    # Batuta soco pesado: impacto extensao, ativo distinto
    ('CLIP_BATUTA_SOCO_PESADO', 6, 't_soco_extensao', 1.0),
    ('CLIP_BATUTA_SOCO_PESADO', 8, 't_soco_recupera', 1.0),
    ('CLIP_BATUTA_SOCO_PESADO', 10, 'bt9_soco_pesado_prep', 1.0),
    # Batuta corrida inicio/virar
    ('CLIP_CORRIDA_INICIO_BATUTA', 1, 'bt9_correr_passada', 1.0),
    ('CLIP_CORRIDA_INICIO_BATUTA', 2, 'x_correr_passagem', 1.0),
    ('CLIP_CORRIDA_INICIO_BATUTA', 3, 't_correr_aereo', 1.0),
    ('CLIP_CORRIDA_INICIO_BATUTA', 4, 'bt7_correr_passada', 1.0),
    ('CLIP_CORRIDA_INICIO_BATUTA', 5, 'x_correr_contato', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_BATUTA', 4, 'bt9_correr_passada', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_BATUTA', 5, 'x_correr_passagem', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_BATUTA', 6, 't_correr_aereo', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_BATUTA', 7, 'bt7_correr_passada', 1.0),
    ('CLIP_CORRIDA_INICIO_PARADO_BATUTA', 8, 'x_correr_contato', 1.0),
    ('CLIP_VIRAR_CORRIDA_BATUTA', 3, 'x_correr_passagem', 1.0),
    ('CLIP_VIRAR_CORRIDA_BATUTA', 5, 'bt9_correr_passada', 1.0),
    ('CLIP_VIRAR_CORRIDA_BATUTA', 6, 'x_correr_passagem', 1.0),
    ('CLIP_VIRAR_CORRIDA_BATUTA', 7, 't_correr_aereo', 1.0),
    ('CLIP_VIRAR_CORRIDA_BATUTA', 8, 'bt7_correr_passada', 1.0),
    ('CLIP_POUSO_CORRIDA_DARKNESS', 7, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_POUSO_CORRIDA_DARKNESS', 8, 'y_correr_passagem', 1.0),
    ('CLIP_POUSO_CORRIDA_DARKNESS', 9, 'k_correr_suspensao', 1.0),
    ('CLIP_POUSO_CORRIDA_DARKNESS', 10, 't_correr_impulso', 1.0),
    ('CLIP_FREDA_DARKNESS', 1, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_FREDA_DARKNESS', 2, 'y_correr_passagem', 1.0),
    ('CLIP_FREDA_DARKNESS', 3, 'k_correr_suspensao', 1.0),
    ('CLIP_DASH_FRENTE_DARKNESS', 8, 'dk9_correr_passada_garras', 1.0),
    ('CLIP_DASH_FRENTE_DARKNESS', 9, 'y_correr_passagem', 1.0),
    ('CLIP_DASH_FRENTE_DARKNESS', 10, 'k_correr_suspensao', 1.0),
    ('CLIP_GARRAS_REKKA2', 18, 'x_garra_curta_recupera', 1.0),
    ('CLIP_POUSO_CORRIDA_BATUTA', 7, 'bt9_correr_passada', 1.0),
    ('CLIP_POUSO_CORRIDA_BATUTA', 8, 'x_correr_passagem', 1.0),
    ('CLIP_POUSO_CORRIDA_BATUTA', 9, 't_correr_aereo', 1.0),
    ('CLIP_POUSO_CORRIDA_BATUTA', 10, 'bt7_correr_passada', 1.0),
    ('CLIP_FREDA_BATUTA', 1, 'bt9_correr_passada', 1.0),
    ('CLIP_FREDA_BATUTA', 2, 'x_correr_passagem', 1.0),
    ('CLIP_FREDA_BATUTA', 3, 't_correr_aereo', 1.0),
    ('CLIP_DASH_FRENTE_BATUTA', 8, 'bt9_correr_passada', 1.0),
    ('CLIP_DASH_FRENTE_BATUTA', 9, 'x_correr_passagem', 1.0),
    ('CLIP_DASH_FRENTE_BATUTA', 10, 't_correr_aereo', 1.0),
    ('CLIP_POUSO_CORRIDA_DARKNESS', 3, 'dk9_pular_joelhos_garras', 1.0),
]

mudou = 0
for clip, idx, pose, razao in TROCAS:
    spans = frame_spans(clip)
    s, e, atual = spans[idx]
    if atual == pose:
        continue
    texto = src[s:e]
    texto = texto.replace(f'QuadroAnim("{atual}"', f'QuadroAnim("{pose}"', 1)
    escy = get_param(texto, 'escY', 1.0) * razao
    texto = set_param(texto, 'escY', fmt(escy))
    src = src[:s] + texto + src[e:]
    mudou += 1
    print(f'{clip}[{idx}] {atual} -> {pose} escY={escy:.4f}')

# Bloquear: espelhar transformacoes da 2a metade (13 quadros)
for m in list(re.finditer(r'val (CLIP_BLOQUEAR(?:_AGACHADO)?(?:_\w+)?) by lazy', src)):
    nome = m.group(1)
    spans = frame_spans(nome)
    if len(spans) != 13:
        print(f'{nome}: {len(spans)} quadros, pulado'); continue
    textos = [src[s:e] for s, e, _ in spans]
    novos = list(textos)
    for i in range(7, 13):
        espelho = textos[12 - i]
        t = novos[i]
        for key, padrao in [('dx', 0), ('dy', 0), ('rot', 0), ('escX', 1), ('escY', 1), ('ghost', 0)]:
            t = set_param(t, key, fmt(get_param(espelho, key, padrao)))
        novos[i] = t
    # aplica de tras pra frente pra nao invalidar offsets
    for i in range(12, 6, -1):
        if novos[i] != textos[i]:
            s, e, _ = spans[i]
            src = src[:s] + novos[i] + src[e:]
            mudou += 1
    print(f'{nome}: emenda espelhada')

open(PATH, 'w').write(src)
print(f'total alteracoes: {mudou}')
