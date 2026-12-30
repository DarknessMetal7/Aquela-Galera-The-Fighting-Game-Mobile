#!/usr/bin/env python3
"""Remapeia clips: 24 p17_* Piu substituem slot blend p_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 162->138/942.
Versao 0.462.0/code525 -> 0.463.0/code526. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "rodado_prep": (["CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_FORTE","CLIP_PIU_RODADO_CURTO","CLIP_PIU_RODADO_ESFORCADO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "rodado_volta": (["CLIP_PIU_CHUTE_RODADO","CLIP_PIU_RODADO_FORTE","CLIP_PIU_RODADO_CURTO","CLIP_PIU_RODADO_ESFORCADO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "agarrao_prep": (["CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "agarrao sem clip proprio; vizinho declarado sem hit vizinho declarado se clip proprio esgotar"),
 "agarrao_volta": (["CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "especial_prep": (["CLIP_PIU_ESFORCO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "especial_volta": (["CLIP_PIU_ESFORCO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "super_prep": (["CLIP_PIU_BEAT_FINAL","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "super_volta": (["CLIP_PIU_BEAT_FINAL","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "max_prep": (["CLIP_MAX_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "max_volta": (["CLIP_MAX_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "empurrao_prep": (["CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "empurrao_volta": (["CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "recuo_prep": (["CLIP_PIU_RECUO_TROPECANDO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "recuo_volta": (["CLIP_PIU_RECUO_TROPECANDO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "aereo_prep": (["CLIP_PIU_CHUTE_AEREO","CLIP_PIU_SOCO_AEREO","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "aereo_volta": (["CLIP_PIU_CHUTE_AEREO","CLIP_PULAR_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "vitoria_prep": (["CLIP_VITORIA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "vitoria_volta": (["CLIP_VITORIA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "andar_prep": (["CLIP_ANDAR_PIU","CLIP_IDLE_PIU","CLIP_AGACHAR_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "andar_volta": (["CLIP_ANDAR_PIU","CLIP_IDLE_PIU","CLIP_AGACHAR_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "tonto_prep": (["CLIP_TONTO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "tonto_volta": (["CLIP_TONTO_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
 "esquiva_prep": (["CLIP_ESQUIVA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.15, "preparacao ativa sem hit vizinho declarado se clip proprio esgotar"),
 "esquiva_volta": (["CLIP_ESQUIVA_PIU","CLIP_AGACHAR_PIU","CLIP_IDLE_PIU","CLIP_VITORIA_PIU","CLIP_ANDAR_PIU","CLIP_TONTO_PIU","CLIP_ESQUIVA_PIU","CLIP_CAIR_PIU","CLIP_LEVANTAR_PIU","CLIP_ROLAMENTO_PIU","CLIP_REC_AEREA_PIU","CLIP_ANDAR_TRAS_PIU","CLIP_IMPACTO_GUARDA_AGACHADO_PIU","CLIP_ENTRADA_PIU","CLIP_PULAR_PIU"], 0.9, "volta ativa sem hit vizinho declarado se clip proprio esgotar"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO17_PIU_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"p17_{pose}"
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
    linhas = "\n".join(f'        "p17_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.463.0 triplo17 Piu: canvas 520 pes na base\n"
           "    private fun fatorPoseP1720261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseA1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseA1720261228(pose) ?:\n        fatorPoseP1720261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"p17_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17_ALEX = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.463.0 triplo17 Piu (so piu; Sombra copia le a pasta piu)\n"
                    f"    private val POSES_PRELOAD_TRIPLO17_PIU = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO16_PIU +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO17_PIU +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.462.0" /* TRIPLO17_ALEX_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.463.0" /* TRIPLO17_PIU_2026_12_28: '
            '24 poses novas p17_* do Piu preparacao/volta de rodado/agarrao/especial/super/max/empurrao/recuo/aereo/vitoria/andar/tonto/esquiva (folhas chroma magenta da opcao C cordao reto + contato triplo16, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend p_b_* sem hit do clip do golpe, ticks/caixas '
            'intactos (blend 162->138/942, Piu 384->408 poses novas); '
            'fatorPoseP1720261228 1.1818f, preload so piu, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, cordao medalhao nem sempre reto, agarrao/empurrao palmas abertas, super aura azul grande, max chama nos pes, recuo bracos abertos, vitoria sorriso, tonto mao na testa, esquiva le agachar, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.462.0 /* TRIPLO17_ALEX_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 525" in g and 'versionName = "0.462.0"' in g
    GRADLE.write_text(g.replace("versionCode = 525","versionCode = 526").replace('versionName = "0.462.0"','versionName = "0.463.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.463.0/526 trocas",len(trocas))
if __name__ == "__main__": main()
