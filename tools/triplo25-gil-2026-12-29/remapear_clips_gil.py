#!/usr/bin/env python3
"""Remapeia clips: 24 gl25_* Gil substituem slot blend g2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 17->0 esperado apos aplicar. Versao 0.554.0/code617 -> 0.555.0/code618. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "corrida_inicio_meio": (['CLIP_CORRIDA_INICIO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.85, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_saida": (['CLIP_CORRIDA_INICIO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.95, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_agachado_meio": (['CLIP_POUSO_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "freda_meio": (['CLIP_FREDA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "max_meio": (['CLIP_MAX_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.4, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_meio": (['CLIP_IMPACTO_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.6, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_meio": (['CLIP_SUBIR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.8, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_saida": (['CLIP_SUBIR_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.95, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_meio": (['CLIP_SUBIR_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.55, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_fim_meio": (['CLIP_ANDAR_FIM_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.65, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_agachado_meio": (['CLIP_ENTRAR_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.65, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_meio": (['CLIP_SAIR_GUARDA_AGACHADO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.95, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_inicio": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.1, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_meio": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.3, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_giro": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.4, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_saida": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.55, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_recupera": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.75, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_fim": (['CLIP_UNICO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "correr_meio": (['CLIP_CORRER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.5, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_defesa_meio": (['CLIP_VIRAR_DEFESA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.5, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_meio": (['CLIP_DESCER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.5, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_inicio_meio": (['CLIP_ANDAR_INICIO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.2, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "frente_meio": (['CLIP_FRENTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.3, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_corrida_meio": (['CLIP_VIRAR_CORRIDA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.5, "meio/saida sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_GIL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl25_{pose}"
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
                    if "hit" in params or token.startswith(("gl25_","g2_b_")): continue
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
    linhas = "\n".join(f'        "gl25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.555.0 triplo25 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf2520261229(pose) ?:\n        fatorPoseGl2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.555.0 triplo25 Gil (so gil; Sombra copia le a pasta gil)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO24_GIL +\n                        POSES_PRELOAD_TRIPLO25_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.554.0" /* TRIPLO25_RAFAEL_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.555.0" /* TRIPLO25_GIL_2026_12_29: '
            '24 poses novas gl25_* do Gil Kurtinho meio/saida de corrida_inicio/pouso_agachado/freda/max/impacto_guarda_agachado/subir/subir_defesa/andar_fim/entrar_guarda_agachado/sair_guarda_agachado/unico/correr/virar_defesa/descer/andar_inicio/frente/virar_corrida (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo24, cabelao castanho ondulado bigode/cavanhaque/barba curta tatuagens camiseta cinza-escuro corrente prateada cargo preta magro, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend g2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 17->BLEND_FINAL/942, Gil 576->600 poses novas); '
            'fatorPoseGl2520261229 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, freda diagonal, max aura roxa nos pes, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.554.0 /* TRIPLO25_RAFAEL_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    blend_final = kt.count('QuadroAnim("g2_b_')
    kt = kt.replace('blend 17->BLEND_FINAL/942', f'blend 17->{blend_final}/942')
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 617" in g and 'versionName = "0.554.0"' in g
    GRADLE.write_text(g.replace('versionCode = 617','versionCode = 618').replace('versionName = "0.554.0"','versionName = "0.555.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.555.0/618 trocas",len(trocas), "blend", kt.count('QuadroAnim("g2_b_'))
if __name__ == "__main__": main()
