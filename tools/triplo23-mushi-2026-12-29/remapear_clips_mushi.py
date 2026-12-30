#!/usr/bin/env python3
"""Remapeia clips: 24 mu23_* Mushi substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/912. Versao 0.529.0/code592 -> 0.530.0/code593. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_judo_prep": (['CLIP_MUSHI_CHUTE_JUDO']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_judo_volta": (['CLIP_MUSHI_CHUTE_JUDO']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_prep": (['CLIP_MUSHI_CHUTE_AEREO']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_volta": (['CLIP_MUSHI_CHUTE_AEREO']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "palma_aerea_prep": (['CLIP_MUSHI_PALMA_AEREA']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "palma_aerea_volta": (['CLIP_MUSHI_PALMA_AEREA']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (['CLIP_ANDAR_TRAS_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (['CLIP_ANDAR_TRAS_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_prep": (['CLIP_CORRIDA_INICIO_PARADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_volta": (['CLIP_CORRIDA_INICIO_PARADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_prep": (['CLIP_SAIR_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_volta": (['CLIP_SAIR_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_prep": (['CLIP_DESCER_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_volta": (['CLIP_DESCER_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_prep": (['CLIP_SUBIR_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_volta": (['CLIP_SUBIR_DEFESA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_prep": (['CLIP_IMPACTO_GUARDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_volta": (['CLIP_IMPACTO_GUARDA_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_volta": (['CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_prep": (['CLIP_APANHAR_AEREO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_volta": (['CLIP_APANHAR_AEREO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_prep": (['CLIP_BLOQUEAR_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_MUSHI']+['CLIP_ENTRADA_MUSHI','CLIP_VIRAR_DEFESA_MUSHI','CLIP_SAIR_GUARDA_PASSO_MUSHI','CLIP_DERROTA_MUSHI','CLIP_TAUNT_MUSHI'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO23_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu23_{pose}"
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
                    if "hit" in params or token.startswith(("mu23_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu23_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.530.0 triplo23 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2320261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2320261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2320261229(pose) ?:\n        fatorPoseMu2320261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu23_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO22_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.530.0 triplo23 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO23_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO22_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO23_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.529.0" /* TRIPLO23_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.530.0" /* TRIPLO23_MUSHI_2026_12_29: '
            '24 poses novas mu23_* do Mushi preparacao/volta de chute_judo/chute_aereo/palma_aerea/andar_tras/corrida_inicio_parado/sair_guarda_agachado/descer_defesa/subir_defesa/impacto_guarda/impacto_guarda_agachado/apanhar_aereo/bloquear_agachado (folhas chroma magenta da opcao E + contato triplo22, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/912, Mushi 528->552 poses novas); '
            'fatorPoseMu2320261229 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, palma_aerea_prep no chao, corrida prep le corrida, impacto_guarda_prep cobre rosto, apanhar_aereo diagonal, maos abertas algumas, voltas le guarda, agachados semelhantes, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.529.0 /* TRIPLO23_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 592" in g and 'versionName = "0.529.0"' in g
    GRADLE.write_text(g.replace('versionCode = 592','versionCode = 593').replace('versionName = "0.529.0"','versionName = "0.530.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.530.0/593 trocas",len(trocas))
if __name__ == "__main__": main()
