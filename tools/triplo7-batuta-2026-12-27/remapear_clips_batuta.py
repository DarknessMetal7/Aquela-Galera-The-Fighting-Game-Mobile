#!/usr/bin/env python3
"""Remapeia clips: 24 bt7_* Batuta substituem slot blend v_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 421->397/904.
Versao 0.314.0/377 -> 0.315.0/378. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_estalando_dedos": (["CLIP_ENTRADA_BATUTA"], .5, ""),
 "taunt_chamando": (["CLIP_TAUNT_BATUTA"], .5, "aponta"),
 "vitoria_punhos_ceu": (["CLIP_VITORIA_BATUTA"], .5, ""),
 "tonto_bambaleia": (["CLIP_TONTO_BATUTA"], .5, "olhos espiral"),
 "derrota_ajoelha": (["CLIP_DERROTA_BATUTA"], .5, "ajoelha"),
 "andar_passo": (["CLIP_ANDAR_BATUTA"], .5, ""),
 "andar_tras_passo": (["CLIP_ANDAR_TRAS_BATUTA"], .5, ""),
 "correr_passada": (["CLIP_CORRER_BATUTA"], .5, "aereo"),
 "pular_subindo": (["CLIP_PULAR_BATUTA"], .5, "aereo"),
 "rolamento_meio": (["CLIP_ROLAMENTO_BATUTA"], .5, "bola"),
 "esquiva_recuo": (["CLIP_ESQUIVA_BATUTA"], .75, "le recuo"),
 "cair_costas": (["CLIP_CAIR_BATUTA"], .5, "aereo"),
 "levantar_mao_chao": (["CLIP_LEVANTAR_BATUTA"], .5, "mao no chao"),
 "rec_aerea_pouso": (["CLIP_REC_AEREA_BATUTA"], .75, ""),
 "max_carga_aura": (["CLIP_MAX_BATUTA"], .5, "aura roxa grande"),
 "dash_frente_passo": (["CLIP_DASH_FRENTE_BATUTA"], .5, ""),
 "virar_passo": (["CLIP_VIRAR_BATUTA"], .5, "costas parciais"),
 "freada_poeira": (["CLIP_FREDA_BATUTA"], .5, "poeira esverdeada"),
 "ombrada_prep": (["CLIP_BATUTA_OMBRADA"], .25, "ativa sem hit"),
 "onda_prep_palmas": (["CLIP_BATUTA_ONDA_GIGANTE"], .25, "palmas abertas; ativa sem hit"),
 "sismico_prep_alto": (["CLIP_BATUTA_PUNHO_SISMICO"], .25, "ativa sem hit"),
 "chute_pesado_prep": (["CLIP_BATUTA_CHUTE_PESADO"], .25, "joelho alto; ativa sem hit"),
 "soco_pesado_prep": (["CLIP_BATUTA_SOCO_PESADO"], .25, "ativa sem hit"),
 "especial_saida": (["CLIP_BATUTA_PUNHO_ESPECIAL"], .75, "energia roxa; ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_BATUTA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt7_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("v_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "bt7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.315.0 triplo7 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt7Batuta20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseR20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseR20261227(pose) ?:\n        fatorPoseBt7Batuta20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO7 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.315.0 triplo7 Batuta (so rodolpho; Sombra copia le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO7 +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO7_BATUTA +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.314.0" /* TRIPLO7_DARKNESS_2026_12_27:'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.315.0" /* TRIPLO7_BATUTA_2026_12_27: '
            '24 poses novas bt7_* do Batuta (folhas chroma verde da folha D + contato triplo6, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip semantico, ticks/caixas '
            'intactos (blend 421->397/904, Batuta 192->216 poses novas); '
            'fatorPoseBt7Batuta20261227 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas taunt aponta, tonto olhos espiral, rolamento bola, esquiva le recuo, '
            'max aura roxa grande, freada poeira esverdeada, onda palmas abertas, '
            'chute joelho alto, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.314.0 /* TRIPLO7_DARKNESS_2026_12_27:')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 377" in g and 'versionName = "0.314.0"' in g
    GRADLE.write_text(g.replace("versionCode = 377","versionCode = 378").replace('versionName = "0.314.0"','versionName = "0.315.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.315.0/378 trocas",len(trocas))
if __name__ == "__main__": main()
