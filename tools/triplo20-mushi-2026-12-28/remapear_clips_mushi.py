#!/usr/bin/env python3
"""Remapeia clips: 24 mu20_* Mushi substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/912. Versao 0.496.0/code559 -> 0.497.0/code560. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "max_prep": (['CLIP_MAX_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "max_volta": (['CLIP_MAX_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_prep": (['CLIP_ANDAR_MUSHI', 'CLIP_ANDAR_INICIO_MUSHI', 'CLIP_ANDAR_FIM_MUSHI', 'CLIP_ANDAR_TRAS_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_volta": (['CLIP_ANDAR_MUSHI', 'CLIP_ANDAR_INICIO_MUSHI', 'CLIP_ANDAR_FIM_MUSHI', 'CLIP_ANDAR_TRAS_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_prep": (['CLIP_BLOQUEAR_MUSHI', 'CLIP_IMPACTO_GUARDA_MUSHI', 'CLIP_ENTRAR_GUARDA_MUSHI', 'CLIP_SAIR_GUARDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_volta": (['CLIP_BLOQUEAR_MUSHI', 'CLIP_IMPACTO_GUARDA_MUSHI', 'CLIP_ENTRAR_GUARDA_MUSHI', 'CLIP_SAIR_GUARDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_prep": (['CLIP_BLOQUEAR_AGACHADO_MUSHI', 'CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_MUSHI', 'CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (['CLIP_AGACHAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (['CLIP_AGACHAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_prep": (['CLIP_LEVANTAR_MUSHI', 'CLIP_CAIR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_volta": (['CLIP_LEVANTAR_MUSHI', 'CLIP_CAIR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_prep": (['CLIP_REC_AEREA_MUSHI', 'CLIP_APANHAR_AEREO_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_volta": (['CLIP_REC_AEREA_MUSHI', 'CLIP_APANHAR_AEREO_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_corrida_prep": (['CLIP_VIRAR_CORRIDA_MUSHI', 'CLIP_CORRER_MUSHI', 'CLIP_FREDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_corrida_volta": (['CLIP_VIRAR_CORRIDA_MUSHI', 'CLIP_CORRER_MUSHI', 'CLIP_FREDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_prep": (['CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SAIR_GUARDA_MUSHI', 'CLIP_IDLE_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_volta": (['CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SAIR_GUARDA_MUSHI', 'CLIP_IDLE_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_prep": (['CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_ENTRAR_GUARDA_MUSHI', 'CLIP_BLOQUEAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_volta": (['CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_ENTRAR_GUARDA_MUSHI', 'CLIP_BLOQUEAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_prep": (['CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_CORRER_MUSHI', 'CLIP_FREDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_volta": (['CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_CORRER_MUSHI', 'CLIP_FREDA_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_prep": (['CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_BLOQUEAR_AGACHADO_MUSHI', 'CLIP_AGACHAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_volta": (['CLIP_SAIR_GUARDA_AGACHADO_MUSHI', 'CLIP_BLOQUEAR_AGACHADO_MUSHI', 'CLIP_AGACHAR_MUSHI', 'CLIP_ENTRADA_MUSHI', 'CLIP_TAUNT_MUSHI', 'CLIP_VIRAR_DEFESA_MUSHI', 'CLIP_DESCER_DEFESA_MUSHI', 'CLIP_SUBIR_DEFESA_MUSHI', 'CLIP_POUSO_MUSHI', 'CLIP_POUSO_CORRIDA_MUSHI', 'CLIP_POUSO_AGACHADO_MUSHI', 'CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI', 'CLIP_DERROTA_MUSHI', 'CLIP_MUSHI_CHUTE_AEREO', 'CLIP_POUSO_ANDAR_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO20_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu20_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("m2_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("mu20_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu20_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.497.0 triplo20 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2020261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2020261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2020261228(pose) ?:\n        fatorPoseMu2020261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu20_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO19_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.497.0 triplo20 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO20_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO19_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO20_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.496.0" /* TRIPLO20_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.497.0" /* TRIPLO20_MUSHI_2026_12_28: '
            '24 poses novas mu20_* do Mushi preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado (folhas chroma magenta da opcao E + contato triplo19, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/912, Mushi 456->480 poses novas); '
            'fatorPoseMu2020261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, max aura nos pes, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.496.0 /* TRIPLO20_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 559" in g and 'versionName = "0.496.0"' in g
    GRADLE.write_text(g.replace('versionCode = 559','versionCode = 560').replace('versionName = "0.496.0"','versionName = "0.497.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.497.0/560 trocas",len(trocas))
if __name__ == "__main__": main()
