#!/usr/bin/env python3
"""Remapeia clips: 24 so14_* Sombra substituem slot blend s2_b_* sem hit
dos clips proprios (golpe do Sombra e copia dos estilos, sem clip
proprio de golpe; vizinhos declarados), ticks/caixas intactos.
Blend 57->33/672. Versao 0.431.0/494 -> 0.432.0/495. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "garra_prep": (["CLIP_TAUNT_SOMBRA","CLIP_ENTRADA_SOMBRA"], 0.15, "sem hit; golpe copia estilo, vizinho taunt declarado"),
 "garra_volta": (["CLIP_TAUNT_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "garra_baixa_prep": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA","CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "garra_baixa_volta": (["CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_AGACHADO_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "chute_prep": (["CLIP_VITORIA_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "chute_volta": (["CLIP_VITORIA_SOMBRA","CLIP_ENTRADA_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "rasteira_prep": (["CLIP_CAIR_SOMBRA","CLIP_LEVANTAR_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "rasteira_volta": (["CLIP_LEVANTAR_SOMBRA","CLIP_CAIR_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "agarrao_prep": (["CLIP_ENTRADA_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "agarrao_volta": (["CLIP_ENTRADA_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "teleporte_prep": (["CLIP_ESQUIVA_SOMBRA","CLIP_ROLAMENTO_SOMBRA"], 0.15, "sem hit; vizinho declarado, fumaca roxa"),
 "teleporte_volta": (["CLIP_ESQUIVA_SOMBRA","CLIP_REC_AEREA_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "especial_prep": (["CLIP_MAX_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.15, "sem hit; vizinho declarado, energia roxa grande"),
 "especial_volta": (["CLIP_MAX_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "super_prep": (["CLIP_MAX_SOMBRA","CLIP_VITORIA_SOMBRA"], 0.15, "sem hit; vizinho declarado, aura grande"),
 "super_volta": (["CLIP_MAX_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "max_prep": (["CLIP_MAX_SOMBRA"], 0.15, "sem hit; aura grande nos pes"),
 "max_volta": (["CLIP_VITORIA_SOMBRA","CLIP_MAX_SOMBRA"], 0.9, "sem hit; max esgotado, vizinho vitoria declarado"),
 "empurrao_prep": (["CLIP_VITORIA_SOMBRA","CLIP_ENTRADA_SOMBRA"], 0.15, "sem hit; vizinho declarado, le guarda"),
 "empurrao_volta": (["CLIP_VITORIA_SOMBRA","CLIP_TAUNT_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "aereo_prep": (["CLIP_APANHAR_AEREO_SOMBRA","CLIP_REC_AEREA_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "aereo_volta": (["CLIP_REC_AEREA_SOMBRA","CLIP_APANHAR_AEREO_SOMBRA"], 0.9, "sem hit; vizinho declarado"),
 "recuo_prep": (["CLIP_ROLAMENTO_SOMBRA","CLIP_DERROTA_SOMBRA"], 0.15, "sem hit; vizinho declarado"),
 "recuo_volta": (["CLIP_DERROTA_SOMBRA","CLIP_ROLAMENTO_SOMBRA"], 0.9, "sem hit; vizinho declarado, volta ereto"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO14_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so14_{pose}"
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
    linhas = "\n".join(f'        "so14_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.432.0 triplo14 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1420261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1420261228(pose) ?:\n        fatorPoseSo1420261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so14_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.432.0 triplo14 Sombra (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO14_SOMBRA = listOf({lista})\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO13_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO13_SOMBRA +\n                        POSES_PRELOAD_TRIPLO14_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.431.0" /* TRIPLO14_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.432.0" /* TRIPLO14_SOMBRA_2026_12_28: '
            '24 poses novas so14_* do Sombra preparacao/volta dos golpes (folhas chroma verde da opcao D + contato triplo13, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            'cada uma substituindo slot blend s2_b_* sem hit dos clips proprios (golpe copia estilo, vizinhos declarados), ticks/caixas intactos (blend 57->33/672, Sombra 312->336 poses novas); '
            'fatorPoseSo1420261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, aura/energia roxa grande especial/super/max, franja verde leve na fumaca, garra semicerrada algumas, empurrao_prep le guarda, recuo_volta ereto, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.431.0 /* TRIPLO14_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 494" in g and 'versionName = "0.431.0"' in g
    GRADLE.write_text(g.replace("versionCode = 494","versionCode = 495").replace('versionName = "0.431.0"','versionName = "0.432.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.432.0/495 trocas",len(trocas))
if __name__ == "__main__": main()
