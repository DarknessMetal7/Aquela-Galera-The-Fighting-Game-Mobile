#!/usr/bin/env python3
"""Remapeia clips: 24 mu15_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 113->89/912.
Versao 0.441.0/code504 -> 0.442.0/code505. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_MUSHI"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_MUSHI"], 0.9, "volta ativa sem hit"),
 "cair_prep": (["CLIP_CAIR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_MUSHI", "CLIP_DERROTA_MUSHI"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_MUSHI"], 0.9, "volta ativa sem hit"),
 "rolamento_prep": (["CLIP_ROLAMENTO_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_MUSHI"], 0.9, "volta ativa sem hit"),
 "levantar_prep": (["CLIP_LEVANTAR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta": (["CLIP_LEVANTAR_MUSHI"], 0.9, "volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_MUSHI", "CLIP_IDLE_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_MUSHI", "CLIP_IDLE_MUSHI", "CLIP_ENTRADA_MUSHI"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_MUSHI", "CLIP_REC_AEREA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_MUSHI", "CLIP_REC_AEREA_MUSHI"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_MUSHI", "CLIP_APANHAR_AEREO_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_MUSHI", "CLIP_APANHAR_AEREO_MUSHI"], 0.9, "volta ativa sem hit"),
 "derrota_prep": (["CLIP_DERROTA_MUSHI", "CLIP_CAIR_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta": (["CLIP_DERROTA_MUSHI", "CLIP_CAIR_MUSHI"], 0.9, "volta ativa sem hit"),
 "bloquear_prep": (["CLIP_BLOQUEAR_MUSHI", "CLIP_BLOQUEAR_AGACHADO_MUSHI", "CLIP_VIRAR_DEFESA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta": (["CLIP_BLOQUEAR_MUSHI", "CLIP_BLOQUEAR_AGACHADO_MUSHI", "CLIP_VIRAR_DEFESA_MUSHI", "CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu15_{pose}"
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
    linhas = "\n".join(f'        "mu15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.442.0 triplo15 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1520261228(pose) ?:\n        fatorPoseMu1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.442.0 triplo15 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO15_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.441.0" /* TRIPLO15_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.442.0" /* TRIPLO15_MUSHI_2026_12_28: '
            '24 poses novas mu15_* do Mushi preparacao/volta de reacao/movimentacao (folhas chroma magenta da opcao E + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 113->89/912, Mushi 336->360 poses novas); '
            'fatorPoseMu1520261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, vitoria prep le guarda sorrindo, MAX chamas nos pes, cair/derrota horizontais, bloquear prep antebracos altos, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.441.0 /* TRIPLO15_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 504" in g and 'versionName = "0.441.0"' in g
    GRADLE.write_text(g.replace("versionCode = 504","versionCode = 505").replace('versionName = "0.441.0"','versionName = "0.442.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.442.0/505 trocas",len(trocas))
if __name__ == "__main__": main()
