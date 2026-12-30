#!/usr/bin/env python3
"""Remapeia clips: 24 mu18_* Mushi substituem slot blend m2_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 41->17/912.
Versao 0.474.0/code537 -> 0.475.0/code538. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (["CLIP_ENTRADA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_prep": (["CLIP_TAUNT_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_volta": (["CLIP_TAUNT_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_prep": (["CLIP_PULAR_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_volta": (["CLIP_PULAR_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (["CLIP_APANHAR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_volta": (["CLIP_APANHAR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_prep": (["CLIP_BLOQUEAR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_volta": (["CLIP_BLOQUEAR_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (["CLIP_AGACHAR_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (["CLIP_AGACHAR_MUSHI","CLIP_BLOQUEAR_AGACHADO_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (["CLIP_CAIR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_volta": (["CLIP_CAIR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_prep": (["CLIP_LEVANTAR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_volta": (["CLIP_LEVANTAR_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (["CLIP_ROLAMENTO_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_volta": (["CLIP_ROLAMENTO_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (["CLIP_ESQUIVA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (["CLIP_ESQUIVA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (["CLIP_ANDAR_TRAS_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (["CLIP_ANDAR_TRAS_MUSHI","CLIP_AGACHAR_MUSHI","CLIP_IDLE_MUSHI","CLIP_VITORIA_MUSHI","CLIP_ANDAR_MUSHI","CLIP_TONTO_MUSHI","CLIP_ESQUIVA_MUSHI","CLIP_CAIR_MUSHI","CLIP_LEVANTAR_MUSHI","CLIP_ROLAMENTO_MUSHI","CLIP_REC_AEREA_MUSHI","CLIP_ANDAR_TRAS_MUSHI","CLIP_IMPACTO_GUARDA_AGACHADO_MUSHI","CLIP_ENTRADA_MUSHI","CLIP_PULAR_MUSHI"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO18_MUSHI_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"mu18_{pose}"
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
    linhas = "\n".join(f'        "mu18_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.475.0 triplo18 Mushi: canvas 520 pes na base\n"
           "    private fun fatorPoseMu1820261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseP1820261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseP1820261228(pose) ?:\n        fatorPoseMu1820261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"mu18_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_PIU = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.475.0 triplo18 Mushi (so mushi; Sombra copia le a pasta mushi)\n"
                    f"    private val POSES_PRELOAD_TRIPLO18_MUSHI = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO17_MUSHI +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO18_MUSHI +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.474.0" /* TRIPLO18_PIU_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.475.0" /* TRIPLO18_MUSHI_2026_12_28: '
            '24 poses novas mu18_* do Mushi preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras (folhas chroma magenta da opcao E + contato triplo17, camiseta vermelha lisa cargo cinza-escuro tenis azul cabelo cacheado escuro bigode/cavanhaque pequeno judo sem avental/raio azul, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend m2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 41->17/912, Mushi 408->432 poses novas); '
            'fatorPoseMu1820261228 1.1818f, preload so mushi, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, taunt palma aberta, voltas le guarda, cair horizontal, rolamento prep engatinhando sem bola, esquiva le agachar, rec_aerea prep encolhido, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.474.0 /* TRIPLO18_PIU_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 537" in g and 'versionName = "0.474.0"' in g
    GRADLE.write_text(g.replace("versionCode = 537","versionCode = 538").replace('versionName = "0.474.0"','versionName = "0.475.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.475.0/538 trocas",len(trocas))
if __name__ == "__main__": main()
