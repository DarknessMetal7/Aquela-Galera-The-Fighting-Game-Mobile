#!/usr/bin/env python3
"""Remapeia clips: 24 pv16_* PV substituem slot blend pv2_b_* sem hit
 dos clips proprios/vizinhos declarados
do clip do golpe, ticks/caixas intactos. Blend 174->150/942.
Versao 0.457.0/code520 -> 0.458.0/code521. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_PV"], 0.15, "sem hit; clip proprio"),
 "entrada_volta": (["CLIP_ENTRADA_PV"], 0.9, "sem hit; clip proprio"),
 "taunt_prep": (["CLIP_TAUNT_PV"], 0.15, "sem hit; clip proprio, palma aberta"),
 "taunt_volta": (["CLIP_TAUNT_PV"], 0.9, "sem hit; clip proprio, rindo"),
 "idle_prep": (["CLIP_IDLE_PV","CLIP_SAIR_GUARDA_PV"], 0.15, "sem hit; idle esgotado, vizinho sair guarda declarado"),
 "idle_volta": (["CLIP_ENTRAR_GUARDA_PV","CLIP_SAIR_GUARDA_PV"], 0.9, "sem hit; vizinho entrar/sair guarda declarado"),
 "correr_prep": (["CLIP_CORRER_PV"], 0.15, "sem hit; clip proprio"),
 "correr_volta": (["CLIP_CORRER_PV"], 0.9, "sem hit; clip proprio"),
 "pular_prep": (["CLIP_PULAR_PV","CLIP_PRE_PULO_PV"], 0.15, "sem hit; clip proprio"),
 "pular_volta": (["CLIP_PULAR_PV"], 0.9, "sem hit; clip proprio"),
 "agachar_prep": (["CLIP_AGACHAR_PV"], 0.15, "sem hit; clip proprio"),
 "agachar_volta": (["CLIP_AGACHAR_PV"], 0.9, "sem hit; clip proprio"),
 "dash_frente_prep": (["CLIP_DASH_FRENTE_PV","CLIP_CORRIDA_INICIO_PV","CLIP_CORRER_PV"], 0.15, "sem hit; dash frente esgotado, vizinho corrida declarado"),
 "dash_frente_volta": (["CLIP_DASH_FRENTE_PV","CLIP_CORRIDA_INICIO_PARADO_PV","CLIP_CORRER_PV"], 0.9, "sem hit; vizinho corrida declarado"),
 "dash_tras_prep": (["CLIP_DASH_TRAS_PV"], 0.15, "sem hit; clip proprio"),
 "dash_tras_volta": (["CLIP_DASH_TRAS_PV","CLIP_ANDAR_TRAS_PV"], 0.9, "sem hit; dash tras esgotado, vizinho andar tras declarado"),
 "virar_prep": (["CLIP_VIRAR_PV","CLIP_VIRAR_AGACHADO_PV","CLIP_VIRAR_CORRIDA_PV"], 0.15, "sem hit; virar esgotado, vizinho declarado, de costas"),
 "virar_volta": (["CLIP_VIRAR_PV","CLIP_VIRAR_AGACHADO_PV","CLIP_VIRAR_CORRIDA_PV","CLIP_VIRAR_DEFESA_PV"], 0.9, "sem hit; virar esgotado, vizinho declarado"),
 "pouso_prep": (["CLIP_POUSO_PV","CLIP_POUSO_AGACHADO_PV"], 0.15, "sem hit; clip proprio"),
 "pouso_volta": (["CLIP_POUSO_ANDAR_PV","CLIP_POUSO_CORRIDA_PV"], 0.9, "sem hit; vizinho pouso declarado"),
 "freada_prep": (["CLIP_FREDA_PV","CLIP_ANDAR_FIM_PV","CLIP_CORRER_PV"], 0.15, "sem hit; freada esgotado, vizinho andar fim declarado"),
 "freada_volta": (["CLIP_FREDA_PV","CLIP_ANDAR_FIM_PV","CLIP_CORRER_PV"], 0.9, "sem hit; vizinho andar fim declarado"),
 "bloquear_agachado_prep": (["CLIP_BLOQUEAR_AGACHADO_PV"], 0.15, "sem hit; clip proprio"),
 "bloquear_agachado_volta": (["CLIP_BLOQUEAR_AGACHADO_PV"], 0.9, "sem hit; clip proprio, parecida com prep"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO16_PV_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"pv16_{pose}"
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
    linhas = "\n".join(f'        "pv16_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.458.0 triplo16 PV: canvas 520 pes na base\n"
           "    private fun fatorPosePv1620261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseJ1620261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseJ1620261228(pose) ?:\n        fatorPosePv1620261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"pv16_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO16_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.458.0 triplo16 PV (so pv; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO16_PV = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO15_PV\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO15_PV +\n                        POSES_PRELOAD_TRIPLO16_PV\n", 1)
    velho = 'private val VERSAO_JOGO = "0.457.0" /* TRIPLO16_JAO_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.458.0" /* TRIPLO16_PV_2026_12_28: '
            '24 poses novas pv16_* do PV preparacao/volta de entrada/taunt/idle/correr/pular/agachar/dash/virar/pouso/freada/guarda baixa (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo15, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magro nao musculoso bracos finos degrade bigode fino cavanhaque curto tatuagens corrente dourada camiseta bege calca verde escura botas pretas) canvas 520, '
            'cada uma substituindo slot blend pv2_b_* sem hit dos clips proprios/vizinhos declarados, ticks/caixas intactos (blend 174->150/942, PV 360->384 poses novas, rodada triplo16 fechada nos 11); '
            'fatorPosePv1620261228 1.1818f, preload so pv, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, taunt palma aberta, idle prep/volta parecidas, dash_tras_prep le queda para tras, virar_prep de costas, freada_prep le queda para tras, bloquear punhos no rosto, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.457.0 /* TRIPLO16_JAO_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 520" in g and 'versionName = "0.457.0"' in g
    GRADLE.write_text(g.replace("versionCode = 520","versionCode = 521").replace('versionName = "0.457.0"','versionName = "0.458.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.458.0/521 trocas",len(trocas))
if __name__ == "__main__": main()
