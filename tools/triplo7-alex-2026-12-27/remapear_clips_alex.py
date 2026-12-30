#!/usr/bin/env python3
"""Remapeia clips: 24 a7_* Alex substituem slot blend a_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 413->389/918.
Versao 0.327.0/390 -> 0.328.0/391. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_ajusta_bandana": (["CLIP_ENTRADA_ALEX"], 0.5, ""),
 "taunt_chamando_aponta": (["CLIP_TAUNT_ALEX"], 0.5, "aponta dedo"),
 "vitoria_chifres_rock": (["CLIP_VITORIA_ALEX"], 0.5, ""),
 "tonto_balanco_tras": (["CLIP_TONTO_ALEX"], 0.5, "le queda tras"),
 "derrota_joelhos_cabeca": (["CLIP_DERROTA_ALEX"], 0.5, ""),
 "andar_passo_guarda": (["CLIP_ANDAR_ALEX"], 0.5, ""),
 "andar_tras_guarda_passo": (["CLIP_ANDAR_TRAS_ALEX"], 0.5, ""),
 "correr_inclinado_frente": (["CLIP_CORRER_ALEX"], 0.5, "aereo"),
 "pular_subindo_guarda": (["CLIP_PULAR_ALEX"], 0.5, ""),
 "rolamento_ombro_bola": (["CLIP_ROLAMENTO_ALEX"], 0.5, "bola"),
 "esquiva_saida_bracos": (["CLIP_ESQUIVA_ALEX"], 0.5, ""),
 "cair_costas_arqueado": (["CLIP_CAIR_ALEX"], 0.5, "horizontal"),
 "levantar_apoio_mao": (["CLIP_LEVANTAR_ALEX"], 0.5, ""),
 "rec_aerea_torcendo_giro": (["CLIP_REC_AEREA_ALEX"], 0.5, ""),
 "max_carga_azul": (["CLIP_MAX_ALEX"], 0.5, "aura azul grande"),
 "dash_frente_lanco_baixo": (["CLIP_DASH_FRENTE_ALEX"], 0.5, ""),
 "virar_passo_costas_olhar": (["CLIP_VIRAR_ALEX"], 0.5, "costas"),
 "freada_derrapagem_tras": (["CLIP_FREDA_ALEX"], 0.5, "le queda sentado sem poeira"),
 "rasteira_prep_mao_chao": (["CLIP_ALEX_RASTEIRA"], 0.5, ""),
 "avanco_rapido_prep_lanco": (["CLIP_ALEX_AVANCO_RAPIDO"], 0.5, ""),
 "sumico_curto_prep_agachado": (["CLIP_ALEX_SUMICO_CURTO"], 0.5, ""),
 "sumico_costas_prep_cruzado": (["CLIP_ALEX_SUMICO_COSTAS"], 0.5, "bracos cruzados"),
 "empurrao_cd_prep_palmas": (["CLIP_ALEX_EMPURRAO_CD"], 0.5, "palmas abertas"),
 "avanco_baixo_prep_lanco": (["CLIP_ALEX_AVANCO_BAIXO"], 0.5, "mao aberta"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_ALEX_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a7_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.328.0 triplo7 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA7Alex20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN7Nuscas20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseN7Nuscas20261227(pose) ?:\n        fatorPoseA7Alex20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.328.0 triplo7 Alex (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO6_ALEX +\n                        POSES_PRELOAD_HISTORIA_ALEX"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO6_ALEX +\n                        POSES_PRELOAD_TRIPLO7_ALEX +\n                        POSES_PRELOAD_HISTORIA_ALEX", 1)
    velho = 'private val VERSAO_JOGO = "0.327.0" /* TRIPLO7_NUSCAS_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.328.0" /* TRIPLO7_ALEX_2026_12_27: '
            '24 poses novas a7_* do Alex Freire (folhas chroma magenta da folha D aprovada '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend a_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 413->389/918, Alex 192->216 poses novas); '
            'fatorPoseA7Alex20261227 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos, sorriso largo, taunt aponta, tonto le queda tras, rolamento bola, cair horizontal, max aura azul grande, virar costas, freada le queda sentado, empurrao palmas abertas, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.327.0 /* TRIPLO7_NUSCAS_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 390" in g and 'versionName = "0.327.0"' in g
    GRADLE.write_text(g.replace("versionCode = 390","versionCode = 391").replace('versionName = "0.327.0"','versionName = "0.328.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.328.0/391 trocas",len(trocas))
if __name__ == "__main__": main()
