#!/usr/bin/env python3
"""Remapeia clips: 24 so13_* Sombra substituem slot blend s2_b_* sem hit
do clip de movimentacao, ticks/caixas intactos. Blend 81->57/672.
Versao 0.420.0/483 -> 0.421.0/484. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "andar_prep": (["CLIP_ANDAR_SOMBRA"], 0.15, "sem hit"),
 "andar_volta": (["CLIP_ANDAR_SOMBRA"], 0.9, "sem hit"),
 "correr_prep": (["CLIP_CORRER_SOMBRA"], 0.15, "sem hit"),
 "correr_volta": (["CLIP_CORRER_SOMBRA"], 0.9, "sem hit"),
 "pular_prep": (["CLIP_PULAR_SOMBRA"], 0.15, "sem hit"),
 "pouso_prep": (["CLIP_POUSO_ANDAR_SOMBRA"], 0.15, "sem hit; pouso sem slot blend livre, vizinho pouso_andar declarado"),
 "agachar_prep": (["CLIP_AGACHAR_SOMBRA"], 0.15, "sem hit"),
 "agachar_volta": (["CLIP_VIRAR_AGACHADO_SOMBRA"], 0.9, "sem hit; vizinho virar_agachado declarado"),
 "defender_prep": (["CLIP_BLOQUEAR_SOMBRA"], 0.15, "sem hit"),
 "defender_volta": (["CLIP_VIRAR_DEFESA_SOMBRA"], 0.9, "sem hit; vizinho virar_defesa declarado"),
 "dash_frente_prep": (["CLIP_FREDA_SOMBRA"], 0.15, "sem hit; dash_frente sem slot blend livre, vizinho freda declarado"),
 "dash_tras_prep": (["CLIP_ESQUIVA_SOMBRA"], 0.15, "sem hit; dash_tras sem slot blend livre, vizinho esquiva declarado"),
 "apanhar_prep": (["CLIP_APANHAR_SOMBRA"], 0.15, "sem hit"),
 "apanhar_volta": (["CLIP_APANHAR_AEREO_SOMBRA"], 0.9, "sem hit; vizinho apanhar_aereo declarado"),
 "cair_prep": (["CLIP_CAIR_SOMBRA"], 0.15, "sem hit"),
 "levantar_prep": (["CLIP_LEVANTAR_SOMBRA"], 0.15, "sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_SOMBRA"], 0.15, "sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_SOMBRA"], 0.9, "sem hit"),
 "taunt_prep": (["CLIP_TAUNT_SOMBRA"], 0.15, "sem hit"),
 "taunt_volta": (["CLIP_TAUNT_SOMBRA"], 0.9, "sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_SOMBRA"], 0.15, "sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_SOMBRA"], 0.9, "sem hit"),
 "entrada_prep": (["CLIP_ENTRADA_SOMBRA"], 0.15, "sem hit"),
 "guarda_prep": (["CLIP_IMPACTO_GUARDA_SOMBRA"], 0.15, "sem hit; entrar_guarda sem slot blend livre, vizinho impacto_guarda declarado"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO13_SOMBRA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so13_{pose}"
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
    linhas = "\n".join(f'        "so13_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.421.0 triplo13 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo1320261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu1320261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseMu1320261228(pose) ?:\n        fatorPoseSo1320261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so13_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO13_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.421.0 triplo13 Sombra (so sombra; Sombra copia le a pasta sombra)\n"
                    f"    private val POSES_PRELOAD_TRIPLO13_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO12_SOMBRA\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo[:-1] + " +\n                        POSES_PRELOAD_TRIPLO13_SOMBRA\n", 1)
    velho = 'private val VERSAO_JOGO = "0.420.0" /* TRIPLO13_MUSHI_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.421.0" /* TRIPLO13_SOMBRA_2026_12_28: '
            '24 poses novas so13_* do Sombra preparacao/volta da movimentacao (folhas chroma verde da opcao D + contato triplo12, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, capuz roxo rasgado rosto vazio olhos vermelhos garras abertas nada escrito do que copiou) canvas 520, '
            'cada uma substituindo slot blend s2_b_* sem hit do clip de movimentacao, ticks/caixas '
            'intactos (blend 81->57/672, Sombra 288->312 poses novas); '
            'fatorPoseSo1320261228 1.1818f, preload so sombra, copia de estilos sem duplicar; '
            'ressalvas bracos definidos alguns, defender_prep bracos altos, dash_tras le corrida, esquiva_prep agachado sem rolamento, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.420.0 /* TRIPLO13_MUSHI_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 483" in g and 'versionName = "0.420.0"' in g
    GRADLE.write_text(g.replace("versionCode = 483","versionCode = 484").replace('versionName = "0.420.0"','versionName = "0.421.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.421.0/484 trocas",len(trocas))
if __name__ == "__main__": main()
