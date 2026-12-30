#!/usr/bin/env python3
"""Remapeia clips: 24 n3_* Nuscas substituem slot blend u_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 518->494/918.
Versao 0.284.0/347 -> 0.285.0/348. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "esquiva_entrada_baixa": (["CLIP_ESQUIVA_NUSCAS"], .2, ""),
 "esquiva_saida_guarda": (["CLIP_ESQUIVA_NUSCAS"], .85, "le guarda agachada"),
 "tonto_balanco_frente": (["CLIP_TONTO_NUSCAS"], .3, ""),
 "tonto_balanco_tras": (["CLIP_TONTO_NUSCAS"], .7, ""),
 "cair_impacto_costas": (["CLIP_CAIR_NUSCAS"], .45, ""),
 "cair_quique_lado": (["CLIP_CAIR_NUSCAS"], .8, ""),
 "rolamento_entrada_ombro": (["CLIP_ROLAMENTO_NUSCAS"], .2, "aereo encolhido"),
 "rolamento_meio_costas": (["CLIP_ROLAMENTO_NUSCAS"], .5, "bola de costas"),
 "andartras_passo_cruzado": (["CLIP_ANDAR_TRAS_NUSCAS"], .35, ""),
 "andartras_guarda_baixa": (["CLIP_ANDAR_TRAS_NUSCAS"], .7, ""),
 "taunt_riso_mao_barriga": (["CLIP_TAUNT_NUSCAS"], .4, "sorriso largo"),
 "taunt_chamando_desafia": (["CLIP_TAUNT_NUSCAS"], .75, "mao aberta"),
 "super_giro_prep_baixo": (["CLIP_MAX_NUSCAS"], .25, "ativa sem hit"),
 "super_giro_extensao_folhas": (["CLIP_MAX_NUSCAS"], .55, "ativa sem hit"),
 "vitoria_bracos_abertos": (["CLIP_VITORIA_NUSCAS"], .35, ""),
 "vitoria_ajoelhado_mao_chao": (["CLIP_VITORIA_NUSCAS"], .8, "vizinha do levantar"),
 "levantar_apoio_mao": (["CLIP_LEVANTAR_NUSCAS"], .45, ""),
 "derrota_joelhos_cabeca_baixa": (["CLIP_DERROTA_NUSCAS"], .6, ""),
 "entrada_caminhando": (["CLIP_ENTRADA_NUSCAS"], .3, ""),
 "entrada_bracos_cruzados": (["CLIP_ENTRADA_NUSCAS"], .65, ""),
 "virar_meio_perfil": (["CLIP_VIRAR_NUSCAS"], .5, "costas parciais"),
 "virar_completa_guarda": (["CLIP_VIRAR_NUSCAS"], .9, ""),
 "giro_recuo_meio_costas": (["CLIP_NUSCAS_GIRO_RECUO"], .5, "ativa sem hit; costas"),
 "chute_rodado_forte_prep": (["CLIP_NUSCAS_CHUTE_RODADO_FORTE"], .25, "ativa sem hit; aereo"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO3_NUSCAS_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"n3_{pose}"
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
    linhas = "\n".join(f'        "n3_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.285.0 triplo3 Nuscas: canvas 520 pes na base\n"
           "    private fun fatorPoseN3Nuscas20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseKB20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseKB20261226(pose) ?:\n        fatorPoseN3Nuscas20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"n3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.285.0 triplo3 Nuscas (so nuscas; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_NUSCAS = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload nuscas
    ramo = "POSES_PRELOAD_TRIPLO2_NUSCAS"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO3_NUSCAS" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.284.0" /* TRIPLO5_BATUTA_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.285.0" /* TRIPLO3_NUSCAS_2026_12_26: '
            '24 poses novas n3_* do Nuscas (folhas chroma magenta da folha D, '
            'conferidas, nenhuma descartada, sem aprovacao do Guigo) canvas 520, cada uma '
            'substituindo slot blend u_b_* sem hit do clip semantico, ticks/caixas intactos '
            '(blend 518->494/918, Nuscas 96->120 poses novas); fatorPoseN3Nuscas20261226 1.1818f, '
            'preload so nuscas, Sombra sem duplicar; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.284.0 /* TRIPLO5_BATUTA_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 347" in g and 'versionName = "0.284.0"' in g
    GRADLE.write_text(g.replace("versionCode = 347","versionCode = 348").replace('versionName = "0.284.0"','versionName = "0.285.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.285.0/348 trocas",len(trocas))
if __name__ == "__main__": main()
