#!/usr/bin/env python3
"""Remapeia clips: 24 p11_* Piu substituem slot blend p_b_* sem hit do clip semantico, ticks/caixas intactos. Blend 306->282/942. Versao 0.396.0/459 -> 0.397.0/460. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "beat_final_meio": (["CLIP_PIU_BEAT_FINAL"], .4, "meio ativa sem hit"),
 "beat_final_saida": (["CLIP_PIU_BEAT_FINAL"], .8, "saida ativa sem hit"),
 "chute_aereo_meio": (["CLIP_PIU_CHUTE_AEREO"], .4, "meio ativa sem hit"),
 "chute_aereo_saida": (["CLIP_PIU_CHUTE_AEREO"], .8, "saida ativa sem hit"),
 "chute_rodado_meio": (["CLIP_PIU_CHUTE_RODADO"], .4, "meio ativa sem hit"),
 "chute_rodado_saida": (["CLIP_PIU_CHUTE_RODADO"], .8, "saida ativa sem hit"),
 "esforco_meio": (["CLIP_PIU_ESFORCO"], .4, "meio ativa sem hit"),
 "esforco_saida": (["CLIP_PIU_ESFORCO"], .8, "saida ativa sem hit"),
 "rasteira_meio": (["CLIP_PIU_RASTEIRA"], .4, "meio ativa sem hit"),
 "rasteira_saida": (["CLIP_PIU_RASTEIRA"], .8, "saida ativa sem hit"),
 "recuo_tropecando_meio": (["CLIP_PIU_RECUO_TROPECANDO"], .4, "meio ativa sem hit"),
 "recuo_tropecando_saida": (["CLIP_PIU_RECUO_TROPECANDO"], .8, "saida ativa sem hit"),
 "rodado_curto_meio": (["CLIP_PIU_RODADO_CURTO"], .4, "meio ativa sem hit"),
 "rodado_curto_saida": (["CLIP_PIU_RODADO_CURTO"], .8, "saida ativa sem hit"),
 "rodado_esforcado_meio": (["CLIP_PIU_RODADO_ESFORCADO"], .4, "meio ativa sem hit"),
 "rodado_esforcado_saida": (["CLIP_PIU_RODADO_ESFORCADO"], .8, "saida ativa sem hit"),
 "rodado_forte_meio": (["CLIP_PIU_RODADO_FORTE"], .4, "meio ativa sem hit"),
 "rodado_forte_saida": (["CLIP_PIU_RODADO_FORTE"], .8, "saida ativa sem hit"),
 "soco_aereo_meio": (["CLIP_PIU_SOCO_AEREO"], .4, "meio ativa sem hit"),
 "soco_aereo_saida": (["CLIP_PIU_SOCO_AEREO"], .8, "saida ativa sem hit"),
 "soco_baixo_meio": (["CLIP_PIU_SOCO_BAIXO"], .4, "meio ativa sem hit"),
 "soco_baixo_saida": (["CLIP_PIU_SOCO_BAIXO"], .8, "saida ativa sem hit"),
 "soco_esforcado_meio": (["CLIP_PIU_SOCO_ESFORCADO"], .4, "meio ativa sem hit"),
 "soco_esforcado_saida": (["CLIP_PIU_SOCO_ESFORCADO"], .8, "saida ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_PIU_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p11_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("p_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "p11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.397.0 triplo11 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA1120261227(pose) ?:\n        fatorPoseP1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.397.0 triplo11 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "POSES_PRELOAD_TRIPLO11_ALEX +"
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 1, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + "\n                        POSES_PRELOAD_TRIPLO11_PIU +" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.396.0" /* TRIPLO11_ALEX_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.397.0" /* TRIPLO11_PIU_2026_12_27: '
            '24 poses novas p11_* do Piu nos golpes registrados (folhas chroma magenta da opcao C + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 306->282/942, Piu 240->264 poses novas); '
            'fatorPoseP1120261227 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao nem sempre reto/visivel, recuo_meio le queda, chute_rodado_saida costas, soco_baixo_meio le medio, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.396.0 /* TRIPLO11_ALEX_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 459" in g and 'versionName = "0.396.0"' in g
    GRADLE.write_text(g.replace("versionCode = 459","versionCode = 460").replace('versionName = "0.396.0"','versionName = "0.397.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.397.0/460 trocas",len(trocas))
if __name__ == "__main__": main()
