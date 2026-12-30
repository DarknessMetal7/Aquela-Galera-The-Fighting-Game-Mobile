#!/usr/bin/env python3
"""Remapeia clips: 24 gl15_* Gil substituem slot blend g2_b_* sem hit
dos clips proprios, ticks/caixas intactos. Blend 210->186/942.
Versao 0.444.0/code507 -> 0.445.0/code508. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_GIL"], 0.15, "sem hit; clip proprio"),
 "tonto_volta": (["CLIP_TONTO_GIL"], 0.9, "sem hit; clip proprio"),
 "esquiva_prep": (["CLIP_ESQUIVA_GIL"], 0.15, "sem hit; clip proprio"),
 "esquiva_volta": (["CLIP_ESQUIVA_GIL"], 0.9, "sem hit; clip proprio"),
 "cair_prep": (["CLIP_CAIR_GIL"], 0.15, "sem hit; clip proprio"),
 "cair_volta": (["CLIP_CAIR_GIL"], 0.9, "sem hit; clip proprio"),
 "vitoria_prep": (["CLIP_VITORIA_GIL"], 0.15, "sem hit; clip proprio"),
 "vitoria_volta": (["CLIP_VITORIA_GIL"], 0.9, "sem hit; clip proprio"),
 "rolamento_prep": (["CLIP_ROLAMENTO_GIL"], 0.15, "sem hit; clip proprio"),
 "rolamento_volta": (["CLIP_ROLAMENTO_GIL"], 0.9, "sem hit; clip proprio"),
 "levantar_prep": (["CLIP_LEVANTAR_GIL"], 0.15, "sem hit; clip proprio"),
 "levantar_volta": (["CLIP_LEVANTAR_GIL"], 0.9, "sem hit; clip proprio"),
 "max_prep": (["CLIP_MAX_GIL"], 0.15, "sem hit; clip proprio"),
 "max_volta": (["CLIP_MAX_GIL"], 0.9, "sem hit; clip proprio"),
 "andar_prep": (["CLIP_ANDAR_GIL"], 0.15, "sem hit; clip proprio"),
 "andar_volta": (["CLIP_ANDAR_GIL"], 0.9, "sem hit; clip proprio"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_GIL"], 0.15, "sem hit; clip proprio"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_GIL"], 0.9, "sem hit; clip proprio"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_GIL"], 0.15, "sem hit; clip proprio"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_GIL"], 0.9, "sem hit; clip proprio"),
 "derrota_prep": (["CLIP_DERROTA_GIL"], 0.15, "sem hit; clip proprio"),
 "derrota_volta": (["CLIP_DERROTA_GIL"], 0.9, "sem hit; clip proprio"),
 "bloquear_prep": (["CLIP_BLOQUEAR_GIL"], 0.15, "sem hit; clip proprio"),
 "bloquear_volta": (["CLIP_BLOQUEAR_GIL"], 0.9, "sem hit; clip proprio"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_GIL_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl15_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("g2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "gl15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.445.0 triplo15 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf1520261228(pose) ?:\n        fatorPoseGl1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.445.0 triplo15 Gil (so gil; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO14_GIL +\n                        POSES_PRELOAD_TRIPLO15_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.444.0" /* TRIPLO15_RAFAEL_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.445.0" /* TRIPLO15_GIL_2026_12_28: '
            '24 poses novas gl15_* do Gil preparacao/volta de reacao/movimentacao (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, cabelao castanho ondulado ombros bigode cavanhaque barba curta tatuagens camiseta cinza-escuro corrente prateada cargo preta magro) canvas 520, '
            'cada uma substituindo slot blend g2_b_* sem hit dos clips proprios, ticks/caixas intactos (blend 210->186/942, Gil 336->360 poses novas); '
            'fatorPoseGl1520261228 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, tonto maos na cabeca/estrelas, max aura roxa grande, cair/derrota horizontais, bloquear_prep punhos no rosto, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.444.0 /* TRIPLO15_RAFAEL_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 507" in g and 'versionName = "0.444.0"' in g
    GRADLE.write_text(g.replace("versionCode = 507","versionCode = 508").replace('versionName = "0.444.0"','versionName = "0.445.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.445.0/508 trocas",len(trocas))
if __name__ == "__main__": main()
