#!/usr/bin/env python3
"""Remapeia clips: 24 dk15_* Darkness substituem slot blend w_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 249->225/976.
Versao 0.436.0/code499 -> 0.437.0/code500. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep_garras": (["CLIP_TONTO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta_garras": (["CLIP_TONTO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "esquiva_prep_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta_garras": (["CLIP_ESQUIVA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "cair_prep_garras": (["CLIP_CAIR_DARKNESS", "CLIP_DERROTA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "cair_volta_garras": (["CLIP_CAIR_DARKNESS", "CLIP_DERROTA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "vitoria_prep_garras": (["CLIP_VITORIA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta_garras": (["CLIP_VITORIA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rolamento_prep_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta_garras": (["CLIP_ROLAMENTO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "levantar_prep_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta_garras": (["CLIP_LEVANTAR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "max_prep_garras": (["CLIP_MAX_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "max_volta_garras": (["CLIP_MAX_DARKNESS"], 0.9, "volta ativa sem hit"),
 "andar_prep_garras": (["CLIP_ANDAR_DARKNESS", "CLIP_ANDAR_TRAS_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "andar_volta_garras": (["CLIP_ANDAR_DARKNESS", "CLIP_ANDAR_TRAS_DARKNESS"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep_garras": (["CLIP_APANHAR_AEREO_DARKNESS", "CLIP_REC_AEREA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta_garras": (["CLIP_APANHAR_AEREO_DARKNESS", "CLIP_REC_AEREA_DARKNESS"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep_garras": (["CLIP_REC_AEREA_DARKNESS", "CLIP_APANHAR_AEREO_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta_garras": (["CLIP_REC_AEREA_DARKNESS", "CLIP_APANHAR_AEREO_DARKNESS"], 0.9, "volta ativa sem hit"),
 "derrota_prep_garras": (["CLIP_DERROTA_DARKNESS", "CLIP_CAIR_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta_garras": (["CLIP_DERROTA_DARKNESS", "CLIP_CAIR_DARKNESS"], 0.9, "volta ativa sem hit"),
 "bloquear_prep_garras": (["CLIP_BLOQUEAR_DARKNESS", "CLIP_IMPACTO_GUARDA_DARKNESS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta_garras": (["CLIP_BLOQUEAR_DARKNESS", "CLIP_IMPACTO_GUARDA_DARKNESS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_DARKNESS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"dk15_{pose}"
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
    linhas = "\n".join(f'        "dk15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.437.0 triplo15 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseDk1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv1420261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPosePv1420261228(pose) ?:\n        fatorPoseDk1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"dk15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO14 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.437.0 triplo15 Darkness (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14 +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO15 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.436.0" /* TRIPLO14_PV_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.437.0" /* TRIPLO15_DARKNESS_2026_12_28: '
            '24 poses novas dk15_* do Darkness preparacao/volta de reacao/movimentacao (folhas chroma verde da opcao D + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 249->225/976, Darkness 384->408 poses novas); '
            'fatorPoseDk1520261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, vitoria bracos cruzados maos escondidas, max aura grande, derrota horizontal, bloquear volta rosto coberto pelo cabelo, voltas le guarda/ativa, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.436.0 /* TRIPLO14_PV_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 499" in g and 'versionName = "0.436.0"' in g
    GRADLE.write_text(g.replace("versionCode = 499","versionCode = 500").replace('versionName = "0.436.0"','versionName = "0.437.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.437.0/500 trocas",len(trocas))
if __name__ == "__main__": main()
