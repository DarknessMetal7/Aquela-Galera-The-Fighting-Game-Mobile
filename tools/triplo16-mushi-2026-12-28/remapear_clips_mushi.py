#!/usr/bin/env python3
"""Remapeia clips: 24 mu16_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 89->65/912.
Versao 0.452.0/code515 -> 0.453.0/code516. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "entrada_volta": (["CLIP_ENTRADA_MUSHI"], 0.9, "volta ativa sem hit"),
 "taunt_prep": (["CLIP_TAUNT_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "taunt_volta": (["CLIP_TAUNT_MUSHI"], 0.9, "volta ativa sem hit"),
 "idle_prep": (["CLIP_IDLE_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "idle_volta": (["CLIP_ENTRAR_GUARDA_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "correr_prep": (["CLIP_CORRER_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "correr_volta": (["CLIP_VIRAR_CORRIDA_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "pular_prep": (["CLIP_ANDAR_TRAS_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "pular_volta": (["CLIP_POUSO_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "agachar_prep": (["CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "agachar_volta": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "dash_frente_prep": (["CLIP_VIRAR_CORRIDA_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "dash_frente_volta": (["CLIP_ANDAR_TRAS_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "dash_tras_prep": (["CLIP_VIRAR_DEFESA_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "dash_tras_volta": (["CLIP_VIRAR_AGACHADO_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "virar_prep": (["CLIP_VIRAR_AGACHADO_MUSHI", "CLIP_VIRAR_DEFESA_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "virar_volta": (["CLIP_VIRAR_DEFESA_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "pouso_prep": (["CLIP_POUSO_ANDAR_MUSHI", "CLIP_POUSO_MUSHI"], 0.15, "preparacao ativa sem hit"),
 "pouso_volta": (["CLIP_POUSO_AGACHADO_MUSHI", "CLIP_POUSO_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "freada_prep": (["CLIP_VIRAR_CORRIDA_MUSHI", "CLIP_ANDAR_TRAS_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "freada_volta": (["CLIP_ANDAR_TRAS_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
 "bloquear_agachado_prep": (["CLIP_ENTRAR_GUARDA_AGACHADO_MUSHI"], 0.15, "preparacao ativa sem hit vizinho declarado"),
 "bloquear_agachado_volta": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], 0.9, "volta ativa sem hit vizinho declarado"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO16_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu16_{pose}"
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
    linhas = "\n".join(f'        "mu16_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.453.0 triplo16 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1620261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1620261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1620261228(pose) ?:\n        fatorPoseMu1620261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu16_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO16_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.453.0 triplo16 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO16_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO15_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO16_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.452.0" /* TRIPLO16_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.453.0" /* TRIPLO16_MUSHI_2026_12_28: '
            '24 poses novas mu16_* do Mushi preparacao/volta de entrada/taunt/idle/correr/pular/agachar/dash/virar/pouso/freada/guarda baixa (folhas chroma magenta da opcao E + contato triplo15, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip do golpe/vizinho declarado, ticks/caixas '
            'intactos (blend 89->65/912, Mushi 360->384 poses novas); '
            'fatorPoseMu1620261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, entrada palmas abertas, taunt dedo apontando, idle/correr prep-volta parecidas, agachar prep mao no chao, dash tras prep le avanco, virar prep de costas, freada prep le corrida, bloquear prep rosto coberto, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.452.0 /* TRIPLO16_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 515" in g and 'versionName = "0.452.0"' in g
    GRADLE.write_text(g.replace("versionCode = 515","versionCode = 516").replace('versionName = "0.452.0"','versionName = "0.453.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.453.0/516 trocas",len(trocas))
if __name__ == "__main__": main()
