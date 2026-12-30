#!/usr/bin/env python3
"""Remapeia clips: 24 mu19_* Mushi substituem slot blend m2_b_* sem hit (17) ou referencia repetida sem hit (7, blend esgotado)
do clip do golpe, ticks/caixas intactos. Blend 17->0/912.
Versao 0.485.0/code548 -> 0.486.0/code549. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_prep": (["CLIP_IMPACTO_GUARDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "impacto_guarda_volta": (["CLIP_IMPACTO_GUARDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "impacto_guarda_agachado_prep": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_volta": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (["CLIP_CAIR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "sumico_prep": (["CLIP_VIRAR_MUSHI","CLIP_VIRAR_AGACHADO_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_VIRAR_CORRIDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sumico_volta": (["CLIP_VIRAR_MUSHI","CLIP_VIRAR_AGACHADO_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_VIRAR_CORRIDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "vitoria_prep": (["CLIP_VITORIA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_ANDAR_FIM_MUSHI","CLIP_SAIR_GUARDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_ANDAR_FIM_MUSHI","CLIP_SAIR_GUARDA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "recuo_prep": (["CLIP_DASH_TRAS_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_MUSHI_POSTURA_RECUO","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "recuo_volta": (["CLIP_DASH_TRAS_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_MUSHI_POSTURA_RECUO","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "andar_tras_prep": (["CLIP_ANDAR_TRAS_MUSHI","CLIP_ANDAR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (["CLIP_ANDAR_TRAS_MUSHI","CLIP_ANDAR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_prep": (["CLIP_POUSO_ANDAR_MUSHI","CLIP_ANDAR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_andar_volta": (["CLIP_POUSO_ANDAR_MUSHI","CLIP_ANDAR_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (["CLIP_ROLAMENTO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VIRAR_DEFESA_MUSHI","CLIP_DESCER_DEFESA_MUSHI","CLIP_SUBIR_DEFESA_MUSHI","CLIP_POUSO_MUSHI","CLIP_POUSO_CORRIDA_MUSHI","CLIP_POUSO_AGACHADO_MUSHI","CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI","CLIP_SAIR_GUARDA_AGACHADO_MUSHI","CLIP_DERROTA_MUSHI","CLIP_MUSHI_CHUTE_AEREO","CLIP_POUSO_ANDAR_MUSHI"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO19_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu19_{pose}"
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
                    if "hit" in params or token.startswith(("mu19_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu19_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.486.0 triplo19 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1920261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1920261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1920261228(pose) ?:\n        fatorPoseMu1920261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu19_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.486.0 triplo19 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO19_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO18_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO19_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.485.0" /* TRIPLO19_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.486.0" /* TRIPLO19_MUSHI_2026_12_28: '
            '24 poses novas mu19_* do Mushi preparacao/volta de tonto/impacto_guarda/impacto_guarda_agachado/cair/sumico/vitoria/recuo/apanhar_aereo/andar_tras/pouso_andar/rolamento/esquiva (folhas chroma magenta da opcao E + contato triplo18, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            '17 substituindo slot blend m2_b_* sem hit e 7 referencia repetida sem hit (blend esgotado), clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 17->0/912, Mushi 432->456 poses novas); '
            'fatorPoseMu1920261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.485.0 /* TRIPLO19_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 548" in g and 'versionName = "0.485.0"' in g
    GRADLE.write_text(g.replace('versionCode = 548','versionCode = 549').replace('versionName = "0.485.0"','versionName = "0.486.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.486.0/549 trocas",len(trocas))
if __name__ == "__main__": main()
