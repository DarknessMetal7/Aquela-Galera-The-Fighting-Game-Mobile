#!/usr/bin/env python3
"""Remapeia clips: 24 mu6_* Mushi substituem slot blend m2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 281->257/888.
Versao 0.318.0/381 -> 0.319.0/382. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "idle_guarda_judo": (["CLIP_IDLE_MUSHI"], 0.5, ""),
 "bloquear_antebracos": (["CLIP_BLOQUEAR_MUSHI"], 0.5, ""),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_MUSHI"], 0.5, ""),
 "agachar_maos_baixas": (["CLIP_AGACHAR_MUSHI"], 0.5, ""),
 "impacto_guarda_recuo": (["CLIP_IMPACTO_GUARDA_MUSHI"], 0.5, "olhos arregalados"),
 "impacto_guarda_agachado": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], 0.5, "cabeca baixa"),
 "apanhar_barriga_recuo": (["CLIP_APANHAR_MUSHI"], 0.5, "dente rangendo"),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_MUSHI"], 0.5, "costas"),
 "palma_baixa_esticada": (["CLIP_MUSHI_PALMA_BAIXA"], 0.5, ""),
 "palma_aerea_descendo": (["CLIP_MUSHI_PALMA_AEREA"], 0.5, "aereo"),
 "chute_aereo_esticado": (["CLIP_MUSHI_CHUTE_AEREO"], 0.5, ""),
 "dash_tras_passo": (["CLIP_DASH_TRAS_MUSHI"], 0.5, "le avanco"),
 "virar_passo_torcendo": (["CLIP_VIRAR_MUSHI"], 0.5, "costas parciais"),
 "virar_agachado_passo": (["CLIP_VIRAR_AGACHADO_MUSHI"], 0.5, ""),
 "pouso_joelhos_dobrados": (["CLIP_POUSO_MUSHI"], 0.5, "punhos fechados"),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_MUSHI"], 0.5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_MUSHI"], 0.5, ""),
 "sair_guarda_agachado_subindo": (["CLIP_SAIR_GUARDA_AGACHADO_MUSHI"], 0.5, "vizinho sair guarda"),
 "subir_agachar_joelho": (["CLIP_SUBIR_MUSHI"], 0.5, "joelho e mao no chao"),
 "descer_agachar_inclinado": (["CLIP_DESCER_MUSHI"], 0.5, "vizinho subir"),
 "corrida_inicio_passo": (["CLIP_CORRIDA_INICIO_PARADO_MUSHI"], 0.5, "aereo"),
 "freada_derrapagem": (["CLIP_POUSO_CORRIDA_MUSHI"], 0.5, "sem poeira"),
 "avanco_agarrao_prep": (["CLIP_MUSHI_AVANCO_AGARRAO"], 0.5, ""),
 "judo_longe_prep": (["CLIP_MUSHI_JUDO_LONGE"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO6_MUSHI_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu6_{pose}"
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
    linhas = "\n".join(f'        "mu6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.319.0 triplo6 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu6Mushi20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP6Piu20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseP6Piu20261227(pose) ?:\n        fatorPoseMu6Mushi20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.319.0 triplo6 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO5_MUSHI"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO6_MUSHI" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.318.0" /* TRIPLO6_PIU_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.319.0" /* TRIPLO6_MUSHI_2026_12_27: '
            '24 poses novas mu6_* do Mushi Sales Mushimba (folhas chroma magenta da folha E aprovada '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend m2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 281->257/888, Mushi 168->192 poses novas); '
            'fatorPoseMu6Mushi20261227 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas impacto olhos arregalados, dash tras le avanco, virar costas, pouso punhos, subir joelho no chao, corrida inicio aereo, freada sem poeira, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.318.0 /* TRIPLO6_PIU_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 381" in g and 'versionName = "0.318.0"' in g
    GRADLE.write_text(g.replace("versionCode = 381","versionCode = 382").replace('versionName = "0.318.0"','versionName = "0.319.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.319.0/382 trocas",len(trocas))
if __name__ == "__main__": main()
