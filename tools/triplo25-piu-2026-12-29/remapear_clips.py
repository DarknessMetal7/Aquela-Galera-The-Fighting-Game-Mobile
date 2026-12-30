#!/usr/bin/env python3
"""Remapeia clips: 24 p25_* Piu substituem referencia repetida sem hit (derivados zerados)
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 0->0/942.
Versao 0.550.0/code613 -> 0.551.0/code614. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "soco_baixo_meio": (["CLIP_PIU_SOCO_BAIXO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.47, "meio/saida/preparacao/volta sem hit"),
 "soco_baixo_saida": (["CLIP_PIU_SOCO_BAIXO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.9, "meio/saida/preparacao/volta sem hit"),
 "soco_aereo_subida": (["CLIP_PIU_SOCO_AEREO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.25, "meio/saida/preparacao/volta sem hit"),
 "soco_aereo_descida": (["CLIP_PIU_SOCO_AEREO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.75, "meio/saida/preparacao/volta sem hit"),
 "chute_aereo_subida": (["CLIP_PIU_CHUTE_AEREO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.25, "meio/saida/preparacao/volta sem hit"),
 "chute_aereo_descida": (["CLIP_PIU_CHUTE_AEREO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.75, "meio/saida/preparacao/volta sem hit"),
 "empurrao_cd_prep": (["CLIP_PIU_EMPURRAO_CD"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.15, "meio/saida/preparacao/volta sem hit"),
 "empurrao_cd_volta": (["CLIP_PIU_EMPURRAO_CD"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.9, "meio/saida/preparacao/volta sem hit"),
 "rodado_forte_prep": (["CLIP_PIU_RODADO_FORTE"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.15, "meio/saida/preparacao/volta sem hit"),
 "rodado_forte_volta": (["CLIP_PIU_RODADO_FORTE"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.9, "meio/saida/preparacao/volta sem hit"),
 "esforco_prep": (["CLIP_PIU_ESFORCO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.15, "meio/saida/preparacao/volta sem hit"),
 "esforco_volta": (["CLIP_PIU_ESFORCO"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.9, "meio/saida/preparacao/volta sem hit"),
 "beat_final_prep": (["CLIP_PIU_BEAT_FINAL"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.1, "meio/saida/preparacao/volta sem hit"),
 "beat_final_volta": (["CLIP_PIU_BEAT_FINAL"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.92, "meio/saida/preparacao/volta sem hit"),
 "apanhar_meio": (["CLIP_APANHAR_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "tonto_balanco": (["CLIP_TONTO_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "cair_meio": (["CLIP_CAIR_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.42, "meio/saida/preparacao/volta sem hit"),
 "rec_aerea_meio": (["CLIP_REC_AEREA_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "virar_agachado_meio": (["CLIP_VIRAR_AGACHADO_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "pouso_andar_meio": (["CLIP_POUSO_ANDAR_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.42, "meio/saida/preparacao/volta sem hit"),
 "pouso_agachado_meio": (["CLIP_POUSO_AGACHADO_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "corrida_inicio_meio": (["CLIP_CORRIDA_INICIO_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.5, "meio/saida/preparacao/volta sem hit"),
 "andar_tras_meio": (["CLIP_ANDAR_TRAS_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.3, "meio/saida/preparacao/volta sem hit"),
 "impacto_guarda_agachado_meio": (["CLIP_IMPACTO_GUARDA_AGACHADO_PIU"]+["CLIP_ENTRADA_PIU","CLIP_TAUNT_PIU","CLIP_VITORIA_PIU","CLIP_DERROTA_PIU","CLIP_ESQUIVA_PIU","CLIP_ROLAMENTO_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_APANHAR_PIU","CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_REC_AEREA_PIU","CLIP_IDLE_PIU","CLIP_SAIR_GUARDA_PIU"], 0.35, "meio/saida/preparacao/volta sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO25_PIU_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p25_{pose}"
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
            from collections import Counter
            for cname in candidatos:
                if cname not in clips: continue
                ini, fim = clips[cname]
                frames = list(frame_re.finditer(kt[ini:fim]))
                cont = Counter(fm.group(1) for fm in frames)
                cand = []
                for i, fm in enumerate(frames):
                    token, params = fm.group(1), fm.group(3)
                    if "hit" in params or token.startswith(("p25_","p_b_")): continue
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
    linhas = "\n".join(f'        "p25_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.551.0 triplo25 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP2520261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA2520261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA2520261229(pose) ?:\n        fatorPoseP2520261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p25_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO25_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.551.0 triplo25 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO25_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO24_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO25_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.550.0" /* TRIPLO25_ALEX_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.551.0" /* TRIPLO25_PIU_2026_12_29: '
            '24 poses novas p25_* do Piu meio/saida/subida/descida/preparacao/volta de soco_baixo/soco_aereo/chute_aereo/empurrao_cd/rodado_forte/esforco/beat_final/apanhar/tonto/cair/rec_aerea/virar_agachado/pouso_andar/pouso_agachado/corrida_inicio/andar_tras/impacto_guarda_agachado (folhas chroma magenta da opcao C cordao reto + contato triplo24, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, bone azul-branco pra tras azul detalhado cordao dourado reto centrado magro sem pato/microfone/notas) canvas 520, '
            'cada uma substituindo referencia repetida sem hit (derivados zerados) do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 0->0/942, Piu 576->600 poses novas); '
            'fatorPoseP2520261229 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, beat_final aura azul nos pes, tonto espirais, impacto rosto coberto, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.550.0 /* TRIPLO25_ALEX_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 613" in g and 'versionName = "0.550.0"' in g
    GRADLE.write_text(g.replace("versionCode = 613","versionCode = 614").replace('versionName = "0.550.0"','versionName = "0.551.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.551.0/614 trocas",len(trocas))
if __name__ == "__main__": main()
