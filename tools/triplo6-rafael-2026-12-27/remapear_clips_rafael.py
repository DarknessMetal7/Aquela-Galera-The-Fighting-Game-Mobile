#!/usr/bin/env python3
"""Remapeia clips: 24 rf6_* Rafael substituem slot blend r2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 414->390/918.
Versao 0.320.0/383 -> 0.321.0/384. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {'idle_cambaleio_lateral': (['CLIP_IDLE_RAFAEL'], 0.5, 'cabeca tombada'), 'bloquear_palmas': (['CLIP_BLOQUEAR_RAFAEL'], 0.5, 'palmas abertas'), 'bloquear_agachado_palmas': (['CLIP_BLOQUEAR_AGACHADO_RAFAEL'], 0.5, 'palmas abertas'), 'agachar_apoiando_joelho': (['CLIP_AGACHAR_RAFAEL'], 0.5, ''), 'impacto_guarda_escorrega': (['CLIP_IMPACTO_GUARDA_RAFAEL'], 0.5, 'cabeca tras'), 'impacto_agachado_recua': (['CLIP_IMPACTO_GUARDA_AGACHADO_RAFAEL'], 0.5, 'le guarda agachada'), 'apanhar_tronco_gira': (['CLIP_APANHAR_RAFAEL'], 0.5, 'le aereo'), 'apanhar_aereo_caindo': (['CLIP_APANHAR_AEREO_RAFAEL'], 0.5, ''), 'soco_baixo_girando': (['CLIP_SOCO_BAIXO_RAFAEL'], 0.5, ''), 'soco_aereo_mergulho': (['CLIP_SOCO_AEREO_RAFAEL'], 0.65, 'mergulho'), 'chute_aereo_girando': (['CLIP_CHUTE_AEREO_RAFAEL'], 0.65, ''), 'dash_tras_escorrega': (['CLIP_DASH_TRAS_RAFAEL'], 0.5, 'aereo horizontal'), 'virar_passo_lateral': (['CLIP_VIRAR_RAFAEL'], 0.5, ''), 'virar_agachado_passo': (['CLIP_VIRAR_AGACHADO_RAFAEL'], 0.5, 'mao chao'), 'pouso_escorregando': (['CLIP_POUSO_RAFAEL'], 0.5, 'aereo'), 'pouso_agachado_apoio': (['CLIP_POUSO_AGACHADO_RAFAEL'], 0.5, 'mao chao'), 'entrar_guarda_cambaleio': (['CLIP_ENTRAR_GUARDA_RAFAEL'], 0.5, ''), 'sair_guarda_cambaleio': (['CLIP_SAIR_GUARDA_RAFAEL'], 0.5, 'relaxado'), 'subir_cambaleio': (['CLIP_SUBIR_RAFAEL'], 0.5, 'vizinho descer'), 'descer_cambaleio': (['CLIP_DESCER_RAFAEL'], 0.5, 'vizinho subir'), 'dash_frente_mergulho': (['CLIP_DASH_FRENTE_RAFAEL'], 0.5, ''), 'freada_cambaleio': (['CLIP_FREDA_RAFAEL'], 0.5, 'bracos abertos'), 'especial_prep_giro': (['CLIP_ESPECIAL_RAFAEL'], 0.35, 'prep'), 'super_prep_cambaleio': (['CLIP_SUPER_RAFAEL'], 0.35, 'prep cabeca tras')}
def main():
    kt = KT.read_text()
    if "TRIPLO6_RAFAEL_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"rf6_{pose}"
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
    linhas = "\n".join(f'        "rf6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.321.0 triplo6 Rafael: canvas 520 pes na base\n"
           "    private fun fatorPoseRf6Rafael20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseSo6Sombra20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseSo6Sombra20261227(pose) ?:\n        fatorPoseRf6Rafael20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"rf6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_RAFAEL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.321.0 triplo6 Rafael (so rafael; Sombra copia le a pasta rafael)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_RAFAEL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO5_RAFAEL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO6_RAFAEL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.320.0" /* TRIPLO6_SOMBRA_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.321.0" /* TRIPLO6_RAFAEL_2026_12_27: '
            '24 poses novas rf6_* do Rafael Magrao (folhas chroma magenta da direcao aprovada 2026-12-24 '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend r2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 414->390/918, Rafael 168->192 poses novas); '
            'fatorPoseRf6Rafael20261227 1.1818f, preload so rafael, Sombra sem duplicar; '
            'ressalvas bloquear palmas abertas, impacto cabeca tras, apanhar le aereo, dash tras aereo horizontal, pouso aereo, subir/descer vizinhos, freada bracos abertos, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.320.0 /* TRIPLO6_SOMBRA_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 383" in g and 'versionName = "0.320.0"' in g
    GRADLE.write_text(g.replace("versionCode = 383","versionCode = 384").replace('versionName = "0.320.0"','versionName = "0.321.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.321.0/384 trocas",len(trocas))
if __name__ == "__main__": main()
