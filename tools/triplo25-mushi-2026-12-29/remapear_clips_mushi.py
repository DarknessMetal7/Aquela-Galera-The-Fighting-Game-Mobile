#!/usr/bin/env python3
"""Remapeia clips: 24 mu25_* Mushi substituem referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/912. Versao 0.551.0/code614 -> 0.552.0/code615. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ=["CLIP_ENTRADA_MUSHI","CLIP_TAUNT_MUSHI","CLIP_VITORIA_MUSHI","CLIP_DERROTA_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_APANHAR_MUSHI","CLIP_BLOQUEAR_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_IDLE_MUSHI","CLIP_SAIR_GUARDA_MUSHI"]
def _m(clip,frac): return ([clip]+VIZ, frac, "meio ativo sem hit" if frac<=0.5 else "saida ativa sem hit")
MAPA = {
 "palma_judo_meio": _m("CLIP_MUSHI_PALMA_JUDO",0.5),
 "palma_judo_saida": _m("CLIP_MUSHI_PALMA_JUDO",0.75),
 "palma_baixa_meio": _m("CLIP_MUSHI_PALMA_BAIXA",0.5),
 "palma_baixa_saida": _m("CLIP_MUSHI_PALMA_BAIXA",0.75),
 "rasteira_judo_meio": _m("CLIP_MUSHI_RASTEIRA_JUDO",0.5),
 "rasteira_judo_saida": _m("CLIP_MUSHI_RASTEIRA_JUDO",0.75),
 "avanco_agarrao_meio": _m("CLIP_MUSHI_AVANCO_AGARRAO",0.5),
 "avanco_agarrao_saida": _m("CLIP_MUSHI_AVANCO_AGARRAO",0.75),
 "chute_judo_meio": _m("CLIP_MUSHI_CHUTE_JUDO",0.5),
 "chute_judo_saida": _m("CLIP_MUSHI_CHUTE_JUDO",0.75),
 "palma_aerea_subida": _m("CLIP_MUSHI_PALMA_AEREA",0.35),
 "palma_aerea_descida": _m("CLIP_MUSHI_PALMA_AEREA",0.65),
 "apanhar_meio": _m("CLIP_APANHAR_MUSHI",0.5),
 "tonto_meio": _m("CLIP_TONTO_MUSHI",0.5),
 "cair_meio": _m("CLIP_CAIR_MUSHI",0.5),
 "rec_aerea_meio": _m("CLIP_REC_AEREA_MUSHI",0.5),
 "virar_agachado_meio": _m("CLIP_VIRAR_AGACHADO_MUSHI",0.5),
 "pouso_andar_meio": _m("CLIP_POUSO_ANDAR_MUSHI",0.5),
 "pouso_agachado_meio": _m("CLIP_POUSO_AGACHADO_MUSHI",0.5),
 "corrida_inicio_meio": _m("CLIP_CORRIDA_INICIO_MUSHI",0.5),
 "andar_tras_meio": _m("CLIP_ANDAR_TRAS_MUSHI",0.5),
 "impacto_guarda_agachado_meio": _m("CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI",0.5),
 "derrota_meio": _m("CLIP_DERROTA_MUSHI",0.5),
 "esquiva_meio": _m("CLIP_ESQUIVA_MUSHI",0.5),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_MUSHI_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu25_{pose}"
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
                    if "hit" in params or token.startswith(("mu25_","m2_b_")): continue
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
    linhas = "\n".join(f'        "mu25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.552.0 triplo25 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP2520261229(pose) ?:\n        fatorPoseMu2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.552.0 triplo25 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO25_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.551.0" /* TRIPLO25_PIU_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.552.0" /* TRIPLO25_MUSHI_2026_12_29: '
            '24 poses novas mu25_* do Mushi meio/saida/subida/descida de palma/rasteira/agarrao/chute_judo/palma_aerea/apanhar/tonto/cair/rec_aerea/virar_agachado/pouso/corrida_inicio/andar_tras/impacto_agachado/derrota/esquiva (folhas chroma magenta da opcao E + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, camiseta vermelha cargo cinza-escuro tenis azul sem avental/raio azul) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/912, Mushi 576->600 poses novas); '
            'fatorPoseMu2520261229 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, saidas le guarda, cair horizontal, tonto mao na cabeca, esquiva engatinhando, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.551.0 /* TRIPLO25_PIU_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 614" in g and 'versionName = "0.551.0"' in g
    GRADLE.write_text(g.replace("versionCode = 614","versionCode = 615").replace('versionName = "0.551.0"','versionName = "0.552.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.552.0/615 trocas",len(trocas), "blend", kt.count('QuadroAnim("m2_b_'))
if __name__ == "__main__": main()
