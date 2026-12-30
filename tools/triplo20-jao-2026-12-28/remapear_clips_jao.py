#!/usr/bin/env python3
"""Remapeia clips: 24 j20_* Jao substituem slot blend j2_b_* sem hit
do clip proprio/vizinho declarado, ticks/caixas intactos. Blend 82->58/942.
Versao 0.500.0/code563 -> 0.501.0/code564. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
VIZ = ["CLIP_TONTO_JAO","CLIP_CAIR_JAO","CLIP_ANDAR_TRAS_JAO",
 "CLIP_VITORIA_JAO","CLIP_ESQUIVA_JAO","CLIP_LEVANTAR_JAO",
 "CLIP_ENTRADA_JAO","CLIP_TAUNT_JAO","CLIP_ROLAMENTO_JAO",
 "CLIP_REC_AEREA_JAO","CLIP_POUSO_ANDAR_JAO","CLIP_DERROTA_JAO",
 "CLIP_AGACHAR_JAO","CLIP_APANHAR_JAO"]
PROPRIO = {
 "max": ["CLIP_MAX_JAO","CLIP_TAUNT_JAO"],
 "andar": ["CLIP_ANDAR_JAO","CLIP_ANDAR_INICIO_JAO","CLIP_ANDAR_FIM_JAO"],
 "bloquear": ["CLIP_BLOQUEAR_JAO","CLIP_ENTRAR_GUARDA_JAO"],
 "bloquear_agachado": ["CLIP_BLOQUEAR_AGACHADO_JAO","CLIP_ENTRAR_GUARDA_AGACHADO_JAO"],
 "agachar": ["CLIP_AGACHAR_JAO"],
 "levantar": ["CLIP_LEVANTAR_JAO"],
 "rec_aerea": ["CLIP_REC_AEREA_JAO","CLIP_APANHAR_AEREO_JAO"],
 "virar_corrida": ["CLIP_VIRAR_CORRIDA_JAO","CLIP_CORRER_JAO"],
 "descer_defesa": ["CLIP_DESCER_DEFESA_JAO","CLIP_DESCER_JAO"],
 "subir_defesa": ["CLIP_SUBIR_DEFESA_JAO","CLIP_SUBIR_JAO"],
 "pouso_corrida": ["CLIP_POUSO_CORRIDA_JAO","CLIP_FREDA_JAO"],
 "sair_guarda_agachado": ["CLIP_SAIR_GUARDA_AGACHADO_JAO","CLIP_SAIR_GUARDA_JAO"],
}
MAPA = {}
for base, clips in PROPRIO.items():
    for suf, frac in (("prep",0.15),("volta",0.9)):
        cand = clips + [c for c in VIZ if c not in clips]
        MAPA[f"{base}_{suf}"] = (cand, frac,
          "preparacao/volta ativa sem hit; vizinho declarado onde o clip proprio esgotou")
def main():
    kt = KT.read_text()
    if "TRIPLO20_JAO_2026_12_28" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"j20_{pose}"
        candidatos, frac_alvo, ressalva = MAPA[pose]; achou = None
        for cname in candidatos:
            if cname not in clips: continue
            ini, fim = clips[cname]
            frames = list(frame_re.finditer(kt[ini:fim])); cand = []
            for i, fm in enumerate(frames):
                token, params = fm.group(1), fm.group(3)
                if not token.startswith("j2_b_") or "hit" in params: continue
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
    linhas = "\n".join(f'        "j20_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.501.0 triplo20 Jao: canvas 520 pes na base\n"
           "    private fun fatorPoseJ2020261228(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseGl2020261228(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseGl2020261228(pose) ?:\n        fatorPoseJ2020261228(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"j20_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO19_JAO = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.501.0 triplo20 Jao (so joao; Sombra copia le a pasta joao)\n"
                    f"    private val POSES_PRELOAD_TRIPLO20_JAO = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO19_JAO\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, "                        POSES_PRELOAD_TRIPLO19_JAO +\n                        POSES_PRELOAD_TRIPLO20_JAO\n", 1)
    velho = 'private val VERSAO_JOGO = "0.500.0" /* TRIPLO20_GIL_2026_12_28'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.501.0" /* TRIPLO20_JAO_2026_12_28: '
            '24 poses novas j20_* do Jao Sequela preparacao/volta de max/andar/bloquear/bloquear_agachado/agachar/levantar/rec_aerea/virar_corrida/descer_defesa/subir_defesa/pouso_corrida/sair_guarda_agachado (folhas chroma magenta da direcao aprovada 2026-12-24 + contato triplo19, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, rosto magro alongado barba curta rala cavanhaque brinco gorro xadrez preto/branco camiseta branca geek jeans azul magro bracos finos proporcao igual demais) canvas 520, '
            'cada uma substituindo slot blend j2_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 82->58/942, Jao 456->480 poses novas); '
            'fatorPoseJ2020261228 1.1818f, preload so joao, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, max aura roxa grande nos pes, voltas le guarda, rec_aerea cambalhota, subir_volta de frente, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.500.0 /* TRIPLO20_GIL_2026_12_28')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 563" in g and 'versionName = "0.500.0"' in g
    GRADLE.write_text(g.replace("versionCode = 563","versionCode = 564").replace('versionName = "0.500.0"','versionName = "0.501.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i)
    print("versao 0.501.0/564 trocas",len(trocas), "blend", kt.count('QuadroAnim("j2_b_'))
if __name__ == "__main__": main()
