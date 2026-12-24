#!/usr/bin/env python3
"""Aquela Galera - The Fighting Game / Mobile 0.179.0.

Lacuna (auditoria 2026-12-23 11:04): o Darkness era o unico
principal com virar-corrida e corrida-inicio em 6 poses
distintas em 10 slots (Batuta/Nuscas/Alex/Piu/Mushi/Sombra
ja tinham 10/10 com meios u_* das rodadas deles); os clips
genericos (novos/fallback) idem 6/10. A segunda metade
repetia correr..correr4.

Fechamento sem PNG novo: slots 6-9 viram meios morph
DERIVADOS ja existentes no disco (m_*/t_* do ciclo de
correr, declarados, nao desenho a mao, nao igual ao
video), sequencias diferenciadas virar x inicio. So o
NOME da pose muda por indice: ticks/transformacoes/hurt/
hit/resposta ao botao identicos ao backup. fatorPose dos
meios ja existia (media das fontes); os 8 do Darkness
entram no preload dele.

Uso: python3 tools/aplicar_virar_corrida_darkness_0.179.0_2026_12_23.py
(idempotente a partir do backup 0.178.0)
"""
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
KT = os.path.join(RAIZ, "app/src/main/java/br/com/"
                  "darknessmetal7/guigofighters/MainActivity.kt")
BAK = os.path.join(AQUI, "MainActivity-antes-0.179.0-"
                   "virar-corrida-darkness-2026-12-23.kt.bak")
GRADLE = os.path.join(RAIZ, "app/build.gradle.kts")

TROCAS = {
    "CLIP_VIRAR_CORRIDA_DARKNESS": {
        6: "m_correr6_correr", 7: "t_correr_correr2_67",
        8: "m_correr3_correr4", 9: "m_correr4_correr5"},
    "CLIP_CORRIDA_INICIO_DARKNESS": {
        6: "t_correr6_correr_33", 7: "t_correr_correr2_33",
        8: "t_correr3_correr4_33", 9: "t_correr4_correr5_33"},
    "CLIP_VIRAR_CORRIDA": {
        6: "m_correr6_correr", 7: "m_correr_correr2",
        8: "m_correr3_correr4", 9: "m_correr4_correr5"},
    "CLIP_CORRIDA_INICIO": {
        6: "correr6v15", 7: "m_correr_correr2",
        8: "correr6v25", 9: "m_correr4_correr5"},
}

src = open(BAK, encoding="utf-8").read()

for var, slots in TROCAS.items():
    m = re.search(r'val ' + var + r' by lazy \{ ClipAnim\('
                  r'"[^"]+", listOf\((.*?)\)\)[^\n]*\n', src, re.S)
    assert m, var
    corpo = m.group(1)
    quadros = list(re.finditer(r'QuadroAnim\("([^"]+)"', corpo))
    assert len(quadros) == 10, (var, len(quadros))
    novo = corpo
    # troca de tras pra frente pra nao deslocar indices
    for idx in sorted(slots, reverse=True):
        q = quadros[idx]
        novo = (novo[:q.start(1)] + slots[idx] +
                novo[q.end(1):])
    src = src[:m.start(1)] + novo + src[m.end(1):]

# preload do Darkness: meios de correr ja usados no ciclo
velho = '"u_max01", "u_max02", "u_max03", "u_max04")'
novo = ('"u_max01", "u_max02", "u_max03", "u_max04",\n'
        '        // 0.179.0 meios virar-corrida/corrida-inicio\n'
        '        "m_correr6_correr", "t_correr_correr2_67",\n'
        '        "m_correr3_correr4", "m_correr4_correr5",\n'
        '        "t_correr6_correr_33", "t_correr_correr2_33",\n'
        '        "t_correr3_correr4_33", "t_correr4_correr5_33")')
assert src.count(velho) == 1
src = src.replace(velho, novo)

assert src.count('VERSAO_JOGO = "0.178.0"') == 1
src = src.replace('VERSAO_JOGO = "0.178.0"',
                  'VERSAO_JOGO = "0.179.0"')
open(KT, "w", encoding="utf-8").write(src)

g = open(GRADLE, encoding="utf-8").read()
g = g.replace('versionName = "0.178.0"', 'versionName = "0.179.0"')
g = g.replace("versionCode = 242", "versionCode = 243")
open(GRADLE, "w", encoding="utf-8").write(g)
print("0.179.0 aplicado: 4 clips, slots 6-9, sem PNG novo")
