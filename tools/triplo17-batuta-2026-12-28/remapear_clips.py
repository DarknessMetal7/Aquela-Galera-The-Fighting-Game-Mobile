#!/usr/bin/env python3
"""Remapeia clips: 24 bt17_* Batuta substituem slot blend v_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 180->156/928.
Versao 0.459.0/code522 -> 0.460.0/code523. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "ombrada_prep": (["CLIP_BATUTA_OMBRADA","CLIP_CORRIDA_INICIO_BATUTA","CLIP_VIRAR_CORRIDA_BATUTA","CLIP_ENTRADA_BATUTA"], 0.15, "clip proprio sem blend livre; vizinho declarado sem hit"),
 "ombrada_volta": (["CLIP_BATUTA_OMBRADA","CLIP_CORRIDA_INICIO_BATUTA","CLIP_VIRAR_CORRIDA_BATUTA","CLIP_ENTRADA_BATUTA"], 0.9, "volta ativa sem hit"),
 "agarrao_prep": (["CLIP_BATUTA_AGARRAO_FORTE","CLIP_AGACHAR_BATUTA","CLIP_BLOQUEAR_AGACHADO_BATUTA","CLIP_ENTRADA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "agarrao_volta": (["CLIP_BATUTA_AGARRAO_FORTE","CLIP_AGACHAR_BATUTA","CLIP_BLOQUEAR_AGACHADO_BATUTA","CLIP_ENTRADA_BATUTA"], 0.9, "volta ativa sem hit"),
 "sismico_prep": (["CLIP_BATUTA_PUNHO_SISMICO","CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA","CLIP_AGACHAR_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "sismico_volta": (["CLIP_BATUTA_PUNHO_SISMICO","CLIP_IMPACTO_GUARDA_AGACHADO_BATUTA","CLIP_AGACHAR_BATUTA"], 0.9, "volta ativa sem hit"),
 "especial_prep": (["CLIP_BATUTA_PUNHO_ESPECIAL","CLIP_TAUNT_BATUTA","CLIP_IMPACTO_GUARDA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "especial_volta": (["CLIP_BATUTA_PUNHO_ESPECIAL","CLIP_TAUNT_BATUTA","CLIP_IMPACTO_GUARDA_BATUTA"], 0.9, "volta ativa sem hit"),
 "onda_prep": (["CLIP_BATUTA_ONDA_GIGANTE","CLIP_VITORIA_BATUTA","CLIP_TAUNT_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "onda_volta": (["CLIP_BATUTA_ONDA_GIGANTE","CLIP_VITORIA_BATUTA","CLIP_TAUNT_BATUTA"], 0.9, "volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_BATUTA"], 0.9, "volta ativa sem hit"),
 "recuo_prep": (["CLIP_BATUTA_RECUO_GUARDA","CLIP_SAIR_GUARDA_BATUTA","CLIP_VIRAR_DEFESA_BATUTA","CLIP_ANDAR_TRAS_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "recuo_volta": (["CLIP_BATUTA_RECUO_GUARDA","CLIP_SAIR_GUARDA_BATUTA","CLIP_VIRAR_DEFESA_BATUTA","CLIP_ANDAR_TRAS_BATUTA"], 0.9, "volta ativa sem hit"),
 "aereo_prep": (["CLIP_BATUTA_SOCO_AEREO","CLIP_BATUTA_CHUTE_AEREO"], 0.15, "preparacao ativa sem hit"),
 "aereo_volta": (["CLIP_BATUTA_SOCO_AEREO","CLIP_BATUTA_CHUTE_AEREO"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_BATUTA"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_BATUTA","CLIP_ANDAR_INICIO_BATUTA","CLIP_ANDAR_FIM_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_BATUTA","CLIP_ANDAR_FIM_BATUTA","CLIP_ANDAR_INICIO_BATUTA"], 0.9, "volta ativa sem hit"),
 "tonto_prep": (["CLIP_TONTO_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_BATUTA"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_BATUTA","CLIP_ROLAMENTO_BATUTA"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_BATUTA","CLIP_ROLAMENTO_BATUTA"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO17_BATUTA_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"bt17_{pose}"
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
    linhas = "\n".join(f'        "bt17_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.460.0 triplo17 Batuta: canvas 520 pes na base\n"
           "    private fun fatorPoseBt1720261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseDk1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseDk1720261228(pose) ?:\n        fatorPoseBt1720261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"bt17_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17 = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.460.0 triplo17 Batuta (so rodolpho; Sombra copia le a pasta rodolpho)\n"
                    f"    private val POSES_PRELOAD_TRIPLO17_BATUTA = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO16_BATUTA +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO17_BATUTA +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.459.0" /* TRIPLO17_DARKNESS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.460.0" /* TRIPLO17_BATUTA_2026_12_28: '
            '24 poses novas bt17_* do Batuta preparacao/volta de ombrada/agarrao/sismico/especial/onda/max/recuo/aereo/vitoria/andar/tonto/esquiva (folhas chroma verde da opcao D + contato triplo16, barbudo fade alargador braco tatuado regata/bermuda cargo pretas pulseiras de cravo, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend v_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 180->156/928, Batuta 432->456 poses novas); '
            'fatorPoseBt1720261228 1.1818f, preload so rodolpho, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, agarrao prep palmas abertas, especial aura leve, vitoria prep punho alto, tonto prep cabeca baixa, esquiva prep agachado, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.459.0 /* TRIPLO17_DARKNESS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 522" in g and 'versionName = "0.459.0"' in g
    GRADLE.write_text(g.replace('versionName = "0.459.0"','versionName = "0.460.0"')
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.460.0/523 trocas",len(trocas))
if __name__ == "__main__": main()
