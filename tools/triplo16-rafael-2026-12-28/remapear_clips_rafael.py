#!/usr/bin/env python3
"""Remapeia clips: 24 rf16_* Rafael substituem slot blend r2_b_* sem hit
 dos clips proprios/vizinhos declarados
do clip do golpe, ticks/caixas intactos. Blend 210->186/942.
Versao 0.454.0/code517 -> 0.455.0/code518. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "entrada_volta": (["CLIP_ENTRADA_RAFAEL"], 0.9, "sem hit; clip proprio"),
 "taunt_prep": (["CLIP_TAUNT_RAFAEL"], 0.15, "sem hit; clip proprio, palma aberta"),
 "taunt_volta": (["CLIP_TAUNT_RAFAEL"], 0.9, "sem hit; clip proprio, rindo cambaleando"),
 "idle_prep": (["CLIP_IDLE_RAFAEL","CLIP_SAIR_GUARDA_RAFAEL"], 0.15, "sem hit; idle esgotado, vizinho sair guarda declarado"),
 "idle_volta": (["CLIP_ENTRAR_GUARDA_RAFAEL","CLIP_SAIR_GUARDA_RAFAEL"], 0.9, "sem hit; vizinho entrar/sair guarda declarado"),
 "correr_prep": (["CLIP_CORRER_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "correr_volta": (["CLIP_CORRER_RAFAEL"], 0.9, "sem hit; clip proprio"),
 "pular_prep": (["CLIP_PULAR_RAFAEL","CLIP_PRE_PULO_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "pular_volta": (["CLIP_PULAR_RAFAEL"], 0.9, "sem hit; clip proprio, braco alto"),
 "agachar_prep": (["CLIP_AGACHAR_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "agachar_volta": (["CLIP_AGACHAR_RAFAEL"], 0.9, "sem hit; clip proprio"),
 "dash_frente_prep": (["CLIP_CORRIDA_INICIO_RAFAEL","CLIP_CORRER_RAFAEL"], 0.15, "sem hit; dash frente esgotado, vizinho corrida declarado"),
 "dash_frente_volta": (["CLIP_CORRIDA_INICIO_PARADO_RAFAEL","CLIP_CORRER_RAFAEL"], 0.9, "sem hit; vizinho corrida declarado"),
 "dash_tras_prep": (["CLIP_DASH_TRAS_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "dash_tras_volta": (["CLIP_DASH_TRAS_RAFAEL"], 0.9, "sem hit; clip proprio"),
 "virar_prep": (["CLIP_VIRAR_RAFAEL"], 0.15, "sem hit; clip proprio, torcendo ombros"),
 "virar_volta": (["CLIP_VIRAR_RAFAEL"], 0.9, "sem hit; clip proprio"),
 "pouso_prep": (["CLIP_POUSO_RAFAEL","CLIP_POUSO_AGACHADO_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "pouso_volta": (["CLIP_POUSO_ANDAR_RAFAEL","CLIP_POUSO_CORRIDA_RAFAEL"], 0.9, "sem hit; vizinho pouso declarado"),
 "freada_prep": (["CLIP_ANDAR_FIM_RAFAEL","CLIP_CORRER_RAFAEL"], 0.15, "sem hit; freada esgotado, vizinho andar fim declarado"),
 "freada_volta": (["CLIP_ANDAR_FIM_RAFAEL","CLIP_CORRER_RAFAEL"], 0.9, "sem hit; vizinho andar fim declarado"),
 "bloquear_agachado_prep": (["CLIP_BLOQUEAR_AGACHADO_RAFAEL"], 0.15, "sem hit; clip proprio"),
 "bloquear_agachado_volta": (["CLIP_BLOQUEAR_AGACHADO_RAFAEL"], 0.9, "sem hit; clip proprio, parecida com prep"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO16_RAFAEL_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf16_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("r2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "rf16_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.455.0 triplo16 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf1620261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo1620261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseSo1620261228(pose) ?:\n        fatorPoseRf1620261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf16_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO16_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.455.0 triplo16 Rafael (so rafael; Sombra sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO16_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO15_RAFAEL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO15_RAFAEL +\n                        POSES_PRELOAD_TRIPLO16_RAFAEL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.454.0" /* TRIPLO16_SOMBRA_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.455.0" /* TRIPLO16_RAFAEL_2026_12_28: '
            '24 poses novas rf16_* do Rafael preparacao/volta de entrada/taunt/idle/correr/pular/agachar/dash/virar/pouso/freada/guarda baixa (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo15, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha cintura cambaleando) canvas 520, '
            'cada uma substituindo slot blend r2_b_* sem hit dos clips proprios/vizinhos declarados, ticks/caixas intactos (blend 210->186/942, Rafael 360->384 poses novas); '
            'fatorPoseRf1620261228 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos muito finos/definidos alguns, idle prep/volta parecidas, pular_volta braco alto, dash_tras le avanco, bloquear agachado prep/volta parecidas, voltas le guarda/cambaleio, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.454.0 /* TRIPLO16_SOMBRA_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 517" in g and 'versionName = "0.454.0"' in g
    GRADLE.write_text(g.replace("versionCode = 517","versionCode = 518").replace('versionName = "0.454.0"','versionName = "0.455.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.455.0/518 trocas",len(trocas))
if __name__ == "__main__": main()
