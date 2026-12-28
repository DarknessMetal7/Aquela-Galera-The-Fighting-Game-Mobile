#!/usr/bin/env python3
"""Remapeia clips: 24 j11_* Jao substituem slot blend j2_b_* sem hit do clip do golpe, ticks/caixas intactos. Blend 298->274/942. Versao 0.401.0/464 -> 0.402.0/465. Idempotente."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_meio": (["CLIP_SOCO_JAO"], 0.35, "sem hit"),
 "soco_saida": (["CLIP_SOCO_JAO"], 0.85, "sem hit"),
 "soco_baixo_meio": (["CLIP_SOCO_BAIXO_JAO"], 0.35, "sem hit"),
 "soco_baixo_saida": (["CLIP_SOCO_BAIXO_JAO"], 0.85, "sem hit"),
 "soco_aereo_meio": (["CLIP_SOCO_AEREO_JAO"], 0.35, "sem hit"),
 "soco_aereo_saida": (["CLIP_SOCO_AEREO_JAO"], 0.85, "sem hit"),
 "chute_meio": (["CLIP_CHUTE_JAO"], 0.35, "sem hit"),
 "chute_saida": (["CLIP_CHUTE_JAO"], 0.85, "sem hit"),
 "chute_aereo_meio": (["CLIP_CHUTE_AEREO_JAO"], 0.35, "sem hit"),
 "chute_aereo_saida": (["CLIP_CHUTE_AEREO_JAO"], 0.85, "sem hit"),
 "rasteira_meio": (["CLIP_RASTEIRA_JAO"], 0.35, "sem hit"),
 "rasteira_saida": (["CLIP_RASTEIRA_JAO"], 0.85, "sem hit"),
 "empurrao_meio": (["CLIP_EMPURRAO_CD_JAO"], 0.35, "sem hit"),
 "empurrao_saida": (["CLIP_EMPURRAO_CD_JAO"], 0.85, "sem hit"),
 "especial_meio": (["CLIP_ESPECIAL_JAO"], 0.35, "sem hit"),
 "especial_saida": (["CLIP_ESPECIAL_JAO"], 0.85, "sem hit"),
 "forte_meio": (["CLIP_FORTE_JAO"], 0.35, "sem hit"),
 "forte_saida": (["CLIP_FORTE_JAO"], 0.85, "sem hit"),
 "frente_meio": (["CLIP_FRENTE_JAO"], 0.35, "sem hit"),
 "frente_saida": (["CLIP_FRENTE_JAO"], 0.85, "sem hit"),
 "recuo_meio": (["CLIP_RECUO_JAO"], 0.35, "sem hit"),
 "recuo_saida": (["CLIP_RECUO_JAO"], 0.85, "sem hit"),
 "super_meio": (["CLIP_SUPER_JAO"], 0.35, "sem hit"),
 "super_saida": (["CLIP_SUPER_JAO"], 0.85, "sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO11_JAO_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j11_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("j2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "j11_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.402.0 triplo11 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ1120261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl1120261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseGl1120261227(pose) ?:\n        fatorPoseJ1120261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j11_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO11_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.402.0 triplo11 Jao (so joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO11_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO8_JAO\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo[:-1] + " +\n"
                    "                        POSES_PRELOAD_TRIPLO11_JAO\n", 1)
    velho = 'private val VERSAO_JOGO = "0.401.0" /* TRIPLO11_GIL_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.402.0" /* TRIPLO11_JAO_2026_12_27: '
            '24 poses novas j11_* do Jao nos golpes registrados (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo8, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend j2_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 298->274/942, Jao 240->264 poses novas); '
            'fatorPoseJ1120261227 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, empurrao palmas abertas, especial/super aura roxa, saidas le guarda/idle, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.401.0 /* TRIPLO11_GIL_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 464" in g and 'versionName = "0.401.0"' in g
    GRADLE.write_text(g.replace("versionCode = 464","versionCode = 465").replace('versionName = "0.401.0"','versionName = "0.402.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.402.0/465 trocas",len(trocas))
if __name__ == "__main__": main()
