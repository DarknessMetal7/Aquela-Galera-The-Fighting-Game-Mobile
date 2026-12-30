#!/usr/bin/env python3
"""Remapeia clips: 24 n5_* Nuscas substituem slot blend u_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 470->446/918.
Versao 0.304.0/367 -> 0.305.0/368. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_passo_samambaia": (["CLIP_ENTRADA_NUSCAS"], 0.5, ""),
 "taunt_chamando_dedo": (["CLIP_TAUNT_NUSCAS"], 0.5, "aponta dedo"),
 "vitoria_bracos_altos": (["CLIP_VITORIA_NUSCAS"], 0.5, "sorriso largo"),
 "tonto_cabeca_torta": (["CLIP_TONTO_NUSCAS"], 0.5, "espirais"),
 "derrota_joelhos": (["CLIP_DERROTA_NUSCAS"], 0.65, ""),
 "andar_passo_guarda": (["CLIP_ANDAR_NUSCAS"], 0.5, ""),
 "andar_tras_guarda": (["CLIP_ANDAR_TRAS_NUSCAS"], 0.5, ""),
 "correr_inclinado": (["CLIP_CORRER_NUSCAS"], 0.5, ""),
 "pular_joelhos_dobrados": (["CLIP_PULAR_NUSCAS"], 0.5, "aereo"),
 "rolamento_bola_baixa": (["CLIP_ROLAMENTO_NUSCAS"], 0.5, "cabeca baixa"),
 "esquiva_bracos_abertos": (["CLIP_ESQUIVA_NUSCAS"], 0.5, ""),
 "cair_costas_arqueado": (["CLIP_CAIR_NUSCAS"], 0.5, "aereo"),
 "levantar_mao_chao": (["CLIP_LEVANTAR_NUSCAS"], 0.5, ""),
 "rec_aerea_torcendo": (["CLIP_REC_AEREA_NUSCAS"], 0.5, "aereo"),
 "max_carga_samambaia": (["CLIP_MAX_NUSCAS"], 0.5, "aura verde grande"),
 "chute_rodado_prep_joelho": (["CLIP_NUSCAS_CHUTE_RODADO"], 0.5, ""),
 "rasteira_perna_esticada": (["CLIP_NUSCAS_RASTEIRA"], 0.5, ""),
 "empurrao_palmas": (["CLIP_NUSCAS_EMPURRAO_CD"], 0.5, "palmas abertas"),
 "giro_avancando_samambaia": (["CLIP_NUSCAS_GIRO_AVANCANDO"], 0.5, "aura verde"),
 "chute_rodado_forte_alto": (["CLIP_NUSCAS_CHUTE_RODADO_FORTE"], 0.5, "costas parciais"),
 "giro_samambaia_total": (["CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"], 0.5, "aura verde grande"),
 "giro_troca_lado_aereo": (["CLIP_NUSCAS_GIRO_TROCA_LADO"], 0.5, "costas aereo"),
 "giro_recuo_guarda": (["CLIP_NUSCAS_GIRO_RECUO"], 0.5, ""),
 "soco_giratorio_prep_costas": (["CLIP_NUSCAS_SOCO_GIRATORIO"], 0.5, "costas parciais"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_NUSCAS_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n5_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("u_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "n5_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.305.0 triplo5 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN5Nuscas20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt6Batuta20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseBt6Batuta20261226(pose) ?:\n        fatorPoseN5Nuscas20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n5_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.305.0 triplo5 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO4_NUSCAS"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO5_NUSCAS" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.304.0" /* TRIPLO6_BATUTA_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.305.0" /* TRIPLO5_NUSCAS_2026_12_26: '
            '24 poses novas n5_* do Nuscas Samambaia (folhas chroma magenta da folha D aprovada '
            '+ contato triplo4, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend u_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 470->446/918, Nuscas 144->168 poses novas); '
            'fatorPoseN5Nuscas20261226 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas taunt aponta dedo, vitoria sorriso largo, tonto espirais, rolamento cabeca baixa, cair/rec_aerea aereos, max/giros aura verde grande, empurrao palmas, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.304.0 /* TRIPLO6_BATUTA_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 367" in g and 'versionName = "0.304.0"' in g
    GRADLE.write_text(g.replace("versionCode = 367","versionCode = 368").replace('versionName = "0.304.0"','versionName = "0.305.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.305.0/368 trocas",len(trocas))
if __name__ == "__main__": main()
