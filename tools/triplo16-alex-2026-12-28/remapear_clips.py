#!/usr/bin/env python3
"""Remapeia clips: 24 a16_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 241->217/942.
Versao 0.450.0/code513 -> 0.451.0/code514. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_ALEX"], 0.15, "preparacao ativa sem hit"),
 "entrada_volta": (["CLIP_ENTRADA_ALEX"], 0.9, "volta ativa sem hit"),
 "taunt_prep": (["CLIP_TAUNT_ALEX"], 0.15, "preparacao ativa sem hit"),
 "taunt_volta": (["CLIP_TAUNT_ALEX"], 0.9, "volta ativa sem hit"),
 "idle_prep": (["CLIP_IDLE_ALEX", "CLIP_ENTRADA_ALEX", "CLIP_TAUNT_ALEX"], 0.15, "idle sem blend livre; vizinho declarado"),
 "idle_volta": (["CLIP_IDLE_ALEX", "CLIP_ENTRADA_ALEX", "CLIP_TAUNT_ALEX"], 0.9, "idle sem blend livre; vizinho declarado"),
 "correr_prep": (["CLIP_CORRER_ALEX"], 0.15, "preparacao ativa sem hit"),
 "correr_volta": (["CLIP_CORRER_ALEX"], 0.9, "volta ativa sem hit"),
 "pular_prep": (["CLIP_PULAR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pular_volta": (["CLIP_PULAR_ALEX"], 0.9, "volta ativa sem hit"),
 "agachar_prep": (["CLIP_AGACHAR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "agachar_volta": (["CLIP_AGACHAR_ALEX"], 0.9, "volta ativa sem hit"),
 "dash_frente_prep": (["CLIP_DASH_FRENTE_ALEX", "CLIP_CORRER_ALEX", "CLIP_DASH_TRAS_ALEX"], 0.15, "dash frente sem blend livre; vizinho declarado"),
 "dash_frente_volta": (["CLIP_DASH_FRENTE_ALEX", "CLIP_CORRER_ALEX", "CLIP_DASH_TRAS_ALEX"], 0.9, "dash frente sem blend livre; vizinho declarado"),
 "dash_tras_prep": (["CLIP_DASH_TRAS_ALEX", "CLIP_CORRER_ALEX", "CLIP_DASH_FRENTE_ALEX"], 0.15, "dash tras sem blend livre; vizinho declarado"),
 "dash_tras_volta": (["CLIP_DASH_TRAS_ALEX", "CLIP_CORRER_ALEX", "CLIP_DASH_FRENTE_ALEX"], 0.9, "dash tras sem blend livre; vizinho declarado"),
 "virar_prep": (["CLIP_VIRAR_ALEX", "CLIP_VIRAR_AGACHADO_ALEX", "CLIP_VIRAR_CORRIDA_ALEX", "CLIP_VIRAR_DEFESA_ALEX"], 0.15, "virar sem blend livre; vizinho declarado"),
 "virar_volta": (["CLIP_VIRAR_ALEX", "CLIP_VIRAR_AGACHADO_ALEX", "CLIP_VIRAR_CORRIDA_ALEX", "CLIP_VIRAR_DEFESA_ALEX"], 0.9, "virar sem blend livre; vizinho declarado"),
 "pouso_prep": (["CLIP_POUSO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pouso_volta": (["CLIP_POUSO_ALEX"], 0.9, "volta ativa sem hit"),
 "freada_prep": (["CLIP_FREDA_ALEX", "CLIP_CORRER_ALEX", "CLIP_ANDAR_FIM_ALEX"], 0.15, "freada sem blend livre; vizinho declarado"),
 "freada_volta": (["CLIP_FREDA_ALEX", "CLIP_CORRER_ALEX", "CLIP_ANDAR_FIM_ALEX"], 0.9, "freada sem blend livre; vizinho declarado"),
 "bloquear_agachado_prep": (["CLIP_BLOQUEAR_AGACHADO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "bloquear_agachado_volta": (["CLIP_BLOQUEAR_AGACHADO_ALEX"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO16_ALEX_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a16_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a16_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.451.0 triplo16 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA1620261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN1620261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN1620261228(pose) ?:\n        fatorPoseA1620261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a16_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO16_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.451.0 triplo16 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO16_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO15_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO16_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.450.0" /* TRIPLO16_NUSCAS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.451.0" /* TRIPLO16_ALEX_2026_12_28: '
            '24 poses novas a16_* do Alex preparacao/volta de entrada/taunt/idle/correr/pular/agachar/dash/virar/pouso/freada/guarda baixa (folhas chroma magenta da opcao D + contato triplo15, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 241->217/942, Alex 360->384 poses novas); '
            'fatorPoseA1620261228 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, taunt prep palma aberta, idle prep/volta parecidas, dash tras prep le queda para tras, virar prep de costas, freada prep com rastro azul, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.450.0 /* TRIPLO16_NUSCAS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 513" in g and 'versionName = "0.450.0"' in g
    GRADLE.write_text(g.replace("versionCode = 513","versionCode = 514").replace('versionName = "0.450.0"','versionName = "0.451.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.451.0/514 trocas",len(trocas))
if __name__ == "__main__": main()
