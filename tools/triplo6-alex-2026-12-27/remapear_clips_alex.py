#!/usr/bin/env python3
"""Remapeia clips: 24 a6_* Alex substituem slot blend a_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 437->413/918.
Versao 0.316.0/379 -> 0.317.0/380. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "idle_quicando_guarda": (["CLIP_IDLE_ALEX"], 0.5, ""),
 "bloquear_antebracos_cruzados": (["CLIP_BLOQUEAR_ALEX"], 0.5, ""),
 "bloquear_agachado_guarda_baixa": (["CLIP_BLOQUEAR_AGACHADO_ALEX"], 0.5, ""),
 "agachar_descendo_maos": (["CLIP_AGACHAR_ALEX"], 0.5, ""),
 "impacto_guarda_recuo_faisca": (["CLIP_IMPACTO_GUARDA_ALEX"], 0.5, "faisca"),
 "impacto_guarda_agachado_cabeca": (["CLIP_IMPACTO_GUARDA_AGACHADO_ALEX"], 0.5, "faisca cabeca baixa"),
 "apanhar_barriga_recuo": (["CLIP_APANHAR_ALEX"], 0.5, "aereo faisca"),
 "apanhar_aereo_arqueado_costas": (["CLIP_APANHAR_AEREO_ALEX"], 0.5, "costas faisca"),
 "soco_baixo_esticado": (["CLIP_ALEX_SOCO_BAIXO"], 0.5, ""),
 "soco_aereo_descendo": (["CLIP_ALEX_SOCO_AEREO"], 0.5, "aereo"),
 "chute_aereo_esticado": (["CLIP_ALEX_CHUTE_AEREO"], 0.5, ""),
 "dash_tras_passo_rapido": (["CLIP_DASH_TRAS_ALEX"], 0.5, "aereo inclinado"),
 "virar_passo_costas": (["CLIP_VIRAR_ALEX"], 0.5, "costas"),
 "virar_agachado_passo": (["CLIP_VIRAR_AGACHADO_ALEX"], 0.5, ""),
 "pouso_joelhos_dobrados": (["CLIP_POUSO_ALEX"], 0.5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_ALEX"], 0.5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_ALEX"], 0.5, ""),
 "sair_guarda_relaxado": (["CLIP_SAIR_GUARDA_ALEX"], 0.5, ""),
 "subir_agachar_joelho": (["CLIP_SUBIR_ALEX"], 0.5, "joelho no chao"),
 "descer_agachar_inclinado": (["CLIP_DESCER_ALEX"], 0.5, ""),
 "dash_frente_avanco": (["CLIP_DASH_FRENTE_ALEX"], 0.5, ""),
 "freada_derrapagem_recuo": (["CLIP_FREDA_ALEX"], 0.5, ""),
 "corte_costas_prep_torcao": (["CLIP_ALEX_CORTE_COSTAS"], 0.5, ""),
 "soco_preciso_prep_torcao": (["CLIP_ALEX_SOCO_PRECISO"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO6_ALEX_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a6_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a6_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.317.0 triplo6 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA6Alex20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN6Nuscas20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseN6Nuscas20261227(pose) ?:\n        fatorPoseA6Alex20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a6_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO5_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.317.0 triplo6 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO6_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO5_ALEX"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO6_ALEX" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.316.0" /* TRIPLO6_NUSCAS_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.317.0" /* TRIPLO6_ALEX_2026_12_27: '
            '24 poses novas a6_* do Alex Freire (folhas chroma magenta da folha D aprovada '
            '+ contato triplo5, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend a_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 437->413/918, Alex 168->192 poses novas); '
            'fatorPoseA6Alex20261227 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas sorriso largo, impacto faisca, virar costas, dash rastros azuis, freada poeira grande, subir mao no chao, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.316.0 /* TRIPLO6_NUSCAS_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 379" in g and 'versionName = "0.316.0"' in g
    GRADLE.write_text(g.replace("versionCode = 379","versionCode = 380").replace('versionName = "0.316.0"','versionName = "0.317.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.317.0/380 trocas",len(trocas))
if __name__ == "__main__": main()
