#!/usr/bin/env python3
"""Remapeia clips: 24 p4_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 436->412/918.
Versao 0.295.0/358 -> 0.296.0/359. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_bracos_cruzados": (["CLIP_BLOQUEAR_PIU"], .5, ""),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_PIU"], .5, ""),
 "agachar_descendo": (["CLIP_AGACHAR_PIU"], .6, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_PIU"], .5, "bracos altos"),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_PIU"], .5, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_PIU"], .5, "aereo"),
 "soco_esforcado_prep": (["CLIP_PIU_SOCO_ESFORCADO"], .3, "ativa sem hit"),
 "soco_baixo_esticado": (["CLIP_PIU_SOCO_BAIXO"], .5, "ativa sem hit; le soco medio"),
 "soco_aereo_descendo": (["CLIP_PIU_SOCO_AEREO"], .5, "ativa sem hit; aereo"),
 "rodado_esforcado_prep": (["CLIP_PIU_RODADO_ESFORCADO"], .3, "ativa sem hit; agachado aereo"),
 "chute_rodado_prep": (["CLIP_PIU_CHUTE_RODADO"], .3, "ativa sem hit"),
 "beat_final_saida": (["CLIP_PIU_BEAT_FINAL"], .85, "ativa sem hit; palmas abertas"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_PIU"], .5, "aereo inclinado"),
 "dash_frente_ombro": (["CLIP_DASH_FRENTE_PIU"], .5, ""),
 "virar_olhar_ombro": (["CLIP_VIRAR_PIU"], .5, "costas parciais"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_PIU"], .5, "le rasteira"),
 "pouso_joelho_dobrado": (["CLIP_POUSO_PIU"], .5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_PIU"], .5, ""),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_PIU"], .5, ""),
 "sair_guarda_passo": (["CLIP_SAIR_GUARDA_PIU"], .5, "bracos baixos"),
 "subir_guarda_passo": (["CLIP_SUBIR_PIU"], .5, "vizinho descer"),
 "descer_guarda_passo": (["CLIP_DESCER_PIU"], .5, "vizinho subir"),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_PIU"], 1.0, ""),
 "idle_quicando": (["CLIP_IDLE_PIU"], .5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_PIU_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p4_{pose}"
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
    linhas = "\n".join(f'        "p4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.296.0 triplo4 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP4Piu20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA4Alex20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseA4Alex20261226(pose) ?:\n        fatorPoseP4Piu20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.296.0 triplo4 Piu (so piu; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_PIU"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_PIU" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.295.0" /* TRIPLO4_ALEX_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.296.0" /* TRIPLO4_PIU_2026_12_26: '
            '24 poses novas p4_* do Piu Poi Pangua (folhas chroma magenta da opcao C aprovada '
            '+ contato triplo3, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend p_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 436->412/918, Piu 120->144 poses novas); '
            'fatorPoseP4Piu20261226 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas impacto bracos altos, soco_baixo le medio, rodado prep agachado aereo, '
            'beat palmas abertas, dash_tras aereo, virar costas, virar_agachado le rasteira, '
            'subir/descer vizinhos; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.295.0 /* TRIPLO4_ALEX_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 358" in g and 'versionName = "0.295.0"' in g
    GRADLE.write_text(g.replace("versionCode = 358","versionCode = 359").replace('versionName = "0.295.0"','versionName = "0.296.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.296.0/359 trocas",len(trocas))
if __name__ == "__main__": main()
