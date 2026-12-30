#!/usr/bin/env python3
"""Remapeia clips: 24 dk18_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 177->153/976.
Versao 0.469.0/code532 -> 0.470.0/code533. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep_garras": (["CLIP_ENTRADA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "entrada_volta_garras": (["CLIP_ENTRADA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "taunt_prep_garras": (["CLIP_TAUNT_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "taunt_volta_garras": (["CLIP_TAUNT_DARKNESS"], 0.9, "volta ativa sem hit"),
 "pular_prep_garras": (["CLIP_PULAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "pular_volta_garras": (["CLIP_PULAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "apanhar_prep_garras": (["CLIP_APANHAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "apanhar_volta_garras": (["CLIP_APANHAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "bloquear_prep_garras": (["CLIP_BLOQUEAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta_garras": (["CLIP_BLOQUEAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "agachar_prep_garras": (["CLIP_AGACHAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "agachar_volta_garras": (["CLIP_AGACHAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "cair_prep_garras": (["CLIP_CAIR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "cair_volta_garras": (["CLIP_CAIR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "levantar_prep_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rolamento_prep_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "esquiva_prep_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta_garras": (["CLIP_REC_AEREA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "andar_tras_prep_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "andar_tras_volta_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO18_DARKNESS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk18_{pose}"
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
    linhas = "\n".join(f'        "dk18_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.470.0 triplo18 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1820261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1720261228(pose) ?:\n        fatorPoseDk1820261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk18_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.470.0 triplo18 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO18 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO17 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO18 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.469.0" /* TRIPLO17_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.470.0" /* TRIPLO18_DARKNESS_2026_12_28: '
            '24 poses novas dk18_* do Darkness preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras (folhas chroma verde da opcao D + contato triplo17, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrinho cabelao roxo maos sempre em garra) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip proprio, ticks/caixas '
            'intactos (blend 177->153/976, Darkness 456->480 poses novas); '
            'fatorPoseDk1820261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, casaco grande em cair/rolamento, taunt volta le guarda, bloquear volta bracos baixos, voltas le guarda/ativa, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.469.0 /* TRIPLO17_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 532" in g and 'versionName = "0.469.0"' in g
    GRADLE.write_text(g.replace("versionCode = 532","versionCode = 533").replace('versionName = "0.469.0"','versionName = "0.470.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.470.0/533 trocas",len(trocas))
if __name__ == "__main__": main()
