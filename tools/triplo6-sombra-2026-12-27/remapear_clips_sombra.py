#!/usr/bin/env python3
"""Remapeia clips: 24 so6_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 203->179/672.
Versao 0.319.0/382 -> 0.320.0/383. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_agachado_manto": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], .5, "manto escudo sem garras"),
 "impacto_guarda_agachado_recuo": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA"], .5, "le guarda"),
 "virar_agachado_manto": (["CLIP_VIRAR_AGACHADO_SOMBRA"], .5, "manto espiral"),
 "pouso_agachado_manto": (["CLIP_POUSO_AGACHADO_SOMBRA"], .5, ""),
 "entrar_guarda_garras": (["CLIP_ENTRAR_GUARDA_SOMBRA"], .5, ""),
 "sair_guarda_recuo": (["CLIP_SAIR_GUARDA_SOMBRA"], .5, "relaxado"),
 "subir_manto_levantando": (["CLIP_SUBIR_SOMBRA"], .5, "vizinho descer"),
 "descer_manto_agachando": (["CLIP_DESCER_SOMBRA"], .5, "vizinho subir"),
 "dash_frente_manto": (["CLIP_DASH_FRENTE_SOMBRA"], .5, "aereo"),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_SOMBRA"], .5, ""),
 "andar_inicio_passo": (["CLIP_ANDAR_INICIO_SOMBRA"], .5, ""),
 "andar_fim_passo": (["CLIP_ANDAR_FIM_SOMBRA"], .5, "le guarda"),
 "virar_defesa_manto": (["CLIP_VIRAR_DEFESA_SOMBRA"], .5, "costas garras altas"),
 "descer_defesa_agachado": (["CLIP_DESCER_DEFESA_SOMBRA"], .5, ""),
 "subir_defesa_garras": (["CLIP_SUBIR_DEFESA_SOMBRA"], .5, ""),
 "entrar_guarda_agachado": (["CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA"], .5, ""),
 "sair_guarda_agachado": (["CLIP_SAIR_GUARDA_AGACHADO_SOMBRA"], .5, ""),
 "pouso_andar_passo": (["CLIP_POUSO_ANDAR_SOMBRA"], .5, "aereo"),
 "pouso_corrida_passo": (["CLIP_POUSO_CORRIDA_SOMBRA"], .5, "agachado aereo"),
 "corrida_inicio_passada": (["CLIP_CORRIDA_INICIO_SOMBRA"], .5, ""),
 "corrida_inicio_parado": (["CLIP_CORRIDA_INICIO_PARADO_SOMBRA"], .5, ""),
 "sair_guarda_passo_lateral": (["CLIP_SAIR_GUARDA_PASSO_SOMBRA"], .5, ""),
 "virar_corrida_manto": (["CLIP_VIRAR_CORRIDA_SOMBRA"], .5, "manto espiral"),
 "tonto_capuz_caido": (["CLIP_TONTO_SOMBRA"], .5, "rosto parcial"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO6_SOMBRA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so6_{pose}"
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
    linhas = "\n".join(f'        "so6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.320.0 triplo6 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo6Sombra20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu6Mushi20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu6Mushi20261227(pose) ?:\n        fatorPoseSo6Sombra20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.320.0 triplo6 Sombra (so sombra; copia sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO5_SOMBRA +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO6_SOMBRA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.319.0" /* TRIPLO6_MUSHI_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.320.0" /* TRIPLO6_SOMBRA_2026_12_27: '
            '24 poses novas so6_* do Sombra (folhas chroma verde da folha D aprovada '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend s2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 203->179/672, Sombra 168->192 poses novas); '
            'fatorPoseSo6Sombra20261227 1.1818f, preload so sombra, copia sem duplicar; '
            'ressalvas bloquear manto escudo, virar manto espiral, dash/pouso aereo, tonto rosto parcial; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.319.0 /* TRIPLO6_MUSHI_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 382" in g and 'versionName = "0.319.0"' in g
    GRADLE.write_text(g.replace("versionCode = 382","versionCode = 383").replace('versionName = "0.319.0"','versionName = "0.320.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.320.0/383 trocas",len(trocas))
if __name__ == "__main__": main()
