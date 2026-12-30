#!/usr/bin/env python3
"""Remapeia clips: 24 p20_* Piu substituem slot blend p_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 90->66/942.
Versao 0.495.0/code558 -> 0.496.0/code559. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "max_prep": (['CLIP_MAX_PIU', 'CLIP_TAUNT_PIU', 'CLIP_ENTRADA_PIU', 'CLIP_VIRAR_DEFESA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "max_volta": (['CLIP_MAX_PIU', 'CLIP_TAUNT_PIU', 'CLIP_ENTRADA_PIU', 'CLIP_VIRAR_DEFESA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_prep": (['CLIP_ANDAR_PIU', 'CLIP_ANDAR_INICIO_PIU', 'CLIP_ANDAR_FIM_PIU', 'CLIP_ANDAR_TRAS_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_volta": (['CLIP_ANDAR_PIU', 'CLIP_ANDAR_INICIO_PIU', 'CLIP_ANDAR_FIM_PIU', 'CLIP_ANDAR_TRAS_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_prep": (['CLIP_BLOQUEAR_PIU', 'CLIP_IMPACTO_GUARDA_PIU', 'CLIP_ENTRAR_GUARDA_PIU', 'CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_volta": (['CLIP_BLOQUEAR_PIU', 'CLIP_IMPACTO_GUARDA_PIU', 'CLIP_ENTRAR_GUARDA_PIU', 'CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_prep": (['CLIP_BLOQUEAR_AGACHADO_PIU', 'CLIP_ENTRAR_GUARDA_AGACHADO_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_PIU', 'CLIP_ENTRAR_GUARDA_AGACHADO_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (['CLIP_AGACHAR_PIU', 'CLIP_ENTRAR_GUARDA_AGACHADO_PIU', 'CLIP_BLOQUEAR_AGACHADO_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (['CLIP_AGACHAR_PIU', 'CLIP_ENTRAR_GUARDA_AGACHADO_PIU', 'CLIP_BLOQUEAR_AGACHADO_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_prep": (['CLIP_LEVANTAR_PIU', 'CLIP_CAIR_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_volta": (['CLIP_LEVANTAR_PIU', 'CLIP_CAIR_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_prep": (['CLIP_REC_AEREA_PIU', 'CLIP_APANHAR_AEREO_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_volta": (['CLIP_REC_AEREA_PIU', 'CLIP_APANHAR_AEREO_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_corrida_prep": (['CLIP_VIRAR_CORRIDA_PIU', 'CLIP_CORRER_PIU', 'CLIP_FREDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "virar_corrida_volta": (['CLIP_VIRAR_CORRIDA_PIU', 'CLIP_CORRER_PIU', 'CLIP_FREDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_prep": (['CLIP_DESCER_DEFESA_PIU', 'CLIP_SAIR_GUARDA_PIU', 'CLIP_IDLE_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "descer_defesa_volta": (['CLIP_DESCER_DEFESA_PIU', 'CLIP_SAIR_GUARDA_PIU', 'CLIP_IDLE_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_prep": (['CLIP_SUBIR_DEFESA_PIU', 'CLIP_ENTRAR_GUARDA_PIU', 'CLIP_BLOQUEAR_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "subir_defesa_volta": (['CLIP_SUBIR_DEFESA_PIU', 'CLIP_ENTRAR_GUARDA_PIU', 'CLIP_BLOQUEAR_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_prep": (['CLIP_POUSO_CORRIDA_PIU', 'CLIP_CORRER_PIU', 'CLIP_FREDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_corrida_volta": (['CLIP_POUSO_CORRIDA_PIU', 'CLIP_CORRER_PIU', 'CLIP_FREDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_prep": (['CLIP_SAIR_GUARDA_AGACHADO_PIU', 'CLIP_BLOQUEAR_AGACHADO_PIU', 'CLIP_AGACHAR_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_volta": (['CLIP_SAIR_GUARDA_AGACHADO_PIU', 'CLIP_BLOQUEAR_AGACHADO_PIU', 'CLIP_AGACHAR_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO20_PIU_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p20_{pose}"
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
    linhas = "\n".join(f'        "p20_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.496.0 triplo20 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP2020261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA2020261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA2020261228(pose) ?:\n        fatorPoseP2020261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p20_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO20_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.496.0 triplo20 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO20_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO19_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO20_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.495.0" /* TRIPLO20_ALEX_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.496.0" /* TRIPLO20_PIU_2026_12_28: '
            '24 poses novas p20_* do Piu preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado (folhas chroma magenta da opcao C cordao reto + contato triplo19, bone azul-branco pra tras azul detalhado cordao dourado reto centrado magro sem pato/microfone/notas, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 145->121/942, Alex 456->480 poses novas); '
            'fatorPoseP2020261228 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao com medalhao nem sempre reto, max aura grande nos pes, virar_corrida volta de costas, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.495.0 /* TRIPLO20_ALEX_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 558" in g and 'versionName = "0.495.0"' in g
    GRADLE.write_text(g.replace('versionCode = 558','versionCode = 559').replace('versionName = "0.495.0"','versionName = "0.496.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.496.0/559 trocas",len(trocas))
if __name__ == "__main__": main()
