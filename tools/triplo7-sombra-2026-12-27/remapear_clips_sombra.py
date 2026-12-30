#!/usr/bin/env python3
"""Remapeia clips: 24 so7_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 179->155/672.
Versao 0.330.0/393 -> 0.331.0/394. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_surgindo_manto": (["CLIP_ENTRADA_SOMBRA"], .5, "manto espiral"),
 "taunt_garras_altas": (["CLIP_TAUNT_SOMBRA"], .5, "garras altas"),
 "vitoria_manto_aponta": (["CLIP_VITORIA_SOMBRA"], .5, "aponta dedo"),
 "max_carga_trevas": (["CLIP_MAX_SOMBRA"], .5, "aura roxa grande"),
 "andar_passo_manto": (["CLIP_ANDAR_SOMBRA"], .5, ""),
 "correr_inclinado_manto": (["CLIP_CORRER_SOMBRA"], .5, "aereo"),
 "pular_subindo_manto": (["CLIP_PULAR_SOMBRA"], .5, ""),
 "apanhar_recuo_garras": (["CLIP_APANHAR_SOMBRA"], .5, ""),
 "apanhar_aereo_giro": (["CLIP_APANHAR_AEREO_SOMBRA"], .5, "giro manto"),
 "bloquear_manto_garras": (["CLIP_BLOQUEAR_SOMBRA"], .5, "bracos cruzados"),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], .5, ""),
 "agachar_manto_baixo": (["CLIP_AGACHAR_SOMBRA"], .5, "garra chao"),
 "cair_costas_manto": (["CLIP_CAIR_SOMBRA"], .5, "horizontal"),
 "levantar_apoio_garra": (["CLIP_LEVANTAR_SOMBRA"], .5, ""),
 "rolamento_manto_bola": (["CLIP_ROLAMENTO_SOMBRA"], .5, "bola sem olhos"),
 "esquiva_saida_baixa": (["CLIP_ESQUIVA_SOMBRA"], .5, "baixa"),
 "rec_aerea_giro_manto": (["CLIP_REC_AEREA_SOMBRA"], .5, "manto espiral"),
 "dash_tras_manto": (["CLIP_DASH_TRAS_SOMBRA"], .5, ""),
 "virar_passo_manto": (["CLIP_VIRAR_SOMBRA"], .5, "costas parcial"),
 "freada_derrapagem_manto": (["CLIP_FREDA_SOMBRA"], .5, "sem poeira"),
 "pouso_joelho_garra": (["CLIP_POUSO_SOMBRA"], .5, "joelho chao"),
 "impacto_guarda_recuo": (["CLIP_IMPACTO_GUARDA_SOMBRA"], .5, "le guarda"),
 "impacto_guarda_agachado_baixo": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA"], .5, "le agachar"),
 "derrota_joelhos_manto": (["CLIP_DERROTA_SOMBRA"], .5, "joelhos cabeca baixa"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO7_SOMBRA_2026_12_27" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so7_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("s2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "so7_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.331.0 triplo7 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo7Sombra20261227(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu7Mushi20261227(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu7Mushi20261227(pose) ?:\n        fatorPoseSo7Sombra20261227(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so7_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO6_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.331.0 triplo7 Sombra (so sombra; copia sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO7_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO6_SOMBRA +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO7_SOMBRA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.330.0" /* TRIPLO7_MUSHI_2026_12_27'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.331.0" /* TRIPLO7_SOMBRA_2026_12_27: '
            '24 poses novas so7_* do Sombra (folhas chroma verde da folha D aprovada '
            '+ contato triplo6, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend s2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 179->155/672, Sombra 192->216 poses novas); '
            'fatorPoseSo7Sombra20261227 1.1818f, preload so sombra, copia sem duplicar; '
            'ressalvas vitoria aponta dedo, max aura roxa grande, rolamento bola sem olhos, '
            'cair horizontal, impacto agachado le agachar; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.330.0 /* TRIPLO7_MUSHI_2026_12_27')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 393" in g and 'versionName = "0.330.0"' in g
    GRADLE.write_text(g.replace("versionCode = 393","versionCode = 394").replace('versionName = "0.330.0"','versionName = "0.331.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.331.0/394 trocas",len(trocas))
if __name__ == "__main__": main()
