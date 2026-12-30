#!/usr/bin/env python3
"""Remapeia clips: 24 bt15_* Batuta substituem slot blend v_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 228->204/928.
Versao 0.437.0/code500 -> 0.438.0/code501. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_BATUTA"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_BATUTA"], 0.9, "volta ativa sem hit"),
 "cair_prep": (["CLIP_CAIR_BATUTA", "CLIP_DERROTA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_BATUTA", "CLIP_DERROTA_BATUTA"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_BATUTA"], 0.9, "volta ativa sem hit"),
 "rolamento_prep": (["CLIP_ROLAMENTO_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_BATUTA"], 0.9, "volta ativa sem hit"),
 "levantar_prep": (["CLIP_LEVANTAR_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta": (["CLIP_LEVANTAR_BATUTA"], 0.9, "volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_BATUTA"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_BATUTA", "CLIP_ANDAR_TRAS_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_BATUTA", "CLIP_ANDAR_TRAS_BATUTA"], 0.9, "volta ativa sem hit"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_BATUTA", "CLIP_REC_AEREA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_BATUTA", "CLIP_REC_AEREA_BATUTA"], 0.9, "volta ativa sem hit"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_BATUTA", "CLIP_APANHAR_AEREO_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_BATUTA", "CLIP_APANHAR_AEREO_BATUTA"], 0.9, "volta ativa sem hit"),
 "derrota_prep": (["CLIP_DERROTA_BATUTA", "CLIP_CAIR_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta": (["CLIP_DERROTA_BATUTA", "CLIP_CAIR_BATUTA"], 0.9, "volta ativa sem hit"),
 "bloquear_prep": (["CLIP_BLOQUEAR_BATUTA", "CLIP_IMPACTO_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "bloquear_volta": (["CLIP_BLOQUEAR_BATUTA", "CLIP_IMPACTO_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_BATUTA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt15_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("v_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "bt15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.438.0 triplo15 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk1520261228(pose) ?:\n        fatorPoseBt1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.438.0 triplo15 Batuta (so guigo; Sombra copia le a pasta guigo)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_BATUTA +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO15_BATUTA +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.437.0" /* TRIPLO15_DARKNESS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.437.0" /* TRIPLO15_BATUTA_2026_12_28: '
            '24 poses novas bt15_* do Batuta preparacao/volta de reacao/movimentacao (folhas chroma verde da opcao D + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 228->204/928, Batuta 384->408 poses novas); '
            'fatorPoseBt1520261228 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, esquiva prep le dash, voltas le guarda, levantar prep palma aberta, rec aerea cambalhota, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.437.0 /* TRIPLO15_DARKNESS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 500" in g and 'versionName = "0.437.0"' in g
    GRADLE.write_text(g.replace("versionCode = 500","versionCode = 501").replace('versionName = "0.437.0"','versionName = "0.438.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.438.0/501 trocas",len(trocas))
if __name__ == "__main__": main()
