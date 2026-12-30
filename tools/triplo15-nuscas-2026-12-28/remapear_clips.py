#!/usr/bin/env python3
"""Remapeia clips: 24 n15_* Nuscas substituem slot blend u_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 273->249/942.
Versao 0.438.0/code501 -> 0.439.0/code502. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_NUSCAS"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_NUSCAS"], 0.9, "volta ativa sem hit"),
 "cair_prep": (["CLIP_CAIR_NUSCAS", "CLIP_DERROTA_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_NUSCAS", "CLIP_DERROTA_NUSCAS"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_NUSCAS"], 0.9, "volta ativa sem hit"),
 "rolamento_prep": (["CLIP_ROLAMENTO_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_NUSCAS"], 0.9, "volta ativa sem hit"),
 "levantar_prep": (["CLIP_LEVANTAR_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta": (["CLIP_LEVANTAR_NUSCAS"], 0.9, "volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_NUSCAS"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_NUSCAS", "CLIP_ANDAR_TRAS_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_NUSCAS", "CLIP_ANDAR_TRAS_NUSCAS"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_NUSCAS", "CLIP_REC_AEREA_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_NUSCAS", "CLIP_REC_AEREA_NUSCAS"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_NUSCAS", "CLIP_APANHAR_AEREO_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_NUSCAS", "CLIP_APANHAR_AEREO_NUSCAS"], 0.9, "volta ativa sem hit"),
 "derrota_prep": (["CLIP_DERROTA_NUSCAS", "CLIP_CAIR_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta": (["CLIP_DERROTA_NUSCAS", "CLIP_CAIR_NUSCAS"], 0.9, "volta ativa sem hit"),
 "bloquear_prep": (["CLIP_BLOQUEAR_NUSCAS", "CLIP_IMPACTO_GUARDA_NUSCAS"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta": (["CLIP_BLOQUEAR_NUSCAS", "CLIP_IMPACTO_GUARDA_NUSCAS"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_NUSCAS_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n15_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("u_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "n15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.439.0 triplo15 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseBt1520261228(pose) ?:\n        fatorPoseN1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.439.0 triplo15 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_NUSCAS +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO15_NUSCAS +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.437.0" /* TRIPLO15_BATUTA_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.439.0" /* TRIPLO15_NUSCAS_2026_12_28: '
            '24 poses novas n15_* do Nuscas preparacao/volta de reacao/movimentacao (folhas chroma magenta da opcao D + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend u_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 273->249/942, Nuscas 336->360 poses novas); '
            'fatorPoseN1520261228 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, esquiva prep sem camiseta definido, tonto maos na cabeca olhos espiral, MAX aura verde grande, derrota volta horizontal, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.437.0 /* TRIPLO15_BATUTA_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 501" in g and 'versionName = "0.438.0"' in g
    GRADLE.write_text(g.replace("versionCode = 501","versionCode = 502").replace('versionName = "0.438.0"','versionName = "0.439.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.439.0/502 trocas",len(trocas))
if __name__ == "__main__": main()
