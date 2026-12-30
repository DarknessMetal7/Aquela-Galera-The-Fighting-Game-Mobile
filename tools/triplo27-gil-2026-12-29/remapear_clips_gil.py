#!/usr/bin/env python3
"""Remapeia clips: 24 gl27_* Rafael substituem referencia repetida sem hit (derivados zerados), ticks/caixas intactos. Blend 0. Versao 0.568.0/code631 -> 0.569.0/code632. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_prep": (['CLIP_SOCO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_volta": (['CLIP_SOCO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_prep": (['CLIP_CHUTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_volta": (['CLIP_CHUTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "especial_prep": (['CLIP_ESPECIAL_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "especial_volta": (['CLIP_ESPECIAL_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rasteira_prep": (['CLIP_RASTEIRA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "rasteira_volta": (['CLIP_RASTEIRA_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_baixo_prep": (['CLIP_SOCO_BAIXO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_baixo_volta": (['CLIP_SOCO_BAIXO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "forte_prep": (['CLIP_FORTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "forte_volta": (['CLIP_FORTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "recuo_prep": (['CLIP_RECUO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "recuo_volta": (['CLIP_RECUO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "super_prep": (['CLIP_SUPER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "super_volta": (['CLIP_SUPER_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "empurrao_cd_prep": (['CLIP_EMPURRAO_CD_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "empurrao_cd_volta": (['CLIP_EMPURRAO_CD_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_aereo_prep": (['CLIP_SOCO_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "soco_aereo_volta": (['CLIP_SOCO_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_prep": (['CLIP_CHUTE_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "chute_aereo_volta": (['CLIP_CHUTE_AEREO_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "frente_prep": (['CLIP_FRENTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.15, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
 "frente_volta": (['CLIP_FRENTE_GIL']+['CLIP_ENTRADA_GIL','CLIP_TAUNT_GIL','CLIP_VITORIA_GIL','CLIP_DERROTA_GIL','CLIP_ESQUIVA_GIL','CLIP_ROLAMENTO_GIL','CLIP_ANDAR_TRAS_GIL','CLIP_APANHAR_GIL','CLIP_AGACHAR_GIL','CLIP_BLOQUEAR_GIL','CLIP_BLOQUEAR_AGACHADO_GIL','CLIP_REC_AEREA_GIL','CLIP_IDLE_GIL','CLIP_SAIR_GUARDA_GIL'], 0.9, "prep/volta sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO27_GIL_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl27_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("g2_b_") or "hit" in params: continue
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
                    if "hit" in params or token.startswith(("gl27_","g2_b_")): continue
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
    linhas = "\n".join(f'        "gl27_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.569.0 triplo27 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl2720261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf2720261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseRf2720261229(pose) ?:\n        fatorPoseGl2720261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl27_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.569.0 triplo27 Gil (so gil; Sombra copia le a pasta gil)\n"
                    f"    private val POSES_PRELOAD_TRIPLO27_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO25_GIL\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO25_GIL +\n                        POSES_PRELOAD_TRIPLO27_GIL\n", 1)
    velho = 'private val VERSAO_JOGO = "0.568.0" /* TRIPLO27_RAFAEL_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.569.0" /* TRIPLO27_GIL_2026_12_29: '
            '24 poses novas gl27_* do Gil Kurtinho prep/volta de soco/chute/especial/rasteira/soco_baixo/forte/recuo/super/empurrao_cd/soco_aereo/chute_aereo/frente (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo25, cabelao castanho ondulado bigode cavanhaque barba curta tatuagens camiseta cinza-escuro corrente prateada cargo preta magro, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo referencia repetida sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0/942 derivados zerados, Gil 600->624 poses novas); '
            'fatorPoseGl2720261229 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, especial/super aura roxa grande, recuo cabeca pra tras, aereos no ar, empurrao_volta le andar, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.568.0 /* TRIPLO27_RAFAEL_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 631" in g and 'versionName = "0.568.0"' in g
    GRADLE.write_text(g.replace('versionCode = 631','versionCode = 632').replace('versionName = "0.568.0"','versionName = "0.569.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.569.0/632 trocas",len(trocas), "blend", kt.count('QuadroAnim("g2_b_'))
if __name__ == "__main__": main()
