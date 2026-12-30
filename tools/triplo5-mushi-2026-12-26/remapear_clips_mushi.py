#!/usr/bin/env python3
"""Remapeia clips: 24 mu5_* Mushi substituem slot blend m2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 305->281/888.
Versao 0.307.0/370 -> 0.308.0/371. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_saudacao_judo": (["CLIP_ENTRADA_MUSHI"], .5, ""),
 "taunt_chamando_mao": (["CLIP_TAUNT_MUSHI"], .5, "aponta dedo sorriso largo"),
 "vitoria_bracos_altos": (["CLIP_VITORIA_MUSHI"], .5, "sorriso boca aberta"),
 "tonto_cabeca_torta": (["CLIP_TONTO_MUSHI"], .5, ""),
 "derrota_caido_joelhos": (["CLIP_DERROTA_MUSHI"], .5, ""),
 "andar_passo_frente": (["CLIP_ANDAR_MUSHI"], .5, ""),
 "andar_tras_passo": (["CLIP_ANDAR_TRAS_MUSHI"], .5, "palmas abertas"),
 "correr_inclinado": (["CLIP_CORRER_MUSHI"], .5, "aereo"),
 "pular_joelhos_dobrados": (["CLIP_PULAR_MUSHI"], .5, "punhos fechados aereo"),
 "rolamento_bola_baixa": (["CLIP_ROLAMENTO_MUSHI"], .5, "bola sem rosto"),
 "esquiva_giro_baixo": (["CLIP_ESQUIVA_MUSHI"], .5, "costas parciais mao chao"),
 "cair_costas_ar": (["CLIP_CAIR_MUSHI"], .5, "aereo boca aberta"),
 "levantar_apoio_mao": (["CLIP_LEVANTAR_MUSHI"], .5, ""),
 "rec_aerea_torcendo": (["CLIP_REC_AEREA_MUSHI"], .5, "aereo"),
 "max_aura_postura": (["CLIP_MAX_MUSHI"], .5, "aura laranja grande punhos"),
 "empurrao_palmas": (["CLIP_MUSHI_EMPURRAO_CD"], .5, "ativa sem hit palmas abertas"),
 "rasteira_perna_esticada": (["CLIP_MUSHI_RASTEIRA_JUDO"], .5, "ativa sem hit mao chao"),
 "chute_aereo_perna_alta": (["CLIP_MUSHI_CHUTE_AEREO"], .5, "ativa sem hit aereo"),
 "palma_judo_esticada": (["CLIP_MUSHI_PALMA_JUDO"], .5, "ativa sem hit"),
 "projecao_arremesso": (["CLIP_MUSHI_PROJECAO"], .5, "ativa sem hit"),
 "queda_pesada_corpo": (["CLIP_MUSHI_QUEDA_PESADA"], .5, "ativa sem hit"),
 "contra_ataque_postura": (["CLIP_MUSHI_CONTRA_ATAQUE"], .5, "ativa sem hit punho"),
 "freada_poeira": (["CLIP_FREDA_MUSHI"], .5, "sem poeira le avanco"),
 "apanhar_recua": (["CLIP_APANHAR_MUSHI"], .5, "cabeca pra tras"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_MUSHI_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu5_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("m2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "mu5_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.308.0 triplo5 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu5Mushi20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP5Piu20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseP5Piu20261226(pose) ?:\n        fatorPoseMu5Mushi20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu5_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.308.0 triplo5 Mushi (so mushi; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "POSES_PRELOAD_TRIPLO4_MUSHI +"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo + "\n                        POSES_PRELOAD_TRIPLO5_MUSHI +", 1)
    velho = 'private val VERSAO_JOGO = "0.307.0" /* TRIPLO5_PIU_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.308.0" /* TRIPLO5_MUSHI_2026_12_26: '
            '24 poses novas mu5_* do Mushi Sales Mushimba (folhas chroma magenta da folha E aprovada '
            '+ contato triplo4, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend m2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 305->281/888, Mushi 144->168 poses novas); '
            'fatorPoseMu5Mushi20261226 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas taunt aponta sorriso, vitoria boca aberta, esquiva costas mao chao, '
            'max aura laranja grande, empurrao palmas, freada sem poeira, apanhar cabeca tras; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.307.0 /* TRIPLO5_PIU_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 370" in g and 'versionName = "0.307.0"' in g
    GRADLE.write_text(g.replace("versionCode = 370","versionCode = 371").replace('versionName = "0.307.0"','versionName = "0.308.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.308.0/371 trocas",len(trocas))
if __name__ == "__main__": main()
