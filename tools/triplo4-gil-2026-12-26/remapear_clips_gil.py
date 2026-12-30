#!/usr/bin/env python3
"""Remapeia clips: 24 gl4_* Gil substituem slot blend g2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 437->413/918.
Versao 0.299.0/362 -> 0.300.0/363. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_cabelo_voando": (["CLIP_ENTRADA_GIL"], 0.5, ""),
 "taunt_riso_chamando": (["CLIP_TAUNT_GIL"], 0.5, "palma aberta"),
 "vitoria_bracos_alto": (["CLIP_VITORIA_GIL"], 0.5, "sorriso largo"),
 "tonto_maos_cabeca": (["CLIP_TONTO_GIL"], 0.5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_GIL"], 0.5, ""),
 "andar_passo": (["CLIP_ANDAR_GIL"], 0.5, ""),
 "andar_tras_guarda": (["CLIP_ANDAR_TRAS_GIL"], 0.5, ""),
 "correr_cabelo_voando": (["CLIP_CORRER_GIL"], 0.5, "aereo"),
 "pular_joelhos": (["CLIP_PULAR_GIL"], 0.5, "aereo"),
 "rolamento_cabeca_baixa": (["CLIP_ROLAMENTO_GIL"], 0.5, "cabeca baixa"),
 "esquiva_abaixa": (["CLIP_ESQUIVA_GIL"], 0.5, ""),
 "cair_de_costas": (["CLIP_CAIR_GIL"], 0.65, "aereo"),
 "levantar_mao_chao": (["CLIP_LEVANTAR_GIL"], 0.5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_GIL"], 0.5, "aereo"),
 "max_aura_roxa": (["CLIP_MAX_GIL"], 0.5, "aura grande"),
 "chute_frente": (["CLIP_CHUTE_GIL"], 0.5, ""),
 "rasteira_baixa": (["CLIP_RASTEIRA_GIL"], 0.5, ""),
 "empurrao_palmas": (["CLIP_EMPURRAO_CD_GIL"], 0.5, "palmas abertas"),
 "especial_giro_cabelo": (["CLIP_ESPECIAL_GIL"], 0.5, ""),
 "forte_soco_avanco": (["CLIP_FORTE_GIL"], 0.5, ""),
 "unico_chute_alto": (["CLIP_UNICO_GIL"], 0.5, "chute altissimo"),
 "frente_avanco_guarda": (["CLIP_FRENTE_GIL"], 0.5, ""),
 "recuo_guarda": (["CLIP_RECUO_GIL"], 0.5, ""),
 "super_aura_final": (["CLIP_SUPER_GIL"], 0.5, "aura grande"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_GIL_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"gl4_{pose}"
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
    linhas = "\n".join(f'        "gl4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.300.0 triplo4 Gil: canvas 520 pes na base\n"
           "    private fun fatorPoseGl4Gil20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseRf4Rafael20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseRf4Rafael20261226(pose) ?:\n        fatorPoseGl4Gil20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"gl4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_GIL = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.300.0 triplo4 Gil (so gil; Sombra copia le a pasta gil)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_GIL = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO3_GIL"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO4_GIL" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.299.0" /* TRIPLO4_RAFAEL_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.300.0" /* TRIPLO4_GIL_2026_12_26: '
            '24 poses novas gl4_* do Gil Kurtinho (folhas chroma magenta da direcao aprovada '
            '2026-12-24 + contato triplo3, conferidas, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend g2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 437->413/918, Gil 120->144 poses novas); '
            'fatorPoseGl4Gil20261226 1.1818f, preload so gil, Sombra sem duplicar; '
            'ressalvas taunt palma aberta, max/super aura roxa grande, empurrao palmas; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.299.0 /* TRIPLO4_RAFAEL_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 362" in g and 'versionName = "0.299.0"' in g
    GRADLE.write_text(g.replace("versionCode = 362","versionCode = 363").replace('versionName = "0.299.0"','versionName = "0.300.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.300.0/363 trocas",len(trocas))
if __name__ == "__main__": main()
