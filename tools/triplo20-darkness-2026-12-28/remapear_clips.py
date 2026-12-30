#!/usr/bin/env python3
"""Remapeia clips: 24 dk20_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 129->105/976.
Versao 0.491.0/code554 -> 0.492.0/code555. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "max_prep_garras": (["CLIP_MAX_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "max_volta_garras": (["CLIP_MAX_DARKNESS"], 0.9, "volta ativa sem hit"),
 "andar_prep_garras": (["CLIP_ANDAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "andar_volta_garras": (["CLIP_ANDAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "bloquear_prep_garras": (["CLIP_BLOQUEAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta_garras": (["CLIP_BLOQUEAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "bloquear_agachado_prep_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_agachado_volta_garras": (["CLIP_BLOQUEAR_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "agachar_prep_garras": (["CLIP_AGACHAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "agachar_volta_garras": (["CLIP_AGACHAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "levantar_prep_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "virar_corrida_prep_garras": (["CLIP_VIRAR_CORRIDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "virar_corrida_volta_garras": (["CLIP_VIRAR_CORRIDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "descer_defesa_prep_garras": (["CLIP_DESCER_DEFESA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "descer_defesa_volta_garras": (["CLIP_DESCER_DEFESA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "subir_defesa_prep_garras": (["CLIP_SUBIR_DEFESA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "subir_defesa_volta_garras": (["CLIP_SUBIR_DEFESA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "pouso_corrida_prep_garras": (["CLIP_POUSO_CORRIDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "pouso_corrida_volta_garras": (["CLIP_POUSO_CORRIDA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "sair_guarda_agachado_prep_garras": (["CLIP_SAIR_GUARDA_AGACHADO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "sair_guarda_agachado_volta_garras": (["CLIP_SAIR_GUARDA_AGACHADO_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO20_DARKNESS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk20_{pose}"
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
    linhas = "\n".join(f'        "dk20_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.492.0 triplo20 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk2020261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1920261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1920261228(pose) ?:\n        fatorPoseDk2020261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk20_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO19_PV = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.492.0 triplo20 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO20 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO19 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO20 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.491.0" /* TRIPLO19_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.492.0" /* TRIPLO20_DARKNESS_2026_12_28: '
            '24 poses novas dk20_* do Darkness preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado (folhas chroma verde da opcao D + contato triplo19, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 129->105/976, Darkness 504->528 poses novas); '
            'fatorPoseDk2020261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, max aura grande, bloquear volta le idle, rec_aerea prep deitado aereo, virar_corrida volta mao fechada-ish, voltas le guarda/idle, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.491.0 /* TRIPLO19_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 554" in g and 'versionName = "0.491.0"' in g
    GRADLE.write_text(g.replace("versionCode = 554","versionCode = 555").replace('versionName = "0.491.0"','versionName = "0.492.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.492.0/555 trocas",len(trocas))
if __name__ == "__main__": main()
