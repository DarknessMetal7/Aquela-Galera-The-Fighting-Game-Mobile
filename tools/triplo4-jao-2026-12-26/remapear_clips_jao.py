#!/usr/bin/env python3
"""Remapeia clips: 24 j4_* Jao substituem slot blend j2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 434->410/918.
Versao 0.299.0/363 -> 0.301.0/364. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_ajustando_gorro": (["CLIP_ENTRADA_JAO"], 0.5, ""),
 "taunt_riso_chamando": (["CLIP_TAUNT_JAO"], 0.5, "palma aberta"),
 "vitoria_bracos_alto": (["CLIP_VITORIA_JAO"], 0.5, "sorriso largo"),
 "tonto_maos_cabeca": (["CLIP_TONTO_JAO"], 0.5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_JAO"], 0.5, ""),
 "andar_passo": (["CLIP_ANDAR_JAO"], 0.5, ""),
 "andar_tras_guarda": (["CLIP_ANDAR_TRAS_JAO"], 0.5, ""),
 "correr_ombro": (["CLIP_CORRER_JAO"], 0.5, "aereo"),
 "pular_joelhos": (["CLIP_PULAR_JAO"], 0.5, "aereo"),
 "rolamento_ombro": (["CLIP_ROLAMENTO_JAO"], 0.5, "cabeca baixa sem rosto"),
 "esquiva_abaixa": (["CLIP_ESQUIVA_JAO"], 0.5, ""),
 "cair_de_costas": (["CLIP_CAIR_JAO"], 0.65, "aereo"),
 "levantar_mao_chao": (["CLIP_LEVANTAR_JAO"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_JAO"], 0.5, "aereo"),
 "max_aura_roxa": (["CLIP_MAX_JAO"], 0.5, "aura grande"),
 "chute_frente": (["CLIP_CHUTE_JAO"], 0.5, ""),
 "rasteira_baixa": (["CLIP_RASTEIRA_JAO"], 0.5, ""),
 "empurrao_palmas": (["CLIP_EMPURRAO_CD_JAO"], 0.5, "palmas abertas"),
 "especial_chute_giro": (["CLIP_ESPECIAL_JAO"], 0.5, ""),
 "forte_soco_avanco": (["CLIP_FORTE_JAO"], 0.5, ""),
 "unico_chute_alto": (["CLIP_UNICO_JAO"], 0.5, "chute altissimo"),
 "frente_avanco_guarda": (["CLIP_FRENTE_JAO"], 0.5, ""),
 "recuo_guarda": (["CLIP_RECUO_JAO"], 0.5, ""),
 "super_aura_final": (["CLIP_SUPER_JAO"], 0.5, "aura grande"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_JAO_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j4_{pose}"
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
    linhas = "\n".join(f'        "j4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.301.0 triplo4 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ4Jao20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl4Gil20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseGl4Gil20261226(pose) ?:\n        fatorPoseJ4Jao20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.301.0 triplo4 Jao (so joao; Sombra copia le a pasta joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_JAO"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_JAO" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.300.0" /* TRIPLO4_GIL_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.301.0" /* TRIPLO4_JAO_2026_12_26: '
            '24 poses novas j4_* do Jao Sequela (folhas chroma magenta da direcao aprovada '
            '2026-12-24 + contato triplo3, conferidas, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend j2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 434->410/918, Jao 120->144 poses novas); '
            'fatorPoseJ4Jao20261226 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas taunt/vitoria sorriso largo, rolamento cabeca baixa, esquiva le agachar, rec_aerea le cair, max/super aura roxa grande, especial le chute aereo, empurrao palmas; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.300.0 /* TRIPLO4_GIL_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 363" in g and 'versionName = "0.300.0"' in g
    GRADLE.write_text(g.replace("versionCode = 363","versionCode = 364").replace('versionName = "0.300.0"','versionName = "0.301.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.301.0/364 trocas",len(trocas))
if __name__ == "__main__": main()
