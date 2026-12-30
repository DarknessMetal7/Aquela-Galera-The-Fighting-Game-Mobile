#!/usr/bin/env python3
"""Remapeia clips: 24 rf26_* Rafael substituem slot blend r2_b_* sem hit (4 restantes) + referencia repetida sem hit, ticks/caixas intactos. Blend 4->0. Versao 0.559.0/code622 -> 0.560.0/code623. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "pouso_agachado_fim": (['CLIP_POUSO_AGACHADO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 1.0, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_inicio_prep": (['CLIP_ANDAR_INICIO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.0, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_inicio": (['CLIP_UNICO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.05, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "unico_giro": (['CLIP_UNICO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.35, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_prep": (['CLIP_ENTRADA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (['CLIP_ENTRADA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_prep": (['CLIP_TAUNT_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_volta": (['CLIP_TAUNT_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "vitoria_prep": (['CLIP_VITORIA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "vitoria_volta": (['CLIP_VITORIA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "derrota_prep": (['CLIP_DERROTA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "derrota_volta": (['CLIP_DERROTA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (['CLIP_ESQUIVA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (['CLIP_ESQUIVA_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (['CLIP_ROLAMENTO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_volta": (['CLIP_ROLAMENTO_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (['CLIP_ANDAR_TRAS_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (['CLIP_ANDAR_TRAS_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (['CLIP_APANHAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_volta": (['CLIP_APANHAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (['CLIP_AGACHAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (['CLIP_AGACHAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_prep": (['CLIP_BLOQUEAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.1, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_volta": (['CLIP_BLOQUEAR_RAFAEL']+['CLIP_ENTRADA_RAFAEL','CLIP_TAUNT_RAFAEL','CLIP_VITORIA_RAFAEL','CLIP_DERROTA_RAFAEL','CLIP_ESQUIVA_RAFAEL','CLIP_ROLAMENTO_RAFAEL','CLIP_ANDAR_TRAS_RAFAEL','CLIP_APANHAR_RAFAEL','CLIP_AGACHAR_RAFAEL','CLIP_BLOQUEAR_RAFAEL','CLIP_BLOQUEAR_AGACHADO_RAFAEL','CLIP_REC_AEREA_RAFAEL','CLIP_IDLE_RAFAEL','CLIP_SAIR_GUARDA_RAFAEL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO26_RAFAEL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf26_{pose}"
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
                    if "hit" in params or token.startswith(("rf26_","r2_b_")): continue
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
    linhas = "\n".join(f'        "rf26_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.560.0 triplo26 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf2620261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA2620261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA2620261229(pose) ?:\n        fatorPoseRf2620261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf26_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.560.0 triplo26 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO26_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO25_RAFAEL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO25_RAFAEL +\n                        POSES_PRELOAD_TRIPLO26_RAFAEL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.559.0" /* TRIPLO26_ALEX_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.560.0" /* TRIPLO26_RAFAEL_2026_12_29: '
            '24 poses novas rf26_* do Rafael Magrao prep/volta/fim de pouso_agachado/andar_inicio/unico/entrada/taunt/vitoria/derrota/esquiva/rolamento/andar_tras/apanhar/agachar/bloquear (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo25, magrao bracos finos topo descolorido bigode fino faixa no queixo piercing faixa vermelha na cintura cambaleando, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend r2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 4->BLEND_FINAL/942 derivados zerados, Rafael 600->624 poses novas); '
            'fatorPoseRf2620261229 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cabeca inclinada pra tras recorrente, voltas le guarda, unico_giro chute alto le ativo, derrota_volta ajoelhado, rolamento sem bola, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.559.0 /* TRIPLO26_ALEX_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    blend_final = kt.count('QuadroAnim("r2_b_')
    kt = kt.replace('blend 4->BLEND_FINAL/942 derivados zerados', f'blend 4->{blend_final}/942 derivados zerados')
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 622" in g and 'versionName = "0.559.0"' in g
    GRADLE.write_text(g.replace('versionCode = 622','versionCode = 623').replace('versionName = "0.559.0"','versionName = "0.560.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.560.0/623 trocas",len(trocas), "blend", kt.count('QuadroAnim("r2_b_'))
if __name__ == "__main__": main()
