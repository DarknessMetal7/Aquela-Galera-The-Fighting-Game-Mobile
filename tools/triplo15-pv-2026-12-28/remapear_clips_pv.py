#!/usr/bin/env python3
"""Remapeia clips: 24 pv15_* PV substituem slot blend pv2_b_* sem hit
dos clips proprios, ticks/caixas intactos. Blend 198->174/942.
Versao 0.446.0/code509 -> 0.447.0/code510. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "tonto_prep": (["CLIP_TONTO_PV"], 0.15, "sem hit; clip proprio"),
 "tonto_volta": (["CLIP_TONTO_PV"], 0.9, "sem hit; clip proprio"),
 "esquiva_prep": (["CLIP_ESQUIVA_PV"], 0.15, "sem hit; clip proprio"),
 "esquiva_volta": (["CLIP_ESQUIVA_PV"], 0.9, "sem hit; clip proprio"),
 "cair_prep": (["CLIP_CAIR_PV"], 0.15, "sem hit; clip proprio"),
 "cair_volta": (["CLIP_CAIR_PV"], 0.9, "sem hit; clip proprio"),
 "vitoria_prep": (["CLIP_VITORIA_PV"], 0.15, "sem hit; clip proprio"),
 "vitoria_volta": (["CLIP_VITORIA_PV"], 0.9, "sem hit; clip proprio"),
 "rolamento_prep": (["CLIP_ROLAMENTO_PV"], 0.15, "sem hit; clip proprio"),
 "rolamento_volta": (["CLIP_ROLAMENTO_PV"], 0.9, "sem hit; clip proprio"),
 "levantar_prep": (["CLIP_LEVANTAR_PV"], 0.15, "sem hit; clip proprio"),
 "levantar_volta": (["CLIP_LEVANTAR_PV"], 0.9, "sem hit; clip proprio"),
 "max_prep": (["CLIP_MAX_PV"], 0.15, "sem hit; clip proprio"),
 "max_volta": (["CLIP_MAX_PV"], 0.9, "sem hit; clip proprio"),
 "andar_prep": (["CLIP_ANDAR_PV"], 0.15, "sem hit; clip proprio"),
 "andar_volta": (["CLIP_ANDAR_PV"], 0.9, "sem hit; clip proprio"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_PV"], 0.15, "sem hit; clip proprio"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_PV"], 0.9, "sem hit; clip proprio"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_PV"], 0.15, "sem hit; clip proprio"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_PV"], 0.9, "sem hit; clip proprio"),
 "derrota_prep": (["CLIP_DERROTA_PV"], 0.15, "sem hit; clip proprio"),
 "derrota_volta": (["CLIP_DERROTA_PV"], 0.9, "sem hit; clip proprio"),
 "bloquear_prep": (["CLIP_BLOQUEAR_PV"], 0.15, "sem hit; clip proprio"),
 "bloquear_volta": (["CLIP_BLOQUEAR_PV"], 0.9, "sem hit; clip proprio"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO15_PV_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv15_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("pv2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "pv15_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.447.0 triplo15 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv1520261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ1520261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ1520261228(pose) ?:\n        fatorPosePv1520261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv15_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO15_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.447.0 triplo15 PV (so pv; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO15_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO14_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO14_PV +\n                        POSES_PRELOAD_TRIPLO15_PV\n", 1)
    velho = 'private val VERSAO_JOGO = "0.446.0" /* TRIPLO15_JAO_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.447.0" /* TRIPLO15_PV_2026_12_28: '
            '24 poses novas pv15_* do PV preparacao/volta de reacao/movimentacao (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo14, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magro nao musculoso bracos finos degrade bigode fino cavanhaque curto tatuagens corrente dourada camiseta bege calca verde escura botas pretas) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit dos clips proprios, ticks/caixas intactos (blend 198->174/942, PV 336->360 poses novas, rodada triplo15 fechada nos 11); '
            'fatorPosePv1520261228 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, max aura grande nos pes, cair/derrota horizontais, bloquear_prep punhos no rosto, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.446.0 /* TRIPLO15_JAO_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 509" in g and 'versionName = "0.446.0"' in g
    GRADLE.write_text(g.replace("versionCode = 509","versionCode = 510").replace('versionName = "0.446.0"','versionName = "0.447.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.447.0/510 trocas",len(trocas))
if __name__ == "__main__": main()
