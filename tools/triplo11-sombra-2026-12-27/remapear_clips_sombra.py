#!/usr/bin/env python3
"""Remapeia clips: 24 so11_* Sombra substituem slot blend s2_b_* sem hit do clip proprio, ticks/caixas intactos. Blend 129->105/672. Versao 0.398.0/461 -> 0.399.0/462. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "vitoria_meio": (["CLIP_VITORIA_SOMBRA"], 0.3, "sem hit"),
 "vitoria_saida": (["CLIP_VITORIA_SOMBRA"], 0.6, "sem hit"),
 "vitoria_recuperacao": (["CLIP_VITORIA_SOMBRA"], 0.9, "sem hit"),
 "entrada_meio": (["CLIP_ENTRADA_SOMBRA"], 0.35, "sem hit"),
 "entrada_saida": (["CLIP_ENTRADA_SOMBRA"], 0.8, "sem hit"),
 "taunt_meio": (["CLIP_TAUNT_SOMBRA"], 0.35, "sem hit"),
 "taunt_saida": (["CLIP_TAUNT_SOMBRA"], 0.85, "sem hit"),
 "max_meio": (["CLIP_MAX_SOMBRA"], 0.35, "sem hit"),
 "max_saida": (["CLIP_MAX_SOMBRA"], 0.85, "sem hit"),
 "cair_meio": (["CLIP_CAIR_SOMBRA"], 0.3, "sem hit"),
 "cair_saida": (["CLIP_CAIR_SOMBRA"], 0.6, "sem hit"),
 "cair_recuperacao": (["CLIP_CAIR_SOMBRA"], 0.9, "sem hit"),
 "levantar_meio": (["CLIP_LEVANTAR_SOMBRA"], 0.3, "sem hit"),
 "levantar_saida": (["CLIP_LEVANTAR_SOMBRA"], 0.6, "sem hit"),
 "levantar_recuperacao": (["CLIP_LEVANTAR_SOMBRA"], 0.9, "sem hit"),
 "rolamento_meio": (["CLIP_ROLAMENTO_SOMBRA"], 0.3, "sem hit"),
 "rolamento_saida": (["CLIP_ROLAMENTO_SOMBRA"], 0.6, "sem hit"),
 "rolamento_recuperacao": (["CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit"),
 "esquiva_meio": (["CLIP_ESQUIVA_SOMBRA"], 0.3, "sem hit"),
 "esquiva_saida": (["CLIP_ESQUIVA_SOMBRA"], 0.6, "sem hit"),
 "esquiva_recuperacao": (["CLIP_ESQUIVA_SOMBRA"], 0.9, "sem hit"),
 "derrota_meio": (["CLIP_DERROTA_SOMBRA"], 0.4, "sem hit"),
 "derrota_saida": (["CLIP_DERROTA_SOMBRA"], 0.85, "sem hit"),
 "rec_aerea_saida": (["CLIP_REC_AEREA_SOMBRA"], 0.8, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_SOMBRA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so11_{pose}"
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
    linhas = "\n".join(f'        "so11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.399.0 triplo11 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1120261227(pose) ?:\n        fatorPoseSo1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.399.0 triplo11 Sombra (so sombra)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    # preload no ramo sombra (defeito irmaos: triplo11 Piu/Mushi
    # estavam no ramo alex; corrigido aqui, cada um no seu ramo)
    ramo_alex = ("                        POSES_PRELOAD_TRIPLO11_ALEX +\n"
                 "                        POSES_PRELOAD_TRIPLO11_PIU +\n"
                 "                        POSES_PRELOAD_TRIPLO11_MUSHI +\n"
                 "                        POSES_PRELOAD_HISTORIA_ALEX")
    assert kt.count(ramo_alex) == 1
    kt = kt.replace(ramo_alex,
                    "                        POSES_PRELOAD_TRIPLO11_ALEX +\n"
                    "                        POSES_PRELOAD_HISTORIA_ALEX", 1)
    for hist, lista11 in (("POSES_PRELOAD_HISTORIA_PIU",
                           "POSES_PRELOAD_TRIPLO11_PIU"),
                          ("POSES_PRELOAD_HISTORIA_MUSHI",
                           "POSES_PRELOAD_TRIPLO11_MUSHI")):
        ancora_h = "                        " + hist
        assert kt.count(ancora_h) == 1, hist
        kt = kt.replace(ancora_h,
                        "                        " + lista11 + " +\n" + ancora_h, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO3_SOMBRA\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO11_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.398.0" /* TRIPLO11_MUSHI_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.399.0" /* TRIPLO11_SOMBRA_2026_12_27: '
            '24 poses novas so11_* do Sombra nos clips proprios registrados (folhas chroma verde da opcao D + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend s2_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 129->105/672, Sombra 240->264 poses novas); '
            'fatorPoseSo1120261227 1.1818f, preload so sombra; '
            'ressalvas bracos definidos alguns, max aura grande, rolamento bola so olho, derrota horizontal, '
            'entrada_saida/esquiva_recuperacao le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.398.0 /* TRIPLO11_MUSHI_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 461" in g and 'versionName = "0.398.0"' in g
    GRADLE.write_text(g.replace("versionCode = 461","versionCode = 462").replace('versionName = "0.398.0"','versionName = "0.399.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.399.0/462 trocas",len(trocas))
if __name__ == "__main__": main()
