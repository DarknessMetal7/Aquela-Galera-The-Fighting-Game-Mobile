#!/usr/bin/env python3
"""Remapeia clips: 24 n8_* Nuscas substituem slot blend u_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 398->374/918.
Versao 0.337.0/400 -> 0.338.0/401. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_recua_baixo": (["CLIP_ESQUIVA_NUSCAS"], 0.5, ""),
 "tonto_cabeca_rodando": (["CLIP_TONTO_NUSCAS"], 0.5, "cabeca tras"),
 "cair_rolando_chao": (["CLIP_CAIR_NUSCAS"], 0.5, "horizontal"),
 "rolamento_saida_guarda": (["CLIP_ROLAMENTO_NUSCAS"], 0.5, ""),
 "andar_tras_passo_longo": (["CLIP_ANDAR_TRAS_NUSCAS"], 0.5, ""),
 "taunt_samambaia_aceno": (["CLIP_TAUNT_NUSCAS"], 0.5, "aceno palma aberta"),
 "max_aura_subindo": (["CLIP_MAX_NUSCAS"], 0.5, "aura verde pes"),
 "vitoria_bracos_abertos": (["CLIP_VITORIA_NUSCAS"], 0.5, "sorriso largo"),
 "giro_muda_lado_prep": (["CLIP_NUSCAS_GIRO_MUDA_LADO"], 0.3, "aereo"),
 "rasteira_saida": (["CLIP_NUSCAS_RASTEIRA"], 0.8, "mao chao"),
 "chute_aereo_saida": (["CLIP_NUSCAS_CHUTE_AEREO"], 0.8, ""),
 "empurrao_cd_saida": (["CLIP_NUSCAS_EMPURRAO_CD"], 0.8, "palmas abertas"),
 "giro_troca_lado_prep": (["CLIP_NUSCAS_GIRO_TROCA_LADO"], 0.3, ""),
 "chute_rodado_forte_prep": (["CLIP_NUSCAS_CHUTE_RODADO_FORTE"], 0.3, "joelho alto"),
 "giro_samambaia_total_prep": (["CLIP_NUSCAS_GIRO_SAMAMBAIA_TOTAL"], 0.3, ""),
 "levantar_joelho_guarda": (["CLIP_LEVANTAR_NUSCAS"], 0.5, "mao chao"),
 "giro_avancando_saida": (["CLIP_NUSCAS_GIRO_AVANCANDO"], 0.8, ""),
 "giro_recuo_saida": (["CLIP_NUSCAS_GIRO_RECUO"], 0.8, ""),
 "rec_aerea_abrindo": (["CLIP_REC_AEREA_NUSCAS"], 0.5, "bracos abertos"),
 "derrota_caido_lado": (["CLIP_DERROTA_NUSCAS"], 0.8, "deitado"),
 "soco_aereo_saida": (["CLIP_NUSCAS_SOCO_AEREO"], 0.8, ""),
 "impacto_guarda_recuo": (["CLIP_IMPACTO_GUARDA_NUSCAS"], 0.5, "inclinado tras"),
 "bloquear_passo_tras": (["CLIP_BLOQUEAR_NUSCAS"], 0.5, "aereo leve"),
 "agachar_guarda_baixa": (["CLIP_AGACHAR_NUSCAS"], 0.5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO8_NUSCAS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n8_{pose}"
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
    linhas = "\n".join(f'        "n8_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.338.0 triplo8 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN8Nuscas20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseBt9Batuta20261227(pose) ?:\n"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseN8Nuscas20261227(pose) ?:\n        fatorPoseBt9Batuta20261227(pose) ?:\n", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n8_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.338.0 triplo8 Nuscas (so nuscas; Sombra copia le a pasta nuscas)\n"
                    f"    private val POSES_PRELOAD_TRIPLO8_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7_NUSCAS +\n                        POSES_PRELOAD_HISTORIA_NUSCAS"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO7_NUSCAS +\n                        POSES_PRELOAD_TRIPLO8_NUSCAS +\n                        POSES_PRELOAD_HISTORIA_NUSCAS", 1)
    velho = 'private val VERSAO_JOGO = "0.337.0" /* TRIPLO9_BATUTA_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.338.0" /* TRIPLO8_NUSCAS_2026_12_27: '
            '24 poses novas n8_* do Nuscas Samambaia (folhas chroma magenta da folha D aprovada '
            '+ contato triplo7, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend u_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 398->374/918, Nuscas 216->240 poses novas); '
            'fatorPoseN8Nuscas20261227 1.1818f, preload so nuscas, Sombra sem duplicar; '
            'ressalvas bracos definidos, taunt aceno palma aberta, vitoria sorriso largo, cair/derrota horizontais, max aura verde pes, rec bracos abertos, impacto inclinado, '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.337.0 /* TRIPLO9_BATUTA_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 400" in g and 'versionName = "0.337.0"' in g
    GRADLE.write_text(g.replace("versionCode = 400","versionCode = 401").replace('versionName = "0.337.0"','versionName = "0.338.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.338.0/401 trocas",len(trocas))
if __name__ == "__main__": main()
