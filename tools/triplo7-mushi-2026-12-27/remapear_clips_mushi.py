#!/usr/bin/env python3
"""Remapeia clips: 24 mu7_* Mushi substituem slot blend m2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 257->233/888.
Versao 0.329.0/392 -> 0.330.0/393. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_saudacao_judo": (["CLIP_ENTRADA_MUSHI"], 0.5, ""),
 "taunt_chamando_mao": (["CLIP_TAUNT_MUSHI"], 0.5, "aponta dedo"),
 "vitoria_punho_alto": (["CLIP_VITORIA_MUSHI"], 0.5, ""),
 "tonto_balanco": (["CLIP_TONTO_MUSHI"], 0.5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_MUSHI"], 0.5, "rosto escondido"),
 "andar_passo_guarda": (["CLIP_ANDAR_MUSHI"], 0.5, ""),
 "andar_tras_guarda": (["CLIP_ANDAR_TRAS_MUSHI"], 0.5, ""),
 "correr_inclinado": (["CLIP_CORRER_MUSHI"], 0.5, "aereo"),
 "pular_subindo": (["CLIP_PULAR_MUSHI"], 0.5, "joelhos dobrados"),
 "rolamento_ombro": (["CLIP_ROLAMENTO_MUSHI"], 0.5, "bola rosto parcial"),
 "esquiva_saida": (["CLIP_ESQUIVA_MUSHI"], 0.5, ""),
 "cair_costas": (["CLIP_CAIR_MUSHI"], 0.5, "horizontal"),
 "levantar_apoio": (["CLIP_LEVANTAR_MUSHI"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_MUSHI"], 0.5, "horizontal"),
 "max_carga": (["CLIP_MAX_MUSHI"], 0.5, "chamas vermelhas nos pes"),
 "dash_frente_baixo": (["CLIP_DASH_FRENTE_MUSHI", "CLIP_CORRER_MUSHI"], 0.5, "slot clip correr"),
 "virar_passo": (["CLIP_VIRAR_MUSHI", "CLIP_ANDAR_MUSHI"], 0.5, "costas parciais slot clip andar"),
 "freada_derrapagem": (["CLIP_FREDA_MUSHI", "CLIP_POUSO_CORRIDA_MUSHI"], 0.5, "poeira slot clip pouso corrida"),
 "rasteira_judo_prep": (["CLIP_MUSHI_RASTEIRA_JUDO"], 0.5, ""),
 "chute_judo_prep": (["CLIP_MUSHI_CHUTE_JUDO"], 0.5, ""),
 "projecao_prep": (["CLIP_MUSHI_PROJECAO"], 0.5, "de costas"),
 "empurrao_cd_prep": (["CLIP_MUSHI_EMPURRAO_CD"], 0.5, "palmas abertas"),
 "contra_ataque_prep": (["CLIP_MUSHI_CONTRA_ATAQUE"], 0.5, ""),
 "queda_pesada_prep": (["CLIP_MUSHI_QUEDA_PESADA"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_MUSHI_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu7_{pose}"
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
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "mu7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.330.0 triplo7 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu7Mushi20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP7Piu20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseP7Piu20261227(pose) ?:\n        fatorPoseMu7Mushi20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.330.0 triplo7 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO6_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO6_MUSHI +\n                        POSES_PRELOAD_TRIPLO7_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI", 1)
    velho = 'private val VERSAO_JOGO = "0.329.0" /* TRIPLO7_PIU_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.330.0" /* TRIPLO7_MUSHI_2026_12_27: '
            '24 poses novas mu7_* do Mushi Sales Mushimba (folhas chroma magenta da folha E aprovada '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend m2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 257->233/888, Mushi 192->216 poses novas); '
            'fatorPoseMu7Mushi20261227 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta dedo, derrota rosto escondido, rolamento bola, cair/rec horizontal, max chamas vermelhas nos pes, virar costas parciais, freada poeira, projecao de costas, empurrao palmas abertas, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.329.0 /* TRIPLO7_PIU_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 392" in g and 'versionName = "0.329.0"' in g
    GRADLE.write_text(g.replace("versionCode = 392","versionCode = 393").replace('versionName = "0.329.0"','versionName = "0.330.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.330.0/393 trocas",len(trocas))
if __name__ == "__main__": main()
