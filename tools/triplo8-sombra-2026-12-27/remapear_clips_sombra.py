#!/usr/bin/env python3
"""Remapeia clips: 24 so8_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 155->131/672.
Versao 0.341.0/404 -> 0.342.0/405. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_manto_saida": (["CLIP_ESQUIVA_SOMBRA"], .7, "manto espiral"),
 "taunt_garras_cruzadas": (["CLIP_TAUNT_SOMBRA"], .5, "garras cruzadas"),
 "vitoria_manto_aberto": (["CLIP_VITORIA_SOMBRA"], .5, "manto aberto"),
 "max_trevas_saida": (["CLIP_MAX_SOMBRA"], .8, "aura roxa pes"),
 "entrada_manto_erguendo": (["CLIP_ENTRADA_SOMBRA"], .5, "sombra chao"),
 "andar_manto_arrastando": (["CLIP_ANDAR_SOMBRA"], .5, ""),
 "correr_manto_baixo": (["CLIP_CORRER_SOMBRA"], .5, "baixo"),
 "pular_descendo_manto": (["CLIP_PULAR_SOMBRA"], .7, "descendo"),
 "apanhar_giro_manto": (["CLIP_APANHAR_SOMBRA"], .5, "giro"),
 "apanhar_aereo_costas": (["CLIP_APANHAR_AEREO_SOMBRA"], .5, "costas"),
 "bloquear_garras_cruzadas": (["CLIP_BLOQUEAR_SOMBRA"], .5, "garras cruzadas"),
 "bloquear_agachado_manto": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], .5, "baixo"),
 "cair_rolando_manto": (["CLIP_CAIR_SOMBRA"], .5, "rolando"),
 "levantar_garras_chao": (["CLIP_LEVANTAR_SOMBRA"], .5, "garra chao"),
 "rolamento_saida_manto": (["CLIP_ROLAMENTO_SOMBRA"], .8, "saida"),
 "rec_aerea_manto_aberto": (["CLIP_REC_AEREA_SOMBRA"], .5, "manto espiral"),
 "virar_defesa_manto": (["CLIP_VIRAR_DEFESA_SOMBRA"], .5, "passo"),
 "freada_manto_chao": (["CLIP_FREDA_SOMBRA"], .5, "deslize baixo"),
 "pouso_corrida_manto": (["CLIP_POUSO_CORRIDA_SOMBRA"], .5, ""),
 "pouso_agachado_manto": (["CLIP_POUSO_AGACHADO_SOMBRA"], .5, "garra chao"),
 "impacto_guarda_manto": (["CLIP_IMPACTO_GUARDA_SOMBRA"], .5, "recuo"),
 "derrota_manto_chao": (["CLIP_DERROTA_SOMBRA"], .8, "horizontal chao"),
 "sair_guarda_passo_manto": (["CLIP_SAIR_GUARDA_SOMBRA"], .5, "passo"),
 "entrar_guarda_agachado_manto": (["CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA"], .5, "baixo"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_SOMBRA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so8_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("s2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "so8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.342.0 triplo8 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo8Sombra20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu8Mushi20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu8Mushi20261227(pose) ?:\n        fatorPoseSo8Sombra20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.342.0 triplo8 Sombra (so sombra; copia sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7_SOMBRA +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO8_SOMBRA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.341.0" /* TRIPLO8_MUSHI_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.342.0" /* TRIPLO8_SOMBRA_2026_12_27: '
            '24 poses novas so8_* do Sombra (folhas chroma verde da folha D aprovada '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend s2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 155->131/672, Sombra 216->240 poses novas); '
            'fatorPoseSo8Sombra20261227 1.1818f, preload so sombra, copia sem duplicar; '
            'ressalvas bracos definidos, max aura roxa pes, freada deslize baixo, '
            'derrota horizontal chao, sombra no chao; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.341.0 /* TRIPLO8_MUSHI_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 404" in g and 'versionName = "0.341.0"' in g
    GRADLE.write_text(g.replace("versionCode = 404","versionCode = 405").replace('versionName = "0.341.0"','versionName = "0.342.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.342.0/405 trocas",len(trocas))
if __name__ == "__main__": main()
