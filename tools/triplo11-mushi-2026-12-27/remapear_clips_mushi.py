#!/usr/bin/env python3
"""Remapeia clips: 24 mu11_* Mushi substituem slot blend m2_b_* sem hit do clip semantico, ticks/caixas intactos. Blend 209->185/912. Versao 0.397.0/460 -> 0.398.0/461. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "avanco_agarrao_meio": (["CLIP_MUSHI_AVANCO_AGARRAO"], .3, "meio sem hit"),
 "avanco_agarrao_esticada": (["CLIP_MUSHI_AVANCO_AGARRAO"], .6, "esticada sem hit"),
 "avanco_agarrao_saida": (["CLIP_MUSHI_AVANCO_AGARRAO"], .9, "saida sem hit"),
 "judo_longe_meio": (["CLIP_MUSHI_JUDO_LONGE"], .2, "meio sem hit"),
 "judo_longe_esticada": (["CLIP_MUSHI_JUDO_LONGE"], .45, "esticada sem hit"),
 "judo_longe_saida": (["CLIP_MUSHI_JUDO_LONGE"], .75, "saida sem hit"),
 "judo_longe_recuperacao": (["CLIP_MUSHI_JUDO_LONGE"], .95, "recuperacao sem hit"),
 "postura_recuo_meio": (["CLIP_MUSHI_POSTURA_RECUO"], .2, "meio sem hit"),
 "postura_recuo_esticada": (["CLIP_MUSHI_POSTURA_RECUO"], .45, "esticada sem hit"),
 "postura_recuo_saida": (["CLIP_MUSHI_POSTURA_RECUO"], .75, "saida sem hit"),
 "postura_recuo_recuperacao": (["CLIP_MUSHI_POSTURA_RECUO"], .95, "recuperacao sem hit"),
 "palma_judo_meio": (["CLIP_MUSHI_EMPURRAO_CD"], .3, "vizinho empurrao CD, palma_judo sem blend"),
 "palma_judo_esticada": (["CLIP_MUSHI_EMPURRAO_CD"], .6, "vizinho empurrao CD, palma_judo sem blend"),
 "palma_judo_saida": (["CLIP_MUSHI_EMPURRAO_CD"], .9, "vizinho empurrao CD, palma_judo sem blend"),
 "chute_judo_meio": (["CLIP_MUSHI_CHUTE_JUDO"], .4, "meio sem hit"),
 "chute_judo_saida": (["CLIP_MUSHI_CHUTE_JUDO"], .8, "saida sem hit"),
 "palma_aerea_meio": (["CLIP_MUSHI_PALMA_AEREA"], .3, "meio sem hit"),
 "palma_aerea_saida": (["CLIP_MUSHI_PALMA_AEREA"], .85, "saida sem hit"),
 "palma_baixa_meio": (["CLIP_MUSHI_PALMA_BAIXA"], .3, "meio sem hit"),
 "palma_baixa_saida": (["CLIP_MUSHI_PALMA_BAIXA"], .85, "saida sem hit"),
 "contra_ataque_saida": (["CLIP_MUSHI_CONTRA_ATAQUE"], .8, "saida sem hit"),
 "projecao_saida": (["CLIP_MUSHI_PROJECAO"], .8, "saida sem hit"),
 "queda_pesada_saida": (["CLIP_MUSHI_QUEDA_PESADA"], .8, "saida sem hit"),
 "rasteira_judo_saida": (["CLIP_MUSHI_RASTEIRA_JUDO"], .85, "saida sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_MUSHI_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu11_{pose}"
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
    linhas = "\n".join(f'        "mu11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.398.0 triplo11 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1120261227(pose) ?:\n        fatorPoseMu1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.398.0 triplo11 Mushi (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "POSES_PRELOAD_TRIPLO11_PIU +"
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 1, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO11_PIU +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.397.0" /* TRIPLO11_PIU_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.398.0" /* TRIPLO11_MUSHI_2026_12_27: '
            '24 poses novas mu11_* do Mushi nos golpes registrados (folhas chroma magenta da opcao E + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip semantico (palma_judo no vizinho empurrao CD), ticks/caixas '
            'intactos (blend 209->185/912, Mushi 240->264 poses novas); '
            'fatorPoseMu1120261227 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, postura_recuo le empurrao/guarda, chute_judo_meio alto, projecao dedos apontando, rasteira ajoelhado, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.397.0 /* TRIPLO11_PIU_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 460" in g and 'versionName = "0.397.0"' in g
    GRADLE.write_text(g.replace("versionCode = 460","versionCode = 461").replace('versionName = "0.397.0"','versionName = "0.398.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.398.0/461 trocas",len(trocas))
if __name__ == "__main__": main()
