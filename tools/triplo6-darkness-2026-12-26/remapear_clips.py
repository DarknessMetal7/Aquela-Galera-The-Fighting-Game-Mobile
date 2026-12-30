#!/usr/bin/env python3
"""Remapeia clips: 24 q_* Darkness substituem slot blend w_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 486->462/952.
Versao 0.302.0/365 -> 0.303.0/366. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_garras_cruzadas": (["CLIP_BLOQUEAR_DARKNESS"], .5, "rosto escondido"),
 "bloquear_agachado_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], .5, ""),
 "agachar_descendo_garra_chao": (["CLIP_AGACHAR_DARKNESS"], .6, "mao no chao"),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_DARKNESS"], .5, "rosto escondido"),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"], .5, ""),
 "apanhar_cabeca_tras": (["CLIP_APANHAR_DARKNESS"], .5, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_DARKNESS"], .5, "aereo"),
 "esquiva_deslize_baixo": (["CLIP_ESQUIVA_DARKNESS"], .5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_DARKNESS"], .5, "cabeca pra baixo"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_DARKNESS"], .5, "aereo inclinado"),
 "pouso_agachado_garra_chao": (["CLIP_POUSO_AGACHADO_DARKNESS"], .5, ""),
 "pouso_joelhos_dobrados": (["CLIP_POUSO_DARKNESS"], .5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_DARKNESS"], .5, ""),
 "sair_guarda_relaxa": (["CLIP_SAIR_GUARDA_DARKNESS"], .5, ""),
 "entrar_guarda_agachado": (["CLIP_ENTRAR_GUARDA_AGACHADO_DARKNESS"], .5, ""),
 "sair_guarda_agachado_sobe": (["CLIP_SAIR_GUARDA_AGACHADO_DARKNESS"], .5, ""),
 "subir_agachado_pe": (["CLIP_SUBIR_DARKNESS"], .5, ""),
 "descer_pe_agachado": (["CLIP_DESCER_DARKNESS"], .5, "cabeca baixa"),
 "pre_pulo_enrolado": (["CLIP_PRE_PULO_DARKNESS"], .5, "cabelo no rosto"),
 "idle_respira_garras": (["CLIP_IDLE_DARKNESS"], .5, ""),
 "garra_baixa_prep": (["CLIP_GARRA_BAIXA"], .25, "ativa sem hit"),
 "rasteira_garra_chao": (["CLIP_GARRA_RASTEIRA"], .5, "perna esticada; ativa sem hit"),
 "garra_recuo_passo": (["CLIP_GARRA_RECUO"], .5, "ativa sem hit"),
 "especial_prep_garras": (["CLIP_GARRA_ESPECIAL_DARKNESS"], .25, "ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO6_DARKNESS_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"q_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "q_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.303.0 triplo6 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseQ20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv5Pv20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPosePv5Pv20261226(pose) ?:\n        fatorPoseQ20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"q_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.303.0 triplo6 Darkness (so guigo; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO5 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO6 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.302.0" /* TRIPLO4_PV_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.303.0" /* TRIPLO6_DARKNESS_2026_12_26: '
            '24 poses novas q_* do Darkness (folhas chroma verde da opcao D + contato triplo5, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 486->462/952, Darkness 168->192 poses novas); '
            'fatorPoseQ20261226 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bloquear/impacto rosto escondido, agachar mao no chao, rec_aerea cabeca '
            'pra baixo, dash_tras aereo, pre_pulo cabelo no rosto, rasteira perna esticada, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.302.0 /* TRIPLO4_PV_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 365" in g and 'versionName = "0.302.0"' in g
    GRADLE.write_text(g.replace("versionCode = 365","versionCode = 366").replace('versionName = "0.302.0"','versionName = "0.303.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.303.0/366 trocas",len(trocas))
if __name__ == "__main__": main()
