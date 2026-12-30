#!/usr/bin/env python3
"""Remapeia clips: 24 so19_* Sombra substituem referencia repetida s2_* sem hit (derivados ja zerados) nos clips proprios/vizinhos declarados, ticks/caixas intactos. Blend 0/672. Versao 0.486.0/code549 -> 0.487.0/code550. Idempotente pelo marcador. Local sem subir ainda."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_prep": (["CLIP_IMPACTO_GUARDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "impacto_guarda_volta": (["CLIP_IMPACTO_GUARDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_agachado_prep": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA","CLIP_BLOQUEAR_AGACHADO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_volta": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA","CLIP_BLOQUEAR_AGACHADO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (["CLIP_CAIR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "sumico_prep": (["CLIP_VIRAR_SOMBRA","CLIP_VIRAR_AGACHADO_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_VIRAR_CORRIDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sumico_volta": (["CLIP_VIRAR_SOMBRA","CLIP_VIRAR_AGACHADO_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_VIRAR_CORRIDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "vitoria_prep": (["CLIP_VITORIA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_ANDAR_FIM_SOMBRA","CLIP_SAIR_GUARDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_ANDAR_FIM_SOMBRA","CLIP_SAIR_GUARDA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "recuo_prep": (["CLIP_DASH_TRAS_SOMBRA","CLIP_ANDAR_TRAS_SOMBRA","CLIP_SOMBRA_POSTURA_RECUO","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "recuo_volta": (["CLIP_DASH_TRAS_SOMBRA","CLIP_ANDAR_TRAS_SOMBRA","CLIP_SOMBRA_POSTURA_RECUO","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "andar_tras_prep": (["CLIP_ANDAR_TRAS_SOMBRA","CLIP_ANDAR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (["CLIP_ANDAR_TRAS_SOMBRA","CLIP_ANDAR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_prep": (["CLIP_POUSO_ANDAR_SOMBRA","CLIP_ANDAR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_volta": (["CLIP_POUSO_ANDAR_SOMBRA","CLIP_ANDAR_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (["CLIP_ROLAMENTO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_SOMBRA","CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_DESCER_DEFESA_SOMBRA","CLIP_SUBIR_DEFESA_SOMBRA","CLIP_POUSO_SOMBRA","CLIP_POUSO_CORRIDA_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_SOMBRA_CHUTE_AEREO","CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO19_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so19_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("s2_b_") or "hit" in params: continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou:
            # blend esgotado: referencia repetida sem hit no clip proprio/vizinho
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or not token.startswith("s2_"): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "so19_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.487.0 triplo19 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1920261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1920261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1920261228(pose) ?:\n        fatorPoseSo1920261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so19_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO19_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.487.0 triplo19 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO19_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO18_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO18_SOMBRA +\n                        POSES_PRELOAD_TRIPLO19_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.486.0" /* TRIPLO19_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.487.0" /* TRIPLO19_SOMBRA_2026_12_28: '
            '24 poses novas so19_* do Sombra preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva (folhas chroma verde da opcao D + contato triplo18, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'derivados ja zerados: substituindo referencia repetida s2_* sem hit, clip proprio/vizinho declarado, sem apagar pose, ticks/caixas '
            'intactos (blend 0/672, Sombra 432->456 poses novas); '
            'fatorPoseSo1920261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, sumico fumaca roxa grande, cair horizontal, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.485.0 /* TRIPLO19_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 549" in g and 'versionName = "0.486.0"' in g
    GRADLE.write_text(g.replace('versionCode = 549','versionCode = 550').replace('versionName = "0.486.0"','versionName = "0.487.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.487.0/550 trocas",len(trocas))
if __name__ == "__main__": main()
