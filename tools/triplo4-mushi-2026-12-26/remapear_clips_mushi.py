#!/usr/bin/env python3
"""Remapeia clips: 24 mu4_* Mushi substituem slot blend m2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 329->305/888.
Versao 0.296.0/359 -> 0.297.0/360. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_bracos_cruzados": (["CLIP_BLOQUEAR_MUSHI"], .5, "punhos fechados"),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_MUSHI"], .5, "punhos fechados"),
 "agachar_descendo": (["CLIP_AGACHAR_MUSHI"], .6, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_MUSHI"], .5, "cabeca pra tras"),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI"], .5, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_MUSHI"], .5, "aereo boca aberta"),
 "palma_judo_prep": (["CLIP_MUSHI_PALMA_JUDO"], .3, "ativa sem hit"),
 "palma_baixa_esticada": (["CLIP_MUSHI_PALMA_BAIXA"], .5, "ativa sem hit"),
 "palma_aerea_descendo": (["CLIP_MUSHI_PALMA_AEREA"], .5, "ativa sem hit; aereo"),
 "projecao_prep": (["CLIP_MUSHI_PROJECAO"], .3, "ativa sem hit"),
 "queda_pesada_prep": (["CLIP_MUSHI_QUEDA_PESADA"], .3, "ativa sem hit"),
 "contra_ataque_saida": (["CLIP_MUSHI_CONTRA_ATAQUE"], .85, "ativa sem hit; punhos"),
 "dash_tras_passo": (["CLIP_DASH_TRAS_MUSHI"], .5, "aereo"),
 "dash_frente_ombro": (["CLIP_DASH_FRENTE_MUSHI","CLIP_CORRIDA_INICIO_MUSHI"], .5, "dash frente sem blend; slot corrida inicio"),
 "virar_olhar_ombro": (["CLIP_VIRAR_MUSHI"], .5, "costas parciais"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_MUSHI"], .5, "mao no chao vizinho pouso"),
 "pouso_joelho_dobrado": (["CLIP_POUSO_MUSHI"], .5, ""),
 "pouso_agachado_mao_chao": (["CLIP_POUSO_AGACHADO_MUSHI"], .5, "vizinho virar agachado"),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_MUSHI"], .5, ""),
 "sair_guarda_passo": (["CLIP_SAIR_GUARDA_MUSHI"], .5, ""),
 "subir_guarda_passo": (["CLIP_SUBIR_MUSHI"], .5, "punhos fechados"),
 "descer_guarda_passo": (["CLIP_DESCER_MUSHI"], .5, ""),
 "pre_pulo_agachado": (["CLIP_PRE_PULO_MUSHI","CLIP_PULAR_MUSHI"], .1, "pre-pulo sem blend; slot pular inicio; aereo agachado"),
 "idle_quicando": (["CLIP_IDLE_MUSHI"], .5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_MUSHI_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu4_{pose}"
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
    linhas = "\n".join(f'        "mu4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.297.0 triplo4 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu4Mushi20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP4Piu20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseP4Piu20261226(pose) ?:\n        fatorPoseMu4Mushi20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_MUSHI = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.297.0 triplo4 Mushi (so mushi; Sombra le a pasta dele)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "POSES_PRELOAD_TRIPLO3_MUSHI +"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, ramo + "\n                        POSES_PRELOAD_TRIPLO4_MUSHI +", 1)
    velho = 'private val VERSAO_JOGO = "0.296.0" /* TRIPLO4_PIU_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.297.0" /* TRIPLO4_MUSHI_2026_12_26: '
            '24 poses novas mu4_* do Mushi Sales Mushimba (folhas chroma magenta da folha E aprovada '
            '+ contato triplo3, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend m2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 329->305/888, Mushi 120->144 poses novas); '
            'fatorPoseMu4Mushi20261226 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bloquear/contra/subir punhos, impacto cabeca tras, apanhar boca aberta, '
            'dash_tras/pre_pulo aereos, virar costas, virar_agachado/pouso_agachado vizinhos; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.296.0 /* TRIPLO4_PIU_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 359" in g and 'versionName = "0.296.0"' in g
    GRADLE.write_text(g.replace("versionCode = 359","versionCode = 360").replace('versionName = "0.296.0"','versionName = "0.297.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.297.0/360 trocas",len(trocas))
if __name__ == "__main__": main()
