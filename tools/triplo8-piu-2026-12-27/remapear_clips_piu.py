#!/usr/bin/env python3
"""Remapeia clips: 24 p8_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 340->316/918.
Versao 0.339.0/402 -> 0.340.0/403. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua_chao": (["CLIP_ESQUIVA_PIU"], 0.5, ""),
 "tonto_maos_cabeca": (["CLIP_TONTO_PIU"], 0.5, "maos na cabeca"),
 "cair_rolando_lado": (["CLIP_CAIR_PIU"], 0.5, "horizontal"),
 "rolamento_saida_joelho": (["CLIP_ROLAMENTO_PIU"], 0.5, ""),
 "andar_tras_passo_longo": (["CLIP_ANDAR_TRAS_PIU"], 0.5, "aereo leve"),
 "taunt_ritmo_aceno": (["CLIP_TAUNT_PIU"], 0.5, "aponta dedo"),
 "max_aura_subindo": (["CLIP_MAX_PIU"], 0.5, "aura azul grande"),
 "vitoria_punho_alto": (["CLIP_VITORIA_PIU"], 0.5, "olhos fechados"),
 "chute_rodado_saida": (["CLIP_PIU_CHUTE_RODADO"], 0.5, "le corrida"),
 "rasteira_saida": (["CLIP_PIU_RASTEIRA"], 0.5, ""),
 "chute_aereo_saida": (["CLIP_PIU_CHUTE_AEREO"], 0.5, ""),
 "empurrao_cd_saida": (["CLIP_PIU_EMPURRAO_CD"], 0.5, ""),
 "rodado_curto_saida": (["CLIP_PIU_RODADO_CURTO"], 0.5, ""),
 "rodado_forte_prep": (["CLIP_PIU_RODADO_FORTE"], 0.5, ""),
 "beat_final_prep": (["CLIP_PIU_BEAT_FINAL"], 0.5, "le guarda quicando"),
 "levantar_joelho_guarda": (["CLIP_LEVANTAR_PIU"], 0.5, ""),
 "rodado_esforcado_saida": (["CLIP_PIU_RODADO_ESFORCADO"], 0.5, "dente rangendo"),
 "recuo_tropecando_saida": (["CLIP_PIU_RECUO_TROPECANDO"], 0.5, "le apanhar"),
 "rec_aerea_abrindo": (["CLIP_REC_AEREA_PIU"], 0.5, ""),
 "derrota_caido_lado": (["CLIP_DERROTA_PIU"], 0.5, "deitado horizontal"),
 "soco_aereo_saida": (["CLIP_PIU_SOCO_AEREO"], 0.5, ""),
 "impacto_guarda_recuo": (["CLIP_IMPACTO_GUARDA_PIU"], 0.5, "rosto escondido"),
 "bloquear_passo_tras": (["CLIP_BLOQUEAR_PIU"], 0.5, "bracos altos"),
 "agachar_guarda_baixa": (["CLIP_AGACHAR_PIU"], 0.5, "rosto escondido"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_PIU_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p8_{pose}"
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
    linhas = "\n".join(f'        "p8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.340.0 triplo8 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP8Piu20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv8Pv20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPosePv8Pv20261227(pose) ?:\n        fatorPoseP8Piu20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.340.0 triplo8 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7_PIU +\n                        POSES_PRELOAD_HISTORIA_PIU"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO7_PIU +\n                        POSES_PRELOAD_TRIPLO8_PIU +\n                        POSES_PRELOAD_HISTORIA_PIU", 1)
    velho = 'private val VERSAO_JOGO = "0.339.0" /* TRIPLO8_ALEX_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.340.0" /* TRIPLO8_PIU_2026_12_27: '
            '24 poses novas p8_* do Piu Poi Pangua (folhas chroma magenta da opcao C aprovada '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend p_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 340->316/918, Piu 216->240 poses novas); '
            'fatorPoseP8Piu20261227 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta, vitoria olhos fechados, max aura azul grande, chute rodado saida le corrida, beat le guarda quicando, recuo le apanhar, derrota deitado, impacto/agachar rosto escondido, bloquear bracos altos, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.339.0 /* TRIPLO8_ALEX_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 402" in g and 'versionName = "0.339.0"' in g
    GRADLE.write_text(g.replace("versionCode = 402","versionCode = 403").replace('versionName = "0.339.0"','versionName = "0.340.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.340.0/403 trocas",len(trocas))
if __name__ == "__main__": main()
