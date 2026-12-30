#!/usr/bin/env python3
"""Remapeia clips: 24 gl7_* Gil substituem slot blend g2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 365->341/918.
Versao 0.332.0/395 -> 0.333.0/396. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {'entrada_cabelo': (['CLIP_ENTRADA_GIL'], 0.5, ''), 'taunt_chamando': (['CLIP_TAUNT_GIL'], 0.5, 'gesto chamando'), 'vitoria_bracos_alto': (['CLIP_VITORIA_GIL'], 0.5, ''), 'tonto_maos_cabeca': (['CLIP_TONTO_GIL'], 0.5, 'maos na cabeca'), 'derrota_joelhos': (['CLIP_DERROTA_GIL'], 0.5, 'rosto escondido'), 'andar_passo': (['CLIP_ANDAR_GIL'], 0.5, ''), 'andar_tras_passo': (['CLIP_ANDAR_TRAS_GIL'], 0.5, 'le andar frente'), 'correr_cabelo': (['CLIP_CORRER_GIL'], 0.5, ''), 'pular_joelhos': (['CLIP_PULAR_GIL'], 0.5, ''), 'rolamento_ombro': (['CLIP_ROLAMENTO_GIL'], 0.5, 'bola rosto escondido'), 'esquiva_recuo': (['CLIP_ESQUIVA_GIL'], 0.5, 'le recuo'), 'cair_costas': (['CLIP_CAIR_GIL'], 0.5, 'horizontal'), 'levantar_apoio': (['CLIP_LEVANTAR_GIL'], 0.5, ''), 'rec_aerea_giro': (['CLIP_REC_AEREA_GIL'], 0.5, ''), 'max_carga': (['CLIP_MAX_GIL'], 0.5, 'aura roxa pes'), 'dash_frente_baixo': (['CLIP_CORRER_GIL'], 0.5, 'dash frente sem blend, slot correr'), 'virar_passo': (['CLIP_VIRAR_GIL'], 0.5, ''), 'freada_derrapagem': (['CLIP_FREDA_GIL'], 0.5, 'le apanhar'), 'rasteira_prep': (['CLIP_RASTEIRA_GIL'], 0.35, 'prep'), 'soco_prep': (['CLIP_SOCO_GIL'], 0.35, 'prep'), 'chute_prep': (['CLIP_CHUTE_GIL'], 0.35, 'prep joelho alto'), 'empurrao_cd_prep': (['CLIP_EMPURRAO_CD_GIL'], 0.35, 'prep ombro'), 'recuo_prep': (['CLIP_RECUO_GIL'], 0.35, 'prep'), 'forte_prep': (['CLIP_FORTE_GIL'], 0.35, 'prep')}
def main():
    kt = KT.read_text()
    if "TRIPLO7_GIL_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl7_{pose}"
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
        if not achou: raise SystemExit(f"SEM SLOT {pose}")
        _, pos, token, cname, idx = achou; usados.add(pos)
        trocas.append((pos, token, alvo, cname, idx, ressalva))
    for pos, token, alvo, *_ in sorted(trocas, reverse=True):
        assert kt[pos:pos+len(token)] == token
        kt = kt[:pos]+alvo+kt[pos+len(token):]
    poses = [i["pose"] for i in MAN["poses"]]
    linhas = "\n".join(f'        "gl7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.333.0 triplo7 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl7Gil20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf7Rafael20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseRf7Rafael20261227(pose) ?:\n        fatorPoseGl7Gil20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.333.0 triplo7 Gil (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload gil
    ramo = "POSES_PRELOAD_TRIPLO6_GIL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO7_GIL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.332.0" /* TRIPLO7_RAFAEL_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.333.0" /* TRIPLO7_GIL_2026_12_27: '
            '24 poses novas gl7_* do Gil Kurtinho (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend g2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 365->341/918, Gil 192->216 poses novas); '
            'fatorPoseGl7Gil20261227 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bracos definidos, cabelo voando grande, tonto maos na cabeca, derrota rosto escondido, andar-tras le andar frente, rolamento bola, MAX aura roxa nos pes, freada le apanhar, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.332.0 /* TRIPLO7_RAFAEL_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 395" in g and 'versionName = "0.332.0"' in g
    GRADLE.write_text(g.replace("versionCode = 395","versionCode = 396").replace('versionName = "0.332.0"','versionName = "0.333.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.333.0/396 trocas",len(trocas))
if __name__ == "__main__": main()
