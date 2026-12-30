#!/usr/bin/env python3
"""Remapeia clips: 24 a17_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 217->193/942.
Versao 0.461.0/code524 -> 0.462.0/code525. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "avanco_prep": (["CLIP_ALEX_AVANCO_RAPIDO","CLIP_ALEX_AVANCO_BAIXO","CLIP_ALEX_AVANCO_BAIXO_FORTE"], 0.15, "preparacao ativa sem hit"),
 "avanco_volta": (["CLIP_ALEX_AVANCO_RAPIDO","CLIP_ALEX_AVANCO_BAIXO","CLIP_ALEX_AVANCO_BAIXO_FORTE"], 0.9, "volta ativa sem hit"),
 "agarrao_prep": (["CLIP_ALEX_EMPURRAO_CD","CLIP_AGACHAR_ALEX","CLIP_ENTRADA_ALEX"], 0.15, "agarrao sem clip proprio; vizinho declarado sem hit"),
 "agarrao_volta": (["CLIP_ALEX_EMPURRAO_CD","CLIP_AGACHAR_ALEX","CLIP_ENTRADA_ALEX"], 0.9, "volta ativa sem hit"),
 "especial_prep": (["CLIP_ALEX_SUMICO_CURTO","CLIP_ALEX_SUMICO_COSTAS","CLIP_ALEX_CORTE_COSTAS"], 0.15, "preparacao ativa sem hit"),
 "especial_volta": (["CLIP_ALEX_SUMICO_CURTO","CLIP_ALEX_SUMICO_COSTAS","CLIP_ALEX_CORTE_COSTAS"], 0.9, "volta ativa sem hit"),
 "super_prep": (["CLIP_ALEX_SUMICO_COSTAS","CLIP_ALEX_CORTE_COSTAS"], 0.15, "preparacao ativa sem hit"),
 "super_volta": (["CLIP_ALEX_SUMICO_COSTAS","CLIP_ALEX_CORTE_COSTAS"], 0.9, "volta ativa sem hit"),
 "max_prep": (["CLIP_MAX_ALEX"], 0.15, "preparacao ativa sem hit"),
 "max_volta": (["CLIP_MAX_ALEX"], 0.9, "volta ativa sem hit"),
 "empurrao_prep": (["CLIP_ALEX_EMPURRAO_CD","CLIP_AGACHAR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "empurrao_volta": (["CLIP_ALEX_EMPURRAO_CD","CLIP_AGACHAR_ALEX"], 0.9, "volta ativa sem hit"),
 "recuo_prep": (["CLIP_DASH_TRAS_ALEX","CLIP_ANDAR_TRAS_ALEX"], 0.15, "preparacao ativa sem hit"),
 "recuo_volta": (["CLIP_DASH_TRAS_ALEX","CLIP_ANDAR_TRAS_ALEX"], 0.9, "volta ativa sem hit"),
 "aereo_prep": (["CLIP_ALEX_CHUTE_AEREO","CLIP_ALEX_SOCO_AEREO"], 0.15, "preparacao ativa sem hit"),
 "aereo_volta": (["CLIP_ALEX_CHUTE_AEREO","CLIP_ALEX_SOCO_AEREO"], 0.9, "volta ativa sem hit"),
 "vitoria_prep": (["CLIP_VITORIA_ALEX"], 0.15, "preparacao ativa sem hit"),
 "vitoria_volta": (["CLIP_VITORIA_ALEX"], 0.9, "volta ativa sem hit"),
 "andar_prep": (["CLIP_ANDAR_ALEX","CLIP_ANDAR_INICIO_ALEX","CLIP_ANDAR_FIM_ALEX"], 0.15, "preparacao ativa sem hit"),
 "andar_volta": (["CLIP_ANDAR_ALEX","CLIP_ANDAR_INICIO_ALEX","CLIP_ANDAR_FIM_ALEX"], 0.9, "volta ativa sem hit"),
 "tonto_prep": (["CLIP_TONTO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_ALEX"], 0.9, "volta ativa sem hit"),
 "esquiva_prep": (["CLIP_ESQUIVA_ALEX","CLIP_ROLAMENTO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_ALEX","CLIP_ROLAMENTO_ALEX"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO17_ALEX_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a17_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("a_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "a17_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.462.0 triplo17 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA1720261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN1720261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN1720261228(pose) ?:\n        fatorPoseA1720261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a17_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO17_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.462.0 triplo17 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO17_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO16_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO17_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.461.0" /* TRIPLO17_NUSCAS_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.462.0" /* TRIPLO17_ALEX_2026_12_28: '
            '24 poses novas a17_* do Alex preparacao/volta de avanco/agarrao/especial/super/max/empurrao/recuo/aereo/vitoria/andar/tonto/esquiva (folhas chroma magenta da opcao D + contato triplo16, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 217->193/942, Alex 384->408 poses novas); '
            'fatorPoseA1720261228 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, agarrao/empurrao palmas abertas, especial pos-imagens azuis grandes, super/MAX aura azul grande, recuo le pulo, tonto estrelas mao na testa, voltas le guarda, ativas sem hit; Jhonatan fora; local sem subir, nao pronto */ '
            '// 0.461.0 /* TRIPLO17_NUSCAS_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 524" in g and 'versionName = "0.461.0"' in g
    GRADLE.write_text(g.replace("versionCode = 524","versionCode = 525").replace('versionName = "0.461.0"','versionName = "0.462.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.462.0/525 trocas",len(trocas))
if __name__ == "__main__": main()
