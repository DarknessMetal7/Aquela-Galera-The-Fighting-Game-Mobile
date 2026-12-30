#!/usr/bin/env python3
"""Remapeia clips: 24 p6_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 388->364/918.
Versao 0.317.0/380 -> 0.318.0/381. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "idle_quicando_guarda": (["CLIP_IDLE_PIU"], 0.5, ""),
 "bloquear_antebracos_cruzados": (["CLIP_BLOQUEAR_PIU"], 0.5, ""),
 "bloquear_agachado_guarda_baixa": (["CLIP_BLOQUEAR_AGACHADO_PIU"], 0.5, ""),
 "agachar_descendo_maos": (["CLIP_AGACHAR_PIU"], 0.5, ""),
 "impacto_guarda_recuo_bracos_altos": (["CLIP_IMPACTO_GUARDA_PIU"], 0.5, "bracos altos le apanhar"),
 "impacto_guarda_agachado_cabeca": (["CLIP_IMPACTO_GUARDA_AGACHADO_PIU"], 0.5, "cabeca baixa"),
 "apanhar_barriga_recuo": (["CLIP_APANHAR_PIU"], 0.5, "dente rangendo"),
 "apanhar_aereo_arqueado_costas": (["CLIP_APANHAR_AEREO_PIU"], 0.5, "costas"),
 "soco_baixo_esticado": (["CLIP_PIU_SOCO_BAIXO"], 0.5, ""),
 "soco_aereo_descendo": (["CLIP_PIU_SOCO_AEREO"], 0.5, "aereo"),
 "chute_aereo_esticado": (["CLIP_PIU_CHUTE_AEREO"], 0.5, ""),
 "dash_tras_passo_rapido": (["CLIP_DASH_TRAS_PIU"], 0.5, "le corrida frente"),
 "virar_passo_torcendo": (["CLIP_VIRAR_PIU"], 0.5, "le andar"),
 "virar_agachado_passo": (["CLIP_VIRAR_AGACHADO_PIU"], 0.5, ""),
 "pouso_joelhos_dobrados": (["CLIP_POUSO_PIU"], 0.5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_PIU"], 0.5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_PIU"], 0.5, ""),
 "sair_guarda_relaxado": (["CLIP_SAIR_GUARDA_PIU"], 0.5, ""),
 "subir_agachar_joelho": (["CLIP_SUBIR_PIU"], 0.5, "vizinho descer"),
 "descer_agachar_inclinado": (["CLIP_DESCER_PIU"], 0.5, "vizinho subir"),
 "dash_frente_avanco": (["CLIP_DASH_FRENTE_PIU"], 0.5, ""),
 "freada_derrapagem_recuo": (["CLIP_FREDA_PIU"], 0.5, "sem poeira"),
 "rodado_curto_prep_torcao": (["CLIP_PIU_RODADO_CURTO"], 0.5, ""),
 "beat_final_prep_bracos_tras": (["CLIP_PIU_BEAT_FINAL"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO6_PIU_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p6_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("p_b_") or "hit" in params: continue
                pos = ini + fm.start(1)
                if pos in usados: continue
                esc = re.search(r'escY = ([\d.]+)f', params)
                dist = abs(float(esc.group(1))-1) if esc else .05
                cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
            if cand:
                cand.sort(); achou = cand[0]; break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "p6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.318.0 triplo6 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP6Piu20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA6Alex20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseA6Alex20261227(pose) ?:\n        fatorPoseP6Piu20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.318.0 triplo6 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO5_PIU"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO6_PIU" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.317.0" /* TRIPLO6_ALEX_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.318.0" /* TRIPLO6_PIU_2026_12_27: '
            '24 poses novas p6_* do Piu Poi Pangua (folhas chroma magenta da opcao C aprovada '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend p_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 388->364/918, Piu 168->192 poses novas); '
            'fatorPoseP6Piu20261227 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas impacto bracos altos, apanhar dente rangendo, dash tras le corrida, virar le andar, subir/descer vizinhos, freada sem poeira, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.317.0 /* TRIPLO6_ALEX_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 380" in g and 'versionName = "0.317.0"' in g
    GRADLE.write_text(g.replace("versionCode = 380","versionCode = 381").replace('versionName = "0.317.0"','versionName = "0.318.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.318.0/381 trocas",len(trocas))
if __name__ == "__main__": main()
