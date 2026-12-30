#!/usr/bin/env python3
"""Remapeia clips: 24 s_* Darkness substituem slot blend w_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 438->414/952.
Versao 0.324.0/387 -> 0.325.0/388. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_antebracos_garras": (["CLIP_BLOQUEAR_DARKNESS"], .5, ""),
 "bloquear_agachado_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], .5, ""),
 "agachar_mao_joelho_garras": (["CLIP_AGACHAR_DARKNESS"], .5, ""),
 "impacto_guarda_recua_garras": (["CLIP_IMPACTO_GUARDA_DARKNESS"], .5, ""),
 "impacto_agachado_recua_garras": (["CLIP_IMPACTO_GUARDA_AGACHADO_DARKNESS"], .5, ""),
 "apanhar_tronco_garras": (["CLIP_APANHAR_DARKNESS"], .5, "cabeca tras"),
 "apanhar_aereo_caindo_garras": (["CLIP_APANHAR_AEREO_DARKNESS"], .5, "aereo"),
 "garra_baixa_prep": (["CLIP_GARRA_BAIXA"], .25, "ativa sem hit"),
 "rasteira_perna_garra_chao": (["CLIP_GARRA_RASTEIRA"], .5, "ativa sem hit"),
 "dash_tras_passo_garras": (["CLIP_DASH_TRAS_DARKNESS"], .5, "aereo inclinado"),
 "virar_agachado_olhar_garras": (["CLIP_VIRAR_AGACHADO_DARKNESS"], .5, ""),
 "pouso_joelhos_garras": (["CLIP_POUSO_DARKNESS"], .5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_DARKNESS"], .5, ""),
 "entrar_guarda_passo_garras": (["CLIP_ENTRAR_GUARDA_DARKNESS"], .5, ""),
 "sair_guarda_relaxa_garras": (["CLIP_SAIR_GUARDA_DARKNESS"], .5, "relaxado"),
 "subir_guarda_garras": (["CLIP_SUBIR_DARKNESS"], .5, "le agachar parcial"),
 "descer_agachando_garras": (["CLIP_DESCER_DARKNESS"], .5, ""),
 "pre_pulo_agachado_garras": (["CLIP_PRE_PULO_DARKNESS"], .5, ""),
 "corrida_inicio_lanco_garras": (["CLIP_CORRIDA_INICIO_DARKNESS"], .25, ""),
 "andar_inicio_passo_garras": (["CLIP_ANDAR_INICIO_DARKNESS"], .25, ""),
 "andar_fim_guarda_garras": (["CLIP_ANDAR_FIM_DARKNESS"], .75, ""),
 "teleporte_agachado_garras": (["CLIP_TELEPORTE_SOMBRIO"], .25, "rosto escondido"),
 "rekka1_prep_garra": (["CLIP_GARRA_REKKA1"], .25, "ativa sem hit"),
 "empurrao_cd_prep_garras": (["CLIP_GARRA_EMPURRAO_CD"], .25, "ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_DARKNESS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"s_{pose}"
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
    linhas = "\n".join(f'        "s_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.314.0 triplo8 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseS20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseR20261227(pose) ?:"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseS20261227(pose) ?:\n        fatorPoseR20261227(pose) ?:", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"s_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.314.0 triplo8 Darkness (so guigo; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO8 +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.324.0" /* TRIPLO6_PV_2026_12_27:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.325.0" /* TRIPLO8_DARKNESS_2026_12_27: '
            '24 poses novas s_* do Darkness (folhas chroma verde da opcao D + contato triplo7, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 438->414/952, Darkness 216->240 poses novas); '
            'fatorPoseS20261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos, dash tras aereo, teleporte rosto escondido, '
            'sair guarda relaxado, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.324.0 /* TRIPLO6_PV_2026_12_27:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 387" in g and 'versionName = "0.324.0"' in g
    GRADLE.write_text(g.replace("versionCode = 387","versionCode = 388").replace('versionName = "0.324.0"','versionName = "0.325.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.325.0/388 trocas",len(trocas))
if __name__ == "__main__": main()
