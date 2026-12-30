#!/usr/bin/env python3
"""Remapeia clips: 24 so4_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 251->227/672.
Versao 0.297.0/360 -> 0.298.0/361. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "bloquear_garras_cruzadas": (["CLIP_BLOQUEAR_SOMBRA"], .5, ""),
 "bloquear_agachado_manto": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], .5, ""),
 "agachar_descendo_manto": (["CLIP_AGACHAR_SOMBRA"], .6, ""),
 "impacto_guarda_recua": (["CLIP_IMPACTO_GUARDA_SOMBRA"], .5, ""),
 "impacto_guarda_agachado_baixo": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA"], .5, ""),
 "apanhar_aereo_arqueado": (["CLIP_APANHAR_AEREO_SOMBRA"], .5, "aereo"),
 "tonto_manto_bambaleando": (["CLIP_TONTO_SOMBRA"], .5, ""),
 "andar_tras_passo_manto": (["CLIP_ANDAR_TRAS_SOMBRA","CLIP_ANDAR_SOMBRA"], .5, "andar tras sem blend; slot andar"),
 "dash_frente_manto": (["CLIP_DASH_FRENTE_SOMBRA","CLIP_CORRIDA_INICIO_SOMBRA"], .5, "aereo"),
 "dash_tras_passo_manto": (["CLIP_DASH_TRAS_SOMBRA"], .5, "aereo inclinado"),
 "virar_giro_manto": (["CLIP_VIRAR_SOMBRA"], .5, "manto girando"),
 "virar_agachado_giro": (["CLIP_VIRAR_AGACHADO_SOMBRA"], .5, "mao no chao"),
 "pouso_garra_chao": (["CLIP_POUSO_SOMBRA"], .5, ""),
 "pouso_agachado_garra_chao": (["CLIP_POUSO_AGACHADO_SOMBRA"], .5, "mao no chao"),
 "entrar_guarda_passo": (["CLIP_ENTRAR_GUARDA_SOMBRA"], .5, ""),
 "sair_guarda_agachado_passo": (["CLIP_SAIR_GUARDA_AGACHADO_SOMBRA","CLIP_SAIR_GUARDA_SOMBRA"], .5, ""),
 "subir_guarda_passo": (["CLIP_SUBIR_SOMBRA"], .5, ""),
 "descer_guarda_passo": (["CLIP_DESCER_SOMBRA"], .5, ""),
 "pre_pulo_agachado_manto": (["CLIP_PRE_PULO_SOMBRA","CLIP_PULAR_SOMBRA"], .1, ""),
 "idle_manto_ondulando": (["CLIP_IDLE_SOMBRA"], .5, ""),
 "apanhar_giro_costas": (["CLIP_APANHAR_SOMBRA"], .5, "costas parciais"),
 "esquiva_giro_baixo": (["CLIP_ESQUIVA_SOMBRA"], .5, "manto em espiral"),
 "correr_manto_voando": (["CLIP_CORRER_SOMBRA"], .5, ""),
 "pular_descendo_garra": (["CLIP_PULAR_SOMBRA"], .7, "aereo descendo"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO4_SOMBRA_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so4_{pose}"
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
    linhas = "\n".join(f'        "so4_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.298.0 triplo4 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo4Sombra20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu4Mushi20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu4Mushi20261226(pose) ?:\n        fatorPoseSo4Sombra20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so4_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO3_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.298.0 triplo4 Sombra (so sombra; copia sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO4_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO3_SOMBRA\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO4_SOMBRA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.297.0" /* TRIPLO4_MUSHI_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.298.0" /* TRIPLO4_SOMBRA_2026_12_26: '
            '24 poses novas so4_* do Sombra (folhas chroma verde da folha D aprovada '
            '+ contato triplo3, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend s2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 251->227/672, Sombra 120->144 poses novas); '
            'fatorPoseSo4Sombra20261226 1.1818f, preload so sombra, copia sem duplicar; '
            'ressalvas dash_tras aereo inclinado, virar manto girando, esquiva espiral, apanhar costas; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.297.0 /* TRIPLO4_MUSHI_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 360" in g and 'versionName = "0.297.0"' in g
    GRADLE.write_text(g.replace("versionCode = 360","versionCode = 361").replace('versionName = "0.297.0"','versionName = "0.298.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.298.0/361 trocas",len(trocas))
if __name__ == "__main__": main()
