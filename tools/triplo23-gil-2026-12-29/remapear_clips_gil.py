#!/usr/bin/env python3
"""Remapeia clips: 24 gl23_* Gil substituem slot blend g2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 27->20/942. Versao 0.532.0/code595 -> 0.533.0/code596. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "chute_forte_prep": (['CLIP_FORTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_forte_volta": (['CLIP_FORTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_prep": (['CLIP_CHUTE_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_volta": (['CLIP_CHUTE_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_aereo_prep": (['CLIP_SOCO_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_aereo_volta": (['CLIP_SOCO_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (['CLIP_ANDAR_TRAS_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (['CLIP_ANDAR_TRAS_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_prep": (['CLIP_CORRIDA_INICIO_PARADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_volta": (['CLIP_CORRIDA_INICIO_PARADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_prep": (['CLIP_SAIR_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_volta": (['CLIP_SAIR_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_prep": (['CLIP_DESCER_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_volta": (['CLIP_DESCER_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_prep": (['CLIP_SUBIR_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_volta": (['CLIP_SUBIR_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_prep": (['CLIP_IMPACTO_GUARDA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_volta": (['CLIP_IMPACTO_GUARDA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_volta": (['CLIP_IMPACTO_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_prep": (['CLIP_APANHAR_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_volta": (['CLIP_APANHAR_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_prep": (['CLIP_BLOQUEAR_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO23_GIL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl23_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("g2_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("gl23_","g2_b_")): continue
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
    linhas = "\n".join(f'        "gl23_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.533.0 triplo23 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl2320261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf2320261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf2320261229(pose) ?:\n        fatorPoseGl2320261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl23_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO22_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.533.0 triplo23 Gil (so gil; Sombra copia le a pasta gil)\n"
                    f"    private val POSES_PRELOAD_TRIPLO23_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO22_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO22_GIL +\n                        POSES_PRELOAD_TRIPLO23_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.532.0" /* TRIPLO23_RAFAEL_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.533.0" /* TRIPLO23_GIL_2026_12_29: '
            '24 poses novas gl23_* do Gil Kurtinho preparacao/volta de chute_forte/chute_aereo/soco_aereo/andar_tras/corrida_inicio_parado/sair_guarda_agachado/descer_defesa/subir_defesa/impacto_guarda/impacto_guarda_agachado/apanhar_aereo/bloquear_agachado (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo22, cabelao castanho ondulado bigode/cavanhaque/barba curta tatuagens camiseta cinza-escuro corrente prateada cargo preta magro, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend g2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 27->20/942 (7 slots blend + 17 referencia repetida sem hit onde blend do clip esgotou), Gil 528->552 poses novas); '
            'fatorPoseGl2320261229 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, impacto prep cabeca pra tras, apanhar aereo diagonal, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.532.0 /* TRIPLO23_RAFAEL_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 595" in g and 'versionName = "0.532.0"' in g
    GRADLE.write_text(g.replace('versionCode = 595','versionCode = 596').replace('versionName = "0.532.0"','versionName = "0.533.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.533.0/596 trocas",len(trocas), "blend", kt.count('QuadroAnim("g2_b_'))
if __name__ == "__main__": main()
