#!/usr/bin/env python3
"""Remapeia clips: 24 j6_* Jao substituem slot blend j2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 386->362/918.
Versao 0.322.0/385 -> 0.323.0/386. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {'idle_quicando_gorro': (['CLIP_IDLE_JAO'], 0.5, ''), 'bloquear_antebracos': (['CLIP_BLOQUEAR_JAO'], 0.5, 'antebracos'), 'bloquear_agachado_antebracos': (['CLIP_BLOQUEAR_AGACHADO_JAO'], 0.5, 'antebracos'), 'agachar_mao_joelho': (['CLIP_AGACHAR_JAO'], 0.5, ''), 'impacto_guarda_recua': (['CLIP_IMPACTO_GUARDA_JAO'], 0.5, 'cabeca tras'), 'impacto_agachado_recua': (['CLIP_IMPACTO_GUARDA_AGACHADO_JAO'], 0.5, 'cabeca baixa'), 'apanhar_tronco_gira': (['CLIP_APANHAR_JAO'], 0.5, 'cabeca tras bracos abertos'), 'apanhar_aereo_caindo': (['CLIP_APANHAR_AEREO_JAO'], 0.5, 'caindo costas'), 'soco_baixo_estendido': (['CLIP_SOCO_BAIXO_JAO'], 0.5, 'le medio'), 'soco_aereo_mergulho': (['CLIP_SOCO_AEREO_JAO'], 0.65, 'mergulho'), 'chute_aereo_estendido': (['CLIP_CHUTE_AEREO_JAO'], 0.65, ''), 'dash_tras_salto': (['CLIP_DASH_TRAS_JAO'], 0.5, 'le queda inclinado'), 'virar_passo_lateral': (['CLIP_VIRAR_JAO'], 0.5, 'costas'), 'virar_agachado_joelho': (['CLIP_VIRAR_AGACHADO_JAO'], 0.5, 'costas joelho chao'), 'pouso_joelhos': (['CLIP_POUSO_JAO'], 0.5, 'joelhos dobrados'), 'pouso_agachado_mao_chao': (['CLIP_POUSO_AGACHADO_JAO'], 0.5, 'mao chao joelho chao'), 'entrar_guarda_passo': (['CLIP_ENTRAR_GUARDA_JAO'], 0.5, ''), 'sair_guarda_passo': (['CLIP_SAIR_GUARDA_JAO'], 0.5, 'relaxado'), 'subir_guarda': (['CLIP_SUBIR_JAO'], 0.5, 'vizinho descer'), 'descer_agachando': (['CLIP_DESCER_JAO'], 0.5, 'vizinho subir'), 'dash_frente_mergulho': (['CLIP_DASH_FRENTE_JAO', 'CLIP_CORRER_JAO'], 0.5, 'aereo corrida'), 'freada_corrida': (['CLIP_FREDA_JAO'], 0.5, 'le corrida sem poeira'), 'especial_prep_giro': (['CLIP_ESPECIAL_JAO'], 0.35, 'prep'), 'super_prep_agachado': (['CLIP_SUPER_JAO'], 0.35, 'prep cabeca baixa')}
def main():
    kt = KT.read_text()
    if "TRIPLO6_JAO_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j6_{pose}"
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
    linhas = "\n".join(f'        "j6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.323.0 triplo6 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ6Jao20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl6Gil20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseGl6Gil20261227(pose) ?:\n        fatorPoseJ6Jao20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.323.0 triplo6 Jao (so joao; Sombra copia le a pasta joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO5_JAO"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO6_JAO" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.322.0" /* TRIPLO6_GIL_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.323.0" /* TRIPLO6_JAO_2026_12_27: '
            '24 poses novas j6_* do Jao Sequela (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend j2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 386->362/918, Jao 168->192 poses novas); '
            'fatorPoseJ6Jao20261227 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas bracos definidos, impacto cabeca tras, soco_baixo le medio, dash tras le queda, virar costas, pouso joelho chao, freada le corrida, subir/descer vizinhos, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.322.0 /* TRIPLO6_GIL_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 385" in g and 'versionName = "0.322.0"' in g
    GRADLE.write_text(g.replace("versionCode = 385","versionCode = 386").replace('versionName = "0.322.0"','versionName = "0.323.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.323.0/386 trocas",len(trocas))
if __name__ == "__main__": main()
