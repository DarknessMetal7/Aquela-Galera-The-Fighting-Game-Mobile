#!/usr/bin/env python3
"""Remapeia clips: 24 p3_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 460->436/918.
Versao 0.286.0/349 -> 0.287.0/350. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "andartras_passo_cruzado": (["CLIP_ANDAR_TRAS_PIU"], .5, ""),
 "esquiva_saida_rolando": (["CLIP_ESQUIVA_PIU"], .8, "le guarda baixa"),
 "cair_rolando_ombro": (["CLIP_CAIR_PIU"], .55, "aereo"),
 "tonto_maos_cabeca": (["CLIP_TONTO_PIU"], .5, ""),
 "vitoria_dedos_rima": (["CLIP_VITORIA_PIU"], .6, "dedos em V"),
 "rodado_curto_saida": (["CLIP_PIU_RODADO_CURTO"], .85, "ativa sem hit; notas roxas"),
 "levantar_joelho_apoio": (["CLIP_LEVANTAR_PIU"], .5, ""),
 "derrota_deitado_lado": (["CLIP_DERROTA_PIU"], .8, ""),
 "rolamento_entrada": (["CLIP_ROLAMENTO_PIU"], .25, "bola sem rosto"),
 "recuo_passos_rapidos": (["CLIP_PIU_RECUO_TROPECANDO"], .6, "aereo"),
 "rodado_forte_saida": (["CLIP_PIU_RODADO_FORTE"], .85, "ativa sem hit; notas roxas"),
 "esforco_soltando": (["CLIP_PIU_ESFORCO"], .8, "ativa sem hit; faiscas"),
 "max_saida_notas": (["CLIP_MAX_PIU"], .85, "ativa sem hit; notas grandes roxas"),
 "beat_final_prep": (["CLIP_PIU_BEAT_FINAL"], .3, "ativa sem hit; notas roxas"),
 "rec_aerea_pouso": (["CLIP_REC_AEREA_PIU"], .75, ""),
 "correr_passada_longa": (["CLIP_CORRER_PIU"], .5, ""),
 "taunt_maos_cintura": (["CLIP_TAUNT_PIU"], .6, "olha pra cima"),
 "entrada_giro_aponta": (["CLIP_ENTRADA_PIU"], .6, "aponta"),
 "rasteira_retorno": (["CLIP_PIU_RASTEIRA"], .85, "ativa sem hit; le agachar"),
 "chute_aereo_descendo": (["CLIP_PIU_CHUTE_AEREO"], .7, "ativa sem hit; joelho dobrado"),
 "apanhar_tronco": (["CLIP_APANHAR_PIU"], .5, "cordao balanca"),
 "bloquear_impacto": (["CLIP_BLOQUEAR_PIU"], .5, ""),
 "empurrao_retorno": (["CLIP_PIU_EMPURRAO_CD"], .85, "ativa sem hit"),
 "chute_rodado_saida": (["CLIP_PIU_CHUTE_RODADO"], .85, "ativa sem hit; costas parciais"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO3_PIU_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p3_{pose}"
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
    linhas = "\n".join(f'        "p3_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.287.0 triplo3 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP3Piu20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA3Alex20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseA3Alex20261226(pose) ?:\n        fatorPoseP3Piu20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.287.0 triplo3 Piu (so piu; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO2_PIU"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO3_PIU" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.286.0" /* TRIPLO3_ALEX_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.287.0" /* TRIPLO3_PIU_2026_12_26: '
            '24 poses novas p3_* do Piu (folhas chroma magenta da opcao C + contato triplo2, '
            'conferidas, nenhuma descartada, sem aprovacao do Guigo) canvas 520, cada uma '
            'substituindo slot blend p_b_* sem hit do clip semantico, ticks/caixas intactos '
            '(blend 460->436/918, Piu 96->120 poses novas); fatorPoseP3Piu20261226 1.1818f, '
            'preload so piu, Sombra sem duplicar; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.286.0 /* TRIPLO3_ALEX_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 349" in g and 'versionName = "0.286.0"' in g
    GRADLE.write_text(g.replace("versionCode = 349","versionCode = 350").replace('versionName = "0.286.0"','versionName = "0.287.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.287.0/350 trocas",len(trocas))
if __name__ == "__main__": main()
