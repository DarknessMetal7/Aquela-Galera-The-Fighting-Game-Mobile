#!/usr/bin/env python3
"""Remapeia clips: 24 p7_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 364->340/918.
Versao 0.328.0/391 -> 0.329.0/392. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_ajusta_bone": (["CLIP_ENTRADA_PIU"], 0.5, ""),
 "taunt_chamando_aponta": (["CLIP_TAUNT_PIU"], 0.5, "aponta dedo"),
 "vitoria_bracos_alto": (["CLIP_VITORIA_PIU"], 0.5, "sorriso largo"),
 "tonto_balanco_tras": (["CLIP_TONTO_PIU"], 0.5, "cabeca tras"),
 "derrota_joelhos_cabeca": (["CLIP_DERROTA_PIU"], 0.5, ""),
 "andar_passo_guarda": (["CLIP_ANDAR_PIU"], 0.5, ""),
 "andar_tras_guarda_passo": (["CLIP_ANDAR_TRAS_PIU"], 0.5, ""),
 "correr_inclinado_frente": (["CLIP_CORRER_PIU"], 0.5, "aereo"),
 "pular_subindo_guarda": (["CLIP_PULAR_PIU"], 0.5, ""),
 "rolamento_ombro_bola": (["CLIP_ROLAMENTO_PIU"], 0.5, "bola"),
 "esquiva_saida_bracos": (["CLIP_ESQUIVA_PIU"], 0.5, ""),
 "cair_costas_arqueado": (["CLIP_CAIR_PIU"], 0.5, "horizontal"),
 "levantar_apoio_mao": (["CLIP_LEVANTAR_PIU"], 0.5, ""),
 "rec_aerea_torcendo_giro": (["CLIP_REC_AEREA_PIU"], 0.5, ""),
 "max_carga_azul": (["CLIP_MAX_PIU"], 0.5, "aura azul grande"),
 "dash_frente_lanco_baixo": (["CLIP_DASH_FRENTE_PIU"], 0.5, ""),
 "virar_passo_costas_olhar": (["CLIP_VIRAR_PIU"], 0.5, "costas"),
 "freada_derrapagem_tras": (["CLIP_FREDA_PIU"], 0.5, "poeira"),
 "chute_rodado_prep_perna": (["CLIP_PIU_CHUTE_RODADO"], 0.5, ""),
 "rodado_esforcado_prep_agachado": (["CLIP_PIU_RODADO_ESFORCADO"], 0.5, ""),
 "esforco_carga_punhos": (["CLIP_PIU_ESFORCO"], 0.5, "dente rangendo"),
 "empurrao_cd_prep_palmas": (["CLIP_PIU_EMPURRAO_CD"], 0.5, "palmas abertas"),
 "recuo_tropecando_bracos": (["CLIP_PIU_RECUO_TROPECANDO"], 0.5, ""),
 "soco_esforcado_prep_coice": (["CLIP_PIU_SOCO_ESFORCADO"], 0.5, "dente rangendo"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_PIU_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p7_{pose}"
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
    linhas = "\n".join(f'        "p7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.329.0 triplo7 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP7Piu20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA7Alex20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseA7Alex20261227(pose) ?:\n        fatorPoseP7Piu20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.329.0 triplo7 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO6_PIU +\n                        POSES_PRELOAD_HISTORIA_PIU"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO6_PIU +\n                        POSES_PRELOAD_TRIPLO7_PIU +\n                        POSES_PRELOAD_HISTORIA_PIU", 1)
    velho = 'private val VERSAO_JOGO = "0.328.0" /* TRIPLO7_ALEX_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.329.0" /* TRIPLO7_PIU_2026_12_27: '
            '24 poses novas p7_* do Piu Poi Pangua (folhas chroma magenta da opcao C aprovada '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend p_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 364->340/918, Piu 192->216 poses novas); '
            'fatorPoseP7Piu20261227 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos, sorriso largo, taunt aponta, tonto cabeca tras, rolamento bola, cair horizontal, max aura azul grande, virar costas, freada poeira, empurrao palmas abertas, esforco dente rangendo, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.328.0 /* TRIPLO7_ALEX_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 391" in g and 'versionName = "0.328.0"' in g
    GRADLE.write_text(g.replace("versionCode = 391","versionCode = 392").replace('versionName = "0.328.0"','versionName = "0.329.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.329.0/392 trocas",len(trocas))
if __name__ == "__main__": main()
