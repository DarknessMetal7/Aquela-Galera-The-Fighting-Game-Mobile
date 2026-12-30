#!/usr/bin/env python3
"""Remapeia clips: 24 dk13_* Darkness substituem slot blend w_b_* sem hit
do clip de movimentacao, ticks/caixas intactos. Blend 297->273/976.
Versao 0.414.0/477 -> 0.415.0/478. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "andar_prep_garras": (["CLIP_ANDAR_INICIO_DARKNESS"], 0.15, "sem hit"),
 "andar_volta_garras": (["CLIP_ANDAR_FIM_DARKNESS"], 0.9, "sem hit"),
 "correr_prep_garras": (["CLIP_CORRIDA_INICIO_DARKNESS"], 0.15, "sem hit"),
 "correr_volta_garras": (["CLIP_FREDA_DARKNESS"], 0.9, "sem hit; freada"),
 "pular_prep_garras": (["CLIP_PULAR_DARKNESS"], 0.15, "sem hit"),
 "pouso_prep_garras": (["CLIP_POUSO_DARKNESS"], 0.15, "sem hit"),
 "agachar_prep_garras": (["CLIP_AGACHAR_DARKNESS"], 0.15, "sem hit"),
 "agachar_volta_garras": (["CLIP_SUBIR_DARKNESS"], 0.9, "sem hit"),
 "defender_prep_garras": (["CLIP_BLOQUEAR_DARKNESS"], 0.15, "sem hit"),
 "defender_volta_garras": (["CLIP_VIRAR_DEFESA_DARKNESS"], 0.9, "sem hit"),
 "dash_frente_prep_garras": (["CLIP_CORRER_DARKNESS"], 0.15, "sem hit"),
 "dash_tras_prep_garras": (["CLIP_DASH_TRAS_DARKNESS"], 0.15, "sem hit"),
 "apanhar_prep_garras": (["CLIP_APANHAR_DARKNESS"], 0.15, "sem hit"),
 "apanhar_volta_garras": (["CLIP_APANHAR_DARKNESS"], 0.9, "sem hit"),
 "cair_prep_garras": (["CLIP_CAIR_DARKNESS"], 0.15, "sem hit"),
 "levantar_prep_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.15, "sem hit"),
 "esquiva_prep_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.15, "sem hit"),
 "esquiva_volta_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.9, "sem hit"),
 "taunt_prep_garras": (["CLIP_TAUNT_DARKNESS"], 0.15, "sem hit"),
 "taunt_volta_garras": (["CLIP_TAUNT_DARKNESS"], 0.9, "sem hit"),
 "vitoria_prep_garras": (["CLIP_VITORIA_DARKNESS"], 0.15, "sem hit"),
 "vitoria_volta_garras": (["CLIP_VITORIA_DARKNESS"], 0.9, "sem hit"),
 "entrada_prep_garras": (["CLIP_ENTRADA_DARKNESS"], 0.15, "sem hit"),
 "guarda_prep_garras": (["CLIP_ENTRAR_GUARDA_DARKNESS"], 0.15, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO13_DARKNESS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk13_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "dk13_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.415.0 triplo13 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1320261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1220261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1220261228(pose) ?:\n        fatorPoseDk1320261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk13_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO12_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.415.0 triplo13 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO13 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO12 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO13 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.414.0" /* TRIPLO12_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.415.0" /* TRIPLO13_DARKNESS_2026_12_28: '
            '24 poses novas dk13_* do Darkness preparacao/volta da movimentacao (folhas chroma verde da opcao D + folha triplo12, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, maos sempre garra nunca punho/projetil) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip de movimentacao, ticks/caixas '
            'intactos (blend 297->273/976, Darkness 336->360 poses novas); '
            'fatorPoseDk1320261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, dash_tras rosto coberto pelo cabelo, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.414.0 /* TRIPLO12_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 477" in g and 'versionName = "0.414.0"' in g
    GRADLE.write_text(g.replace("versionCode = 477","versionCode = 478").replace('versionName = "0.414.0"','versionName = "0.415.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.415.0/478 trocas",len(trocas))
if __name__ == "__main__": main()
