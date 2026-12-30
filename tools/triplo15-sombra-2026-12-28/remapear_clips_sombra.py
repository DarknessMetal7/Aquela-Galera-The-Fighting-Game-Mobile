#!/usr/bin/env python3
"""Remapeia clips: 24 so15_* Sombra substituem slot blend s2_b_* sem hit
 dos clips proprios/vizinhos declarados
do clip do golpe, ticks/caixas intactos. Blend 33->9/672.
Versao 0.442.0/code505 -> 0.443.0/code506. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_DERROTA_SOMBRA"], 0.15, "sem hit; tonto esgotado, vizinho derrota declarado"),
 "tonto_volta": (["CLIP_DERROTA_SOMBRA"], 0.9, "sem hit; vizinho derrota declarado"),
 "esquiva_prep": (["CLIP_ESQUIVA_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "esquiva_volta": (["CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit; esquiva esgotado, vizinho rolamento declarado"),
 "cair_prep": (["CLIP_CAIR_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "cair_volta": (["CLIP_CAIR_SOMBRA"], 0.9, "sem hit; clip proprio"),
 "vitoria_prep": (["CLIP_LEVANTAR_SOMBRA"], 0.15, "sem hit; vitoria esgotado, vizinho levantar declarado"),
 "vitoria_volta": (["CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit; vizinho rolamento declarado, braco estendido"),
 "rolamento_prep": (["CLIP_ROLAMENTO_SOMBRA"], 0.15, "sem hit; clip proprio, engatinhando sem bola"),
 "rolamento_volta": (["CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit; clip proprio"),
 "levantar_prep": (["CLIP_LEVANTAR_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "levantar_volta": (["CLIP_LEVANTAR_SOMBRA"], 0.9, "sem hit; clip proprio"),
 "max_prep": (["CLIP_REC_AEREA_SOMBRA"], 0.15, "sem hit; max esgotado, vizinho rec aerea declarado, aura roxa grande"),
 "max_volta": (["CLIP_SAIR_GUARDA_AGACHADO_SOMBRA"], 0.9, "sem hit; vizinho sair guarda declarado, aura nos pes"),
 "andar_prep": (["CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "sem hit; andar esgotado, vizinho pouso andar declarado"),
 "andar_volta": (["CLIP_POUSO_ANDAR_SOMBRA"], 0.9, "sem hit; vizinho pouso andar declarado"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_SOMBRA"], 0.9, "sem hit; clip proprio"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_SOMBRA"], 0.9, "sem hit; clip proprio"),
 "derrota_prep": (["CLIP_DERROTA_SOMBRA"], 0.15, "sem hit; clip proprio"),
 "derrota_volta": (["CLIP_CAIR_SOMBRA"], 0.9, "sem hit; derrota esgotado, vizinho cair declarado"),
 "bloquear_prep": (["CLIP_DESCER_DEFESA_SOMBRA"], 0.15, "sem hit; bloquear esgotado, vizinho descer defesa declarado, maos altas"),
 "bloquear_volta": (["CLIP_SUBIR_DEFESA_SOMBRA"], 0.9, "sem hit; vizinho subir defesa declarado"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so15_{pose}"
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
    linhas = "\n".join(f'        "so15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.443.0 triplo15 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1520261228(pose) ?:\n        fatorPoseSo1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.443.0 triplo15 Sombra (so sombra; copia de estilos sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO14_SOMBRA +\n                        POSES_PRELOAD_TRIPLO15_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.442.0" /* TRIPLO15_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.443.0" /* TRIPLO15_SOMBRA_2026_12_28: '
            '24 poses novas so15_* do Sombra preparacao/volta de reacao/movimentacao (folhas chroma verde da opcao D + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            'cada uma substituindo slot blend s2_b_* sem hit dos clips proprios/vizinhos declarados, ticks/caixas intactos (blend 33->9/672, Sombra 336->360 poses novas); '
            'fatorPoseSo1520261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, franja verde leve algumas bordas, max aura roxa grande, esquiva_prep le agachar/dash, vitoria_volta braco estendido, rolamento_prep engatinhando sem bola, bloquear_prep maos altas, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.442.0 /* TRIPLO15_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 505" in g and 'versionName = "0.442.0"' in g
    GRADLE.write_text(g.replace("versionCode = 505","versionCode = 506").replace('versionName = "0.442.0"','versionName = "0.443.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.443.0/506 trocas",len(trocas))
if __name__ == "__main__": main()
