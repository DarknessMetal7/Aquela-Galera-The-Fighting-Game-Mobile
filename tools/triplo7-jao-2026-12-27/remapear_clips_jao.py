#!/usr/bin/env python3
"""Remapeia clips: 24 j7_* Jao substituem slot blend j2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 362->338/918.
Versao 0.333.0/396 -> 0.334.0/397. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {'entrada_gorro': (['CLIP_ENTRADA_JAO'], 0.5, ''), 'taunt_chamando': (['CLIP_TAUNT_JAO'], 0.5, 'gesto chamando'), 'vitoria_bracos_alto': (['CLIP_VITORIA_JAO'], 0.5, ''), 'tonto_maos_cabeca': (['CLIP_TONTO_JAO'], 0.5, 'maos na cabeca'), 'derrota_joelhos': (['CLIP_DERROTA_JAO'], 0.5, 'rosto parcial'), 'andar_passo': (['CLIP_ANDAR_JAO'], 0.5, ''), 'andar_tras_passo': (['CLIP_ANDAR_TRAS_JAO'], 0.5, 'le guarda'), 'correr_passo': (['CLIP_CORRER_JAO'], 0.5, ''), 'pular_joelhos': (['CLIP_PULAR_JAO'], 0.5, ''), 'rolamento_ombro': (['CLIP_ROLAMENTO_JAO'], 0.5, 'bola rosto escondido'), 'esquiva_recuo': (['CLIP_ESQUIVA_JAO'], 0.5, 'le recuo'), 'cair_costas': (['CLIP_CAIR_JAO'], 0.5, 'horizontal'), 'levantar_apoio': (['CLIP_LEVANTAR_JAO'], 0.5, ''), 'rec_aerea_giro': (['CLIP_REC_AEREA_JAO'], 0.5, ''), 'max_carga': (['CLIP_MAX_JAO'], 0.5, 'aura roxa pes'), 'dash_frente_baixo': (['CLIP_CORRER_JAO'], 0.5, 'dash frente sem blend, slot correr'), 'virar_passo': (['CLIP_VIRAR_JAO'], 0.5, ''), 'freada_derrapagem': (['CLIP_FREDA_JAO'], 0.5, 'sem poeira le recuo'), 'rasteira_prep': (['CLIP_RASTEIRA_JAO'], 0.35, 'prep'), 'soco_prep': (['CLIP_SOCO_JAO'], 0.35, 'prep'), 'chute_prep': (['CLIP_CHUTE_JAO'], 0.35, 'prep joelho alto'), 'empurrao_cd_prep': (['CLIP_EMPURRAO_CD_JAO'], 0.35, 'prep ombro'), 'recuo_prep': (['CLIP_RECUO_JAO'], 0.35, 'prep'), 'forte_prep': (['CLIP_FORTE_JAO'], 0.35, 'prep')}
def main():
    kt = KT.read_text()
    if "TRIPLO7_JAO_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j7_{pose}"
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
    linhas = "\n".join(f'        "j7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.334.0 triplo7 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ7Jao20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl7Gil20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseGl7Gil20261227(pose) ?:\n        fatorPoseJ7Jao20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.334.0 triplo7 Jao (so joao; Sombra copia le a pasta joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload jao
    ramo = "POSES_PRELOAD_TRIPLO6_JAO"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO7_JAO" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.333.0" /* TRIPLO7_GIL_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.334.0" /* TRIPLO7_JAO_2026_12_27: '
            '24 poses novas j7_* do Jao Sequela (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend j2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 362->338/918, Jao 192->216 poses novas); '
            'fatorPoseJ7Jao20261227 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aponta dedo, tonto maos na cabeca, andar-tras le guarda, rolamento bola rosto escondido, esquiva le recuo, cair horizontal, MAX aura roxa nos pes, virar costas, freada sem poeira, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.333.0 /* TRIPLO7_GIL_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 396" in g and 'versionName = "0.333.0"' in g
    GRADLE.write_text(g.replace("versionCode = 396","versionCode = 397").replace('versionName = "0.333.0"','versionName = "0.334.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.334.0/397 trocas",len(trocas))
if __name__ == "__main__": main()
