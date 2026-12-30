#!/usr/bin/env python3
"""Remapeia clips: 24 p5_* Piu substituem slot blend p_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 412->388/918.
Versao 0.306.0/369 -> 0.307.0/370. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_passo_ritmo": (["CLIP_ENTRADA_PIU"], .5, ""),
 "taunt_chamando_mao": (["CLIP_TAUNT_PIU"], .5, "aponta dedo"),
 "vitoria_bracos_altos": (["CLIP_VITORIA_PIU"], .5, "sorriso largo"),
 "tonto_cabeca_torta": (["CLIP_TONTO_PIU"], .5, ""),
 "derrota_joelhos": (["CLIP_DERROTA_PIU"], .5, ""),
 "andar_passo_guarda": (["CLIP_ANDAR_PIU"], .5, ""),
 "andar_tras_guarda": (["CLIP_ANDAR_TRAS_PIU"], .5, ""),
 "correr_inclinado": (["CLIP_CORRER_PIU"], .5, ""),
 "pular_joelhos_dobrados": (["CLIP_PULAR_PIU"], .5, "aereo"),
 "rolamento_bola_baixa": (["CLIP_ROLAMENTO_PIU"], .5, "bola baixa"),
 "esquiva_bracos_abertos": (["CLIP_ESQUIVA_PIU"], .5, ""),
 "cair_costas_arqueado": (["CLIP_CAIR_PIU"], .5, "aereo"),
 "levantar_mao_chao": (["CLIP_LEVANTAR_PIU"], .5, ""),
 "rec_aerea_torcendo": (["CLIP_REC_AEREA_PIU"], .5, "aereo"),
 "max_carga_azul": (["CLIP_MAX_PIU"], .5, "aura azul grande"),
 "empurrao_palmas": (["CLIP_PIU_EMPURRAO_CD"], .5, "ativa sem hit; palmas abertas"),
 "rasteira_perna_esticada": (["CLIP_PIU_RASTEIRA"], .5, "ativa sem hit"),
 "chute_aereo_esticado": (["CLIP_PIU_CHUTE_AEREO"], .5, "ativa sem hit; aereo"),
 "rodado_curto_giro": (["CLIP_PIU_RODADO_CURTO"], .5, "ativa sem hit"),
 "rodado_forte_giro": (["CLIP_PIU_RODADO_FORTE"], .5, "ativa sem hit; costas parciais"),
 "esforco_tensao": (["CLIP_PIU_ESFORCO"], .5, ""),
 "recuo_tropecando": (["CLIP_PIU_RECUO_TROPECANDO"], .5, "aereo inclinado"),
 "freada_poeira": (["CLIP_FREDA_PIU"], .5, "poeira nos pes"),
 "apanhar_arqueado": (["CLIP_APANHAR_PIU"], .5, "cordao voando"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_PIU_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p5_{pose}"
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
    linhas = "\n".join(f'        "p5_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.307.0 triplo5 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP5Piu20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA5Alex20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseA5Alex20261226(pose) ?:\n        fatorPoseP5Piu20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p5_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.307.0 triplo5 Piu (so piu; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_TRIPLO4_PIU"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO5_PIU" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.306.0" /* TRIPLO5_ALEX_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.307.0" /* TRIPLO5_PIU_2026_12_26: '
            '24 poses novas p5_* do Piu Poi Pangua (folhas chroma magenta da opcao C aprovada '
            '+ contato triplo4, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend p_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 412->388/918, Piu 144->168 poses novas); '
            'fatorPoseP5Piu20261226 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas taunt aponta, vitoria sorriso largo, max aura azul, empurrao palmas, '
            'rodado_forte costas, freada poeira, apanhar cordao voando; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.306.0 /* TRIPLO5_ALEX_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 369" in g and 'versionName = "0.306.0"' in g
    GRADLE.write_text(g.replace("versionCode = 369","versionCode = 370").replace('versionName = "0.306.0"','versionName = "0.307.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.307.0/370 trocas",len(trocas))
if __name__ == "__main__": main()
