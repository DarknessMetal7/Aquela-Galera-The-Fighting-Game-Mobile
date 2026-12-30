#!/usr/bin/env python3
"""Remapeia clips: 24 so25_* Sombra substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0/672. Versao 0.552.0/code615 -> 0.553.0/code616. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ=["CLIP_ENTRADA_SOMBRA","CLIP_VIRAR_DEFESA_SOMBRA","CLIP_SAIR_GUARDA_PASSO_SOMBRA","CLIP_DERROTA_SOMBRA","CLIP_TAUNT_SOMBRA","CLIP_TONTO_SOMBRA","CLIP_VITORIA_SOMBRA","CLIP_IDLE_SOMBRA","CLIP_APANHAR_SOMBRA","CLIP_ESQUIVA_SOMBRA","CLIP_ROLAMENTO_SOMBRA","CLIP_CAIR_SOMBRA","CLIP_DESCER_SOMBRA","CLIP_SUBIR_SOMBRA","CLIP_POUSO_AGACHADO_SOMBRA","CLIP_ANDAR_INICIO_SOMBRA","CLIP_ANDAR_FIM_SOMBRA","CLIP_ANDAR_TRAS_SOMBRA","CLIP_REC_AEREA_SOMBRA","CLIP_BLOQUEAR_SOMBRA","CLIP_BLOQUEAR_AGACHADO_SOMBRA"]
def _m(clip,frac): return ([clip]+VIZ, frac, "meio ativo sem hit" if frac<=0.5 else "saida ativa sem hit")
MAPA = {
 "garra_frente_meio": _m("CLIP_GARRA_FRENTE_SOMBRA",0.5),
 "garra_frente_saida": _m("CLIP_GARRA_FRENTE_SOMBRA",0.75),
 "garra_baixa_meio": _m("CLIP_GARRA_BAIXA_SOMBRA",0.5),
 "garra_rasteira_meio": _m("CLIP_GARRA_RASTEIRA_SOMBRA",0.5),
 "garra_baixa_saida": _m("CLIP_GARRA_BAIXA_SOMBRA",0.75),
 "garra_rasteira_saida": _m("CLIP_GARRA_RASTEIRA_SOMBRA",0.75),
 "avanco_sombra_meio": _m("CLIP_AVANCO_SOMBRA",0.5),
 "avanco_sombra_saida": _m("CLIP_AVANCO_SOMBRA",0.75),
 "garra_aerea_subida": _m("CLIP_GARRA_AEREA_SOMBRA",0.35),
 "garra_aerea_descida": _m("CLIP_GARRA_AEREA_SOMBRA",0.65),
 "apanhar_meio": _m("CLIP_APANHAR_SOMBRA",0.5),
 "tonto_meio": _m("CLIP_TONTO_SOMBRA",0.5),
 "cair_meio": _m("CLIP_CAIR_SOMBRA",0.5),
 "rec_aerea_meio": _m("CLIP_REC_AEREA_SOMBRA",0.5),
 "virar_agachado_meio": _m("CLIP_VIRAR_AGACHADO_SOMBRA",0.5),
 "pouso_andar_meio": _m("CLIP_POUSO_ANDAR_SOMBRA",0.5),
 "pouso_agachado_meio": _m("CLIP_POUSO_AGACHADO_SOMBRA",0.5),
 "corrida_inicio_meio": _m("CLIP_CORRIDA_INICIO_SOMBRA",0.5),
 "andar_tras_meio": _m("CLIP_ANDAR_TRAS_SOMBRA",0.5),
 "impacto_guarda_agachado_meio": _m("CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA",0.5),
 "derrota_meio": _m("CLIP_DERROTA_SOMBRA",0.5),
 "esquiva_meio": _m("CLIP_ESQUIVA_SOMBRA",0.5),
 "vitoria_meio": _m("CLIP_VITORIA_SOMBRA",0.5),
 "vitoria_saida": _m("CLIP_VITORIA_SOMBRA",0.75),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_SOMBRA_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so25_{pose}"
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
        if not achou:
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("so25_","s2_b_")): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "so25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.553.0 triplo25 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu2520261229(pose) ?:\n        fatorPoseSo2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO24_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.553.0 triplo25 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO23_SOMBRA +\n                        POSES_PRELOAD_TRIPLO24_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO23_SOMBRA +\n                        POSES_PRELOAD_TRIPLO24_SOMBRA +\n                        POSES_PRELOAD_TRIPLO25_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.552.0" /* TRIPLO25_MUSHI_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.553.0" /* TRIPLO25_SOMBRA_2026_12_29: '
            '24 poses novas so25_* do Sombra meio/saida/subida/descida de garra_frente/garra_baixa/garra_rasteira/avanco_sombra/garra_aerea/apanhar/tonto/cair/rec_aerea/virar_agachado/pouso/corrida_inicio/andar_tras/impacto_agachado/derrota/esquiva/vitoria (folhas chroma verde da opcao D olhos vermelhos + contato triplo24, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0/672, Sombra 576->600 poses novas); '
            'fatorPoseSo2520261229 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, saidas le guarda, impacto agachado em pe, esquiva manto grande, cair diagonal, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.552.0 /* TRIPLO25_MUSHI_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 615" in g and 'versionName = "0.552.0"' in g
    GRADLE.write_text(g.replace("versionCode = 615","versionCode = 616").replace('versionName = "0.552.0"','versionName = "0.553.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.553.0/616 trocas",len(trocas), "blend", kt.count('QuadroAnim("s2_b_'))
if __name__ == "__main__": main()
