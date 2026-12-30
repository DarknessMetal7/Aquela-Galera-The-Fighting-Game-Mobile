#!/usr/bin/env python3
"""Remapeia clips: 24 p18_* Piu substituem slot blend p_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 138->114/942.
Versao 0.473.0/code536 -> 0.474.0/code537. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "entrada_prep": (["CLIP_ENTRADA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "entrada_volta": (["CLIP_ENTRADA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_prep": (["CLIP_TAUNT_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "taunt_volta": (["CLIP_TAUNT_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_prep": (["CLIP_PULAR_PIU","CLIP_REC_AEREA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "pular_volta": (["CLIP_PULAR_PIU","CLIP_REC_AEREA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_prep": (["CLIP_APANHAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "apanhar_volta": (["CLIP_APANHAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_prep": (["CLIP_BLOQUEAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "bloquear_volta": (["CLIP_BLOQUEAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_prep": (["CLIP_AGACHAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "agachar_volta": (["CLIP_AGACHAR_PIU","CLIP_BLOQUEAR_AGACHADO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_prep": (["CLIP_CAIR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "cair_volta": (["CLIP_CAIR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_prep": (["CLIP_LEVANTAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "levantar_volta": (["CLIP_LEVANTAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_prep": (["CLIP_ROLAMENTO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rolamento_volta": (["CLIP_ROLAMENTO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (["CLIP_ESQUIVA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (["CLIP_ESQUIVA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_prep": (["CLIP_REC_AEREA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "rec_aerea_volta": (["CLIP_REC_AEREA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_prep": (["CLIP_ANDAR_TRAS_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotar"),
 "andar_tras_volta": (["CLIP_ANDAR_TRAS_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO18_PIU_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p18_{pose}"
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
    linhas = "\n".join(f'        "p18_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.474.0 triplo18 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP1820261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA1820261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA1820261228(pose) ?:\n        fatorPoseP1820261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p18_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO18_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.474.0 triplo18 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO18_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO17_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO18_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.473.0" /* TRIPLO18_ALEX_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.474.0" /* TRIPLO18_PIU_2026_12_28: '
            '24 poses novas p18_* do Piu preparacao/volta de entrada/taunt/pular/apanhar/bloquear/agachar/cair/levantar/rolamento/esquiva/rec_aerea/andar_tras (folhas chroma magenta da opcao C cordao reto + contato triplo17, bone azul-branco pra tras camiseta/jeans azuis cordao dourado reto centrado magro sem pato/microfone/notas, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 138->114/942, Piu 408->432 poses novas); '
            'fatorPoseP1820261228 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, taunt palma aberta, voltas le guarda, cair horizontal, rolamento prep le agachar, esquiva le dash, rec_aerea prep cambalhota, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.473.0 /* TRIPLO18_ALEX_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 536" in g and 'versionName = "0.473.0"' in g
    GRADLE.write_text(g.replace("versionCode = 536","versionCode = 537").replace('versionName = "0.473.0"','versionName = "0.474.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.474.0/537 trocas",len(trocas))
if __name__ == "__main__": main()
