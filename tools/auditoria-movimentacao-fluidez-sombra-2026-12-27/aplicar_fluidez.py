#!/usr/bin/env python3
"""Aplica a correcao de fluidez do Sombra (so pose existente).

Corrida/dash/freada/pouso/andar-tras/virar-defesa repetidos ->
ciclo existente do proprio Sombra; troca de estilo espera estar
livre e entra taunt curto 22f, igual 3DS/R36S. Ticks/hit/hurt
intactos, escY do quadro mantido. Idempotente.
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

C = ['correr2', 'correr3', 'so8_correr_manto_baixo', 'correr4',
     'so3_correr_passada_baixa', 'correr5', 't_correr_aereo',
     'so4_correr_manto_voando', 'correr6', 'so2_correr_manto',
     'so7_correr_inclinado_manto', 'so5_correr_inclinado_manto']
A = ['so4_andar_tras_passo_manto', 's2_andar', 't_andar_passagem',
     'so7_andar_passo_manto', 't_andar_calcanhar', 'so2_andar_passada',
     'so3_andar_passo_cruzado', 'so5_andar_passo_manto',
     'so8_andar_manto_arrastando']

TROCAS = []
# corrida inicio: 0 correr, 6 so6 passada ficam
for idx, pose in zip([1,2,3,4,5,7,8,9], C):
    TROCAS.append(('CLIP_CORRIDA_INICIO_SOMBRA', idx, pose))
for idx, pose in zip([4,5,6,7,8,9], C):
    TROCAS.append(('CLIP_CORRIDA_INICIO_PARADO_SOMBRA', idx, pose))
for idx, pose in zip([1,2,3,4,5,6,8,9], C):
    TROCAS.append(('CLIP_VIRAR_CORRIDA_SOMBRA', idx, pose))
for idx, pose in zip([2,7,8,9,10], C):
    TROCAS.append(('CLIP_DASH_FRENTE_SOMBRA', idx, pose))
for idx, pose in zip([1,2,3], C):
    TROCAS.append(('CLIP_FREDA_SOMBRA', idx, pose))
TROCAS += [('CLIP_POUSO_CORRIDA_SOMBRA', 1, 'so2_pouso_meio'),
           ('CLIP_POUSO_CORRIDA_SOMBRA', 2, 'so5_pouso_manto_aberto')]
for idx, pose in zip([7,8,9,10], C):
    TROCAS.append(('CLIP_POUSO_CORRIDA_SOMBRA', idx, pose))
for idx in range(1, 18):
    TROCAS.append(('CLIP_ANDAR_TRAS_SOMBRA', idx, A[(idx-1) % len(A)]))
TROCAS += [('CLIP_VIRAR_DEFESA_SOMBRA', 1, 'so2_bloquear_cruzado'),
           ('CLIP_VIRAR_DEFESA_SOMBRA', 2, 'so3_bloquear_manto_frente')]

mudancas = 0
for name, idx, pose in sorted(TROCAS, key=lambda t: -frame_spans(t[0])[t[1]][0]):
    s, e, atual = frame_spans(name)[idx]
    if atual == pose: continue
    trecho = src[s:e]
    novo = trecho.replace(f'QuadroAnim("{atual}"', f'QuadroAnim("{pose}"', 1)
    assert novo != trecho, (name, idx)
    src = src[:s] + novo + src[e:]
    mudancas += 1

# troca de estilo: espera livre + taunt curto (3DS/R36S)
antes = """            if (l.trocaEstiloT > 0f && !perdeuTerco) continue
            if (l.ataque > 0 || l.hitstun > 0f || !l.noChao() ||
                l.caido) continue"""
depois = """            if (l.trocaEstiloT > 0f && !perdeuTerco) continue
            // AUDITORIA_MOVIMENTACAO_FLUIDEZ_SOMBRA_2026_12_27:
            // espera estar livre igual 3DS (ocupado) e R36S
            // (act livre): nao troca no blockstun, tonto,
            // rolamento/esquiva, levantando nem no taunt --
            // antes trocava no meio e o sprite saltava de
            // estilo sem transicao
            if (l.ocupado() || !l.noChao() ||
                l.levantarT > 0f || l.dancaT > 0f) continue"""
if antes in src:
    src = src.replace(antes, depois, 1); mudancas += 1

antes2 = """            l.estiloIdx = novo
            l.def = LUTADORES[novo]
            avisarEstiloAssombrado(l)"""
depois2 = """            l.estiloIdx = novo
            l.def = LUTADORES[novo]
            // taunt curto de 22f da troca, igual 3DS/R36S:
            // cancela corrida/dash e assenta no estilo novo
            // nas trevas (olhos vermelhos), vulneravel e sem
            // texto do que copiou; sem energia de taunt
            l.correndo = false; l.dashT = 0f; l.vx = 0f
            l.ataque = 4; l.jaAcertou = true
            l.ataqueDur = 22f / 60f; l.ataqueT = l.ataqueDur
            l.golpeDano = 0f; l.golpeAlcance = 0f
            l.golpeEmpurrao = 0f; l.golpeRotulo = ""
            avisarEstiloAssombrado(l)"""
if antes2 in src:
    src = src.replace(antes2, depois2, 1); mudancas += 1

# versao
for a, b in [('VERSAO_JOGO = "0.390.0"', 'VERSAO_JOGO = "0.391.0"')]:
    if a in src:
        src = src.replace(a, b, 1); mudancas += 1

open(PATH, 'w').write(src)

gradle_path = f'{ROOT}/app/build.gradle.kts'
g = open(gradle_path).read()
g2 = g.replace('versionCode = 453', 'versionCode = 454').replace(
    'versionName = "0.390.0"', 'versionName = "0.391.0"')
if g2 != g:
    open(gradle_path, 'w').write(g2); mudancas += 1

print(f'alteracoes: {mudancas}')
