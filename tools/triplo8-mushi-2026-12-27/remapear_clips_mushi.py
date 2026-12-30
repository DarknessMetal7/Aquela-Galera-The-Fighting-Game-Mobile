#!/usr/bin/env python3
"""Remapeia clips: 24 mu8_* Mushi substituem slot blend m2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 233->209/888.
Versao 0.340.0/403 -> 0.341.0/404. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua": (["CLIP_ESQUIVA_MUSHI"], 0.5, ""),
 "tonto_cambaleia": (["CLIP_TONTO_MUSHI"], 0.5, "maos na cabeca"),
 "cair_rolando": (["CLIP_CAIR_MUSHI"], 0.5, "horizontal"),
 "rolamento_saida": (["CLIP_ROLAMENTO_MUSHI"], 0.85, "de quatro"),
 "andar_tras_passo": (["CLIP_ANDAR_TRAS_MUSHI"], 0.5, ""),
 "taunt_provoca": (["CLIP_TAUNT_MUSHI"], 0.5, "aponta dedo"),
 "max_explosao": (["CLIP_MAX_MUSHI"], 0.5, "chamas vermelhas nos pes"),
 "vitoria_bracos": (["CLIP_VITORIA_MUSHI"], 0.5, "boca aberta"),
 "rasteira_saida": (["CLIP_MUSHI_RASTEIRA_JUDO"], 0.85, ""),
 "chute_aereo_saida": (["CLIP_MUSHI_CHUTE_AEREO"], 0.85, "pouso agachado"),
 "empurrao_saida": (["CLIP_MUSHI_EMPURRAO_CD"], 0.85, ""),
 "projecao_saida": (["CLIP_MUSHI_PROJECAO"], 0.85, "guarda fechada"),
 "contra_saida": (["CLIP_MUSHI_CONTRA_ATAQUE"], 0.85, ""),
 "queda_saida": (["CLIP_MUSHI_QUEDA_PESADA"], 0.85, "mao no chao"),
 "levantar_giro": (["CLIP_LEVANTAR_MUSHI"], 0.5, "joelho no chao"),
 "avanco_agarrao_saida": (["CLIP_MUSHI_AVANCO_AGARRAO"], 0.85, ""),
 "postura_recuo_passo": (["CLIP_MUSHI_POSTURA_RECUO"], 0.5, ""),
 "rec_aerea_queda": (["CLIP_REC_AEREA_MUSHI"], 0.5, "horizontal"),
 "derrota_deitado": (["CLIP_DERROTA_MUSHI"], 0.85, "deitado horizontal"),
 "judo_longe_saida": (["CLIP_MUSHI_JUDO_LONGE"], 0.85, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_MUSHI"], 0.5, "rosto parcial"),
 "bloquear_firme": (["CLIP_BLOQUEAR_MUSHI"], 0.5, ""),
 "agachar_guarda": (["CLIP_AGACHAR_MUSHI"], 0.5, ""),
 "palma_saida": (["CLIP_MUSHI_PALMA_JUDO"], 0.85, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_MUSHI_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu8_{pose}"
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
    linhas = "\n".join(f'        "mu8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.341.0 triplo8 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu8Mushi20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP8Piu20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseP8Piu20261227(pose) ?:\n        fatorPoseMu8Mushi20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.341.0 triplo8 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO7_MUSHI +\n                        POSES_PRELOAD_TRIPLO8_MUSHI +\n                        POSES_PRELOAD_HISTORIA_MUSHI", 1)
    velho = 'private val VERSAO_JOGO = "0.340.0" /* TRIPLO8_PIU_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.341.0" /* TRIPLO8_MUSHI_2026_12_27: '
            '24 poses novas mu8_* do Mushi Sales Mushimba (folhas chroma magenta da folha E aprovada '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend m2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 233->209/888, Mushi 216->240 poses novas); '
            'fatorPoseMu8Mushi20261227 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta dedo, vitoria boca aberta, max chamas vermelhas nos pes, cair/rec/derrota horizontais, impacto rosto parcial, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.340.0 /* TRIPLO8_PIU_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 403" in g and 'versionName = "0.340.0"' in g
    GRADLE.write_text(g.replace("versionCode = 403","versionCode = 404").replace('versionName = "0.340.0"','versionName = "0.341.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.341.0/404 trocas",len(trocas))
if __name__ == "__main__": main()
