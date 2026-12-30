#!/usr/bin/env python3
"""Remapeia clips: 24 so3_* Sombra substituem slot blend s2_b_* sem hit
do clip semantico, ticks/caixas intactos. Blend 275->251/672.
Versao 0.288.0/351 -> 0.289.0/352. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "vitoria_manto_aberto": (["CLIP_VITORIA_SOMBRA"], 0.75, ""),
 "esquiva_recuo_baixo": (["CLIP_ESQUIVA_SOMBRA"], 0.6, ""),
 "cair_rolando_manto": (["CLIP_CAIR_SOMBRA"], 0.65, "aereo"),
 "levantar_apoio_garra": (["CLIP_LEVANTAR_SOMBRA"], 0.35, ""),
 "rolamento_meio_manto": (["CLIP_ROLAMENTO_SOMBRA"], 0.5, ""),
 "max_energia_subindo": (["CLIP_MAX_SOMBRA"], 0.8, "fumaca franja verde leve"),
 "taunt_garra_levantada": (["CLIP_TAUNT_SOMBRA"], 0.6, "garra semicerrada"),
 "derrota_ajoelhado_manto": (["CLIP_DERROTA_SOMBRA"], 0.8, ""),
 "entrada_manto_vento": (["CLIP_ENTRADA_SOMBRA"], 0.35, ""),
 "andar_passo_cruzado": (["CLIP_ANDAR_SOMBRA"], 0.5, ""),
 "correr_passada_baixa": (["CLIP_CORRER_SOMBRA"], 0.5, ""),
 "apanhar_aereo_manto": (["CLIP_APANHAR_AEREO_SOMBRA"], 0.65, "aereo"),
 "rec_aerea_giro_manto": (["CLIP_REC_AEREA_SOMBRA"], 0.5, "aereo"),
 "apanhar_costas_curvado": (["CLIP_APANHAR_SOMBRA"], 0.65, ""),
 "bloquear_manto_frente": (["CLIP_BLOQUEAR_SOMBRA"], 0.5, "guarda X vizinha"),
 "bloquear_agachado_baixo": (["CLIP_BLOQUEAR_AGACHADO_SOMBRA"], 0.5, "guarda X vizinha"),
 "pular_subida_garra": (["CLIP_PULAR_SOMBRA"], 0.4, "aereo"),
 "agachar_manto_chao": (["CLIP_AGACHAR_SOMBRA"], 0.6, ""),
 "pouso_agachado_manto": (["CLIP_POUSO_AGACHADO_SOMBRA"], 0.5, ""),
 "impacto_guarda_agachado_recua": (["CLIP_IMPACTO_GUARDA_AGACHADO_SOMBRA"], 0.5, "le recuo em pe"),
 "sair_guarda_passo": (["CLIP_SAIR_GUARDA_SOMBRA"], 0.5, ""),
 "entrar_guarda_agachado": (["CLIP_ENTRAR_GUARDA_AGACHADO_SOMBRA"], 0.5, "semi-agachado"),
 "dash_tras_manto": (["CLIP_DASH_TRAS_SOMBRA"], 0.5, ""),
 "virar_olhar_ombro": (["CLIP_VIRAR_SOMBRA"], 0.5, "costas parciais"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO3_SOMBRA_2026_12_26" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"so3_{pose}"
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
    linhas = "\n".join(f'        "so3_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.289.0 triplo3 Sombra: canvas 520 pes na base\n"
           "    private fun fatorPoseSo3Sombra20261226(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseMu3Mushi20261226(pose) ?:\n        1f"
    assert kt.count(ancora) == 1
    kt = kt.replace(ancora, "        fatorPoseMu3Mushi20261226(pose) ?:\n        fatorPoseSo3Sombra20261226(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"so3_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO2_SOMBRA = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.289.0 triplo3 Sombra (so sombra; copia le a pasta do copiado)\n"
                    f"    private val POSES_PRELOAD_TRIPLO3_SOMBRA = listOf({lista})\n\n"+ancora_pre, 1)
    # ramo preload alex
    ramo = "POSES_PRELOAD_HISTORIA_SOMBRA"
    # segunda ocorrencia e o uso no ramo
    idxs = [m.start() for m in re.finditer(ramo, kt)]
    assert len(idxs) >= 2, idxs
    pos = idxs[-1] + len(ramo)
    kt = kt[:pos] + " +\n                        POSES_PRELOAD_TRIPLO3_SOMBRA" + kt[pos:]
    velho = 'private val VERSAO_JOGO = "0.288.0" /* TRIPLO3_MUSHI_2026_12_26'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.289.0" /* TRIPLO3_SOMBRA_2026_12_26: '
            '24 poses novas so3_* do Sombra (folhas chroma verde da folha D, '
            'conferidas, nenhuma descartada, sem aprovacao do Guigo) canvas 520, cada uma '
            'substituindo slot blend s2_b_* sem hit do clip semantico, ticks/caixas intactos '
            '(blend 275->251/672, Sombra 96->120 poses novas); fatorPoseSo3Sombra20261226 1.1818f, '
            'preload so sombra, copia sem duplicar, sem texto do que copiou; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.288.0 /* TRIPLO3_MUSHI_2026_12_26')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 351" in g and 'versionName = "0.288.0"' in g
    GRADLE.write_text(g.replace("versionCode = 351","versionCode = 352").replace('versionName = "0.288.0"','versionName = "0.289.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.289.0/352 trocas",len(trocas))
if __name__ == "__main__": main()
