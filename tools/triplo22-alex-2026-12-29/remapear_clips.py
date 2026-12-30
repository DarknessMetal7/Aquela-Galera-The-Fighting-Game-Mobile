#!/usr/bin/env python3
"""Remapeia clips: 24 a22_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 97->73/942.
Versao 0.516.0/code579 -> 0.517.0/code580. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "virar_defesa_prep": (["CLIP_VIRAR_DEFESA_ALEX"], 0.15, "preparacao ativa sem hit"),
 "virar_defesa_volta": (["CLIP_VIRAR_DEFESA_ALEX"], 0.9, "volta ativa sem hit"),
 "cair_prep": (["CLIP_CAIR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "cair_volta": (["CLIP_CAIR_ALEX"], 0.9, "volta ativa sem hit"),
 "levantar_prep": (["CLIP_LEVANTAR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "levantar_volta": (["CLIP_LEVANTAR_ALEX"], 0.9, "volta ativa sem hit"),
 "tonto_prep": (["CLIP_TONTO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "tonto_volta": (["CLIP_TONTO_ALEX"], 0.9, "volta ativa sem hit"),
 "virar_agachado_prep": (["CLIP_VIRAR_AGACHADO_ALEX", "CLIP_SAIR_GUARDA_AGACHADO_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "virar_agachado_volta": (["CLIP_VIRAR_AGACHADO_ALEX", "CLIP_SAIR_GUARDA_AGACHADO_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "pouso_prep": (["CLIP_POUSO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pouso_volta": (["CLIP_POUSO_ALEX"], 0.9, "volta ativa sem hit"),
 "pouso_corrida_prep": (["CLIP_POUSO_CORRIDA_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pouso_corrida_volta": (["CLIP_POUSO_CORRIDA_ALEX"], 0.9, "volta ativa sem hit"),
 "pouso_andar_prep": (["CLIP_POUSO_ANDAR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pouso_andar_volta": (["CLIP_POUSO_ANDAR_ALEX"], 0.9, "volta ativa sem hit"),
 "pouso_agachado_prep": (["CLIP_POUSO_AGACHADO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "pouso_agachado_volta": (["CLIP_POUSO_AGACHADO_ALEX"], 0.9, "volta ativa sem hit"),
 "entrar_guarda_prep": (["CLIP_ENTRAR_GUARDA_ALEX", "CLIP_VIRAR_DEFESA_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "entrar_guarda_volta": (["CLIP_ENTRAR_GUARDA_ALEX", "CLIP_VIRAR_DEFESA_ALEX"], 0.9, "volta ativa sem hit"),
 "sair_guarda_passo_prep": (["CLIP_SAIR_GUARDA_PASSO_ALEX", "CLIP_ANDAR_TRAS_ALEX", "CLIP_ANDAR_FIM_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "sair_guarda_passo_volta": (["CLIP_SAIR_GUARDA_PASSO_ALEX", "CLIP_ANDAR_TRAS_ALEX", "CLIP_ANDAR_FIM_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "entrar_guarda_agachado_prep": (["CLIP_ENTRAR_GUARDA_AGACHADO_ALEX", "CLIP_SAIR_GUARDA_AGACHADO_ALEX", "CLIP_IDLE_ALEX"], 0.15, "preparacao ativa sem hit"),
 "entrar_guarda_agachado_volta": (["CLIP_ENTRAR_GUARDA_AGACHADO_ALEX", "CLIP_SAIR_GUARDA_AGACHADO_ALEX", "CLIP_IDLE_ALEX"], 0.9, "volta ativa sem hit"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO22_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a22_{pose}"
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
    linhas = "\n".join(f'        "a22_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.517.0 triplo22 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2220261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2220261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2220261229(pose) ?:\n        fatorPoseA2220261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a22_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO22_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.517.0 triplo22 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO22_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO21_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO22_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.516.0" /* TRIPLO22_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.517.0" /* TRIPLO22_ALEX_2026_12_29: '
            '24 poses novas a22_* do Alex preparacao/volta de virar_defesa/cair/levantar/tonto/virar_agachado/pouso/pouso_corrida/pouso_andar/pouso_agachado/entrar_guarda/sair_guarda_passo/entrar_guarda_agachado (folhas chroma magenta da opcao D + contato triplo21, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 97->73/942, Alex 504->528 poses novas); '
            'fatorPoseA2220261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, sorriso largo, voltas le guarda, cair diagonal, tonto estrelas, efeitos azuis nos pes em virar_agachado/pouso, pouso_corrida no ar, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.516.0 /* TRIPLO22_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 579" in g and 'versionName = "0.516.0"' in g
    GRADLE.write_text(g.replace("versionCode = 579","versionCode = 580").replace('versionName = "0.516.0"','versionName = "0.517.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.517.0/580 trocas",len(trocas))
if __name__ == "__main__": main()
