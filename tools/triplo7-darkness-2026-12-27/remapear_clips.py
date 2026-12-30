#!/usr/bin/env python3
"""Remapeia clips: 24 r_* Darkness substituem slot blend w_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 462->438/952.
Versao 0.313.0/376 -> 0.314.0/377. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_bracos_cruzados": (["CLIP_ENTRADA_DARKNESS"], .5, "vizinha da vitoria"),
 "taunt_chamando_garra": (["CLIP_TAUNT_DARKNESS"], .5, "aponta"),
 "vitoria_bracos_cruzados": (["CLIP_VITORIA_DARKNESS"], .5, "vizinha da entrada"),
 "tonto_bambaleia_garras": (["CLIP_TONTO_DARKNESS"], .5, ""),
 "derrota_ajoelha_garras_chao": (["CLIP_DERROTA_DARKNESS"], .5, "rosto escondido"),
 "andar_passo_garras": (["CLIP_ANDAR_DARKNESS"], .5, ""),
 "andar_tras_passo_garras": (["CLIP_ANDAR_TRAS_DARKNESS"], .5, ""),
 "correr_passada_garras": (["CLIP_CORRER_DARKNESS"], .5, "aereo"),
 "pular_subindo_garras": (["CLIP_PULAR_DARKNESS"], .5, "aereo"),
 "rolamento_meio_garras": (["CLIP_ROLAMENTO_DARKNESS"], .5, "bola sem rosto"),
 "esquiva_saida_sentado": (["CLIP_ESQUIVA_DARKNESS"], .75, "sentado"),
 "cair_costas_garras": (["CLIP_CAIR_DARKNESS"], .5, "aereo"),
 "levantar_joelho_garra_chao": (["CLIP_LEVANTAR_DARKNESS"], .5, ""),
 "rec_aerea_pouso_garras": (["CLIP_REC_AEREA_DARKNESS"], .75, "aereo"),
 "max_carga_aura_roxa": (["CLIP_MAX_DARKNESS"], .5, "aura roxa grande"),
 "dash_frente_passo_garras": (["CLIP_DASH_FRENTE_DARKNESS"], .5, ""),
 "virar_passo_garras": (["CLIP_VIRAR_DARKNESS"], .5, ""),
 "freada_poeira_garras": (["CLIP_FREDA_DARKNESS"], .5, "poeira branca"),
 "garra_cruzada_prep": (["CLIP_GARRA_CRUZADA"], .25, "ativa sem hit"),
 "garra_gancho_prep": (["CLIP_GARRA_GANCHO"], .25, "ativa sem hit"),
 "garra_aerea_prep": (["CLIP_GARRA_AEREA"], .25, "ativa sem hit"),
 "garra_descendente_prep": (["CLIP_GARRA_DESCENDENTE"], .25, "ativa sem hit"),
 "garra_largo_prep": (["CLIP_GARRA_LARGO"], .25, "ativa sem hit"),
 "especial_saida_garra": (["CLIP_GARRA_ESPECIAL_DARKNESS"], .75, "ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_DARKNESS_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"r_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("w_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "r_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.314.0 triplo7 Darkness: canvas 520 pes na base\n"
           "    private fun fatorPoseR20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPosePv6Pv20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPosePv6Pv20261226(pose) ?:\n        fatorPoseR20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"r_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.314.0 triplo7 Darkness (so guigo; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7 = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO6 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO7 +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.313.0" /* TRIPLO5_PV_2026_12_26:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.314.0" /* TRIPLO7_DARKNESS_2026_12_27: '
            '24 poses novas r_* do Darkness (folhas chroma verde da opcao D + contato triplo6, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend w_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 462->438/952, Darkness 192->216 poses novas); '
            'fatorPoseR20261227 1.1818f, preload so guigo, Sombra sem duplicar; '
            'ressalvas entrada/vitoria vizinhas, taunt aponta, derrota rosto escondido, '
            'rolamento bola, esquiva sentado, max aura roxa grande, freada poeira, '
            'ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.313.0 /* TRIPLO5_PV_2026_12_26:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 376" in g and 'versionName = "0.313.0"' in g
    GRADLE.write_text(g.replace("versionCode = 376","versionCode = 377").replace('versionName = "0.313.0"','versionName = "0.314.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.314.0/377 trocas",len(trocas))
if __name__ == "__main__": main()
