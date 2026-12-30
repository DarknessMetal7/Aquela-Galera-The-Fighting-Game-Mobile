#!/usr/bin/env python3
"""Remapeia clips: 24 so5_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 227->203/672.
Versao 0.308.0/371 -> 0.309.0/372. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_manto_surgindo": (["CLIP_ENTRADA_SOMBRA"], .5, ""),
 "taunt_garra_chamando": (["CLIP_TAUNT_SOMBRA"], .5, "garra baixa"),
 "vitoria_manto_aberto": (["CLIP_VITORIA_SOMBRA"], .5, ""),
 "tonto_capuz_baixo": (["CLIP_TONTO_SOMBRA"], .5, ""),
 "derrota_manto_chao": (["CLIP_DERROTA_SOMBRA"], .7, ""),
 "andar_passo_manto": (["CLIP_ANDAR_SOMBRA"], .5, ""),
 "correr_inclinado_manto": (["CLIP_CORRER_SOMBRA"], .5, "aereo inclinado"),
 "pular_subindo_garra": (["CLIP_PULAR_SOMBRA"], .3, "aereo"),
 "rolamento_manto_bola": (["CLIP_ROLAMENTO_SOMBRA"], .5, "bola sem rosto parcial"),
 "esquiva_manto_lateral": (["CLIP_ESQUIVA_SOMBRA"], .5, ""),
 "cair_manto_espalhado": (["CLIP_CAIR_SOMBRA"], .5, "aereo"),
 "levantar_garra_chao": (["CLIP_LEVANTAR_SOMBRA"], .5, ""),
 "rec_aerea_giro": (["CLIP_REC_AEREA_SOMBRA"], .5, "giro espiral"),
 "max_aura_roxa": (["CLIP_MAX_SOMBRA"], .5, "aura grande, garra semicerrada"),
 "freada_garra_chao": (["CLIP_FREDA_SOMBRA"], .5, ""),
 "apanhar_recua_manto": (["CLIP_APANHAR_SOMBRA"], .5, "costas parciais"),
 "apanhar_aereo_giro": (["CLIP_APANHAR_AEREO_SOMBRA"], .5, "giro espiral"),
 "bloquear_manto_frente": (["CLIP_BLOQUEAR_SOMBRA"], .5, "manto escudo"),
 "agachar_manto_baixo": (["CLIP_AGACHAR_SOMBRA"], .5, "garra semicerrada"),
 "dash_tras_manto_voando": (["CLIP_DASH_TRAS_SOMBRA"], .5, "aereo"),
 "virar_manto_lado": (["CLIP_VIRAR_SOMBRA"], .5, ""),
 "pouso_manto_aberto": (["CLIP_POUSO_SOMBRA"], .5, ""),
 "idle_garras_prontas": (["CLIP_IDLE_SOMBRA"], .5, ""),
 "impacto_guarda_manto": (["CLIP_IMPACTO_GUARDA_SOMBRA"], .5, ""),
}
def main():
    kt = KT.read_text()
    if "TRIPLO5_SOMBRA_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so5_{pose}"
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
    linhas = "\n".join(f'        "so5_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.309.0 triplo5 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo5Sombra20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu5Mushi20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu5Mushi20261226(pose) ?:\n        fatorPoseSo5Sombra20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so5_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO4_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.309.0 triplo5 Sombra (so sombra; copia sem duplicar)\n"
                    f"    private val POSES_PRELOAD_TRIPLO5_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO4_SOMBRA +\n"
    assert kt.count(ramo) == 1
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO5_SOMBRA +\n" + ramo, 1)
    velho = 'private val VERSAO_JOGO = "0.308.0" /* TRIPLO5_MUSHI_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.309.0" /* TRIPLO5_SOMBRA_2026_12_26: '
            '24 poses novas so5_* do Sombra (folhas chroma verde da folha D aprovada '
            '+ contato triplo4, conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) '
            'canvas 520, cada uma substituindo slot blend s2_b_* sem hit do clip semantico, '
            'ticks/caixas intactos (blend 227->203/672, Sombra 144->168 poses novas); '
            'fatorPoseSo5Sombra20261226 1.1818f, preload so sombra, copia sem duplicar; '
            'ressalvas max aura grande garra semicerrada, bloquear manto escudo, apanhar costas, rolamento bola; '
            'Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.308.0 /* TRIPLO5_MUSHI_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 371" in g and 'versionName = "0.308.0"' in g
    GRADLE.write_text(g.replace("versionCode = 371","versionCode = 372").replace('versionName = "0.308.0"','versionName = "0.309.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.309.0/372 trocas",len(trocas))
if __name__ == "__main__": main()
