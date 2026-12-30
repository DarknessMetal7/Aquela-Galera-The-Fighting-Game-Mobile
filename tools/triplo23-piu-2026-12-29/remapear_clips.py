#!/usr/bin/env python3
"""Remapeia clips: 24 p23_* Piu substituem slot blend p_b_* (18) + referencia repetida (6) sem hit do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 18->0/942. Versao 0.528.0/code591 -> 0.529.0/code592. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_baixo_prep": (['CLIP_PIU_SOCO_BAIXO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_baixo_volta": (['CLIP_PIU_SOCO_BAIXO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rodado_esforcado_prep": (['CLIP_PIU_RODADO_ESFORCADO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rodado_esforcado_volta": (['CLIP_PIU_RODADO_ESFORCADO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rodado_curto_prep": (['CLIP_PIU_RODADO_CURTO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rodado_curto_volta": (['CLIP_PIU_RODADO_CURTO']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_prep": (['CLIP_APANHAR_AEREO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_aereo_volta": (['CLIP_APANHAR_AEREO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_agachado_prep": (['CLIP_POUSO_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pouso_agachado_volta": (['CLIP_POUSO_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_agachado_prep": (['CLIP_ENTRAR_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrar_guarda_agachado_volta": (['CLIP_ENTRAR_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_prep": (['CLIP_SAIR_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "sair_guarda_agachado_volta": (['CLIP_SAIR_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_prep": (['CLIP_CORRIDA_INICIO_PARADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "corrida_inicio_parado_volta": (['CLIP_CORRIDA_INICIO_PARADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (['CLIP_ANDAR_TRAS_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (['CLIP_ANDAR_TRAS_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "impacto_guarda_agachado_volta": (['CLIP_IMPACTO_GUARDA_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "derrota_prep": (['CLIP_DERROTA_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "derrota_volta": (['CLIP_DERROTA_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_prep": (['CLIP_IMPACTO_GUARDA_AGACHADO_PIU','CLIP_BLOQUEAR_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_agachado_volta": (['CLIP_BLOQUEAR_AGACHADO_PIU']+['CLIP_ENTRADA_PIU','CLIP_TAUNT_PIU','CLIP_VITORIA_PIU','CLIP_DERROTA_PIU','CLIP_ESQUIVA_PIU','CLIP_ROLAMENTO_PIU','CLIP_ANDAR_TRAS_PIU','CLIP_APANHAR_PIU','CLIP_BLOQUEAR_PIU','CLIP_BLOQUEAR_AGACHADO_PIU','CLIP_REC_AEREA_PIU','CLIP_IDLE_PIU','CLIP_SAIR_GUARDA_PIU'], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO23_PIU_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p23_{pose}"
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
        if not achou:
            # blend esgotado: referencia repetida sem hit no clip proprio/vizinho
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("p23_","p_b_")): continue
                    if cont[token] < 2: continue
                    pos = ini + fm.start(1)
                    if pos in usados: continue
                    esc = re.search(r'escY = ([\d.]+)f', params)
                    dist = abs(float(esc.group(1))-1) if esc else .05
                    cand.append((dist+abs(i/max(1,len(frames)-1)-frac_alvo)*.5, pos, token, cname, i))
                if cand:
                    cand.sort(); achou = cand[0]
                    ressalva = ressalva + "; referencia repetida sem hit (blend esgotado)"
                    break
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "p23_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.529.0 triplo23 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP2320261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA2320261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA2320261229(pose) ?:\n        fatorPoseP2320261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p23_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO23_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.529.0 triplo23 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO23_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO22_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO23_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.528.0" /* TRIPLO23_ALEX_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.529.0" /* TRIPLO23_PIU_2026_12_29: '
            '24 poses novas p23_* do Piu preparacao/volta de soco_baixo/rodado_esforcado/rodado_curto/apanhar_aereo/pouso_agachado/entrar_guarda_agachado/sair_guarda_agachado/corrida_inicio_parado/andar_tras/impacto_guarda_agachado/derrota/bloquear_agachado (folhas chroma magenta da opcao C cordao reto + contato triplo22, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, bone azul-branco pra tras azul detalhado cordao dourado reto centrado magro sem pato/microfone/notas) canvas 520, '
            '18 substituindo slot blend p_b_* sem hit e 6 referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 18->0/942, Piu 528->552 poses novas); '
            'fatorPoseP2320261229 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, voltas le guarda, rodado prep le chute, derrota ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.528.0 /* TRIPLO23_ALEX_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 591" in g and 'versionName = "0.528.0"' in g
    GRADLE.write_text(g.replace('versionCode = 591','versionCode = 592').replace('versionName = "0.528.0"','versionName = "0.529.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.529.0/592 trocas",len(trocas), "blend", kt.count('QuadroAnim("p_b_'))
if __name__ == "__main__": main()
