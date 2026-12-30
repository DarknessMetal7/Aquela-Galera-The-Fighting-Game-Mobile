#!/usr/bin/env python3
"""Remapeia clips: 24 a21_* Alex substituem slot blend a_b_* sem hit
do clip do golpe, ticks/caixas intactos. Blend 121->97/942.
Versao 0.505.0/code568 -> 0.506.0/code569. Idempotente pelo marcador."""
import json, re
from pathlib import Path
BASE = Path(__file__).resolve().parents[3]
KT = BASE/"mobile/app/src/main/java/br/com/darknessmetal7/guigofighters/MainActivity.kt"
GRADLE = BASE/"mobile/app/build.gradle.kts"
MAN = json.loads((Path(__file__).parent/"manifesto-assets.json").read_text())
MAPA = {
 "taunt_prep": (["CLIP_TAUNT_ALEX","CLIP_ENTRADA_ALEX","CLIP_VITORIA_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado, clip proprio sem slot blend"),
 "taunt_volta": (["CLIP_TAUNT_ALEX","CLIP_ENTRADA_ALEX","CLIP_VITORIA_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado, clip proprio sem slot blend"),
 "vitoria_prep": (["CLIP_VITORIA_ALEX","CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "vitoria_volta": (["CLIP_VITORIA_ALEX","CLIP_ENTRADA_ALEX","CLIP_TAUNT_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "apanhar_aereo_prep": (["CLIP_APANHAR_AEREO_ALEX","CLIP_APANHAR_ALEX","CLIP_CAIR_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "apanhar_aereo_volta": (["CLIP_APANHAR_AEREO_ALEX","CLIP_APANHAR_ALEX","CLIP_CAIR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "tonto_prep": (["CLIP_TONTO_ALEX","CLIP_APANHAR_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "tonto_volta": (["CLIP_TONTO_ALEX","CLIP_APANHAR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "cair_prep": (["CLIP_CAIR_ALEX","CLIP_DERROTA_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "cair_volta": (["CLIP_CAIR_ALEX","CLIP_DERROTA_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "rolamento_prep": (["CLIP_ROLAMENTO_ALEX","CLIP_ESQUIVA_ALEX"], 0.15, "preparacao ativa sem hit"),
 "rolamento_volta": (["CLIP_ROLAMENTO_ALEX","CLIP_ESQUIVA_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "esquiva_prep": (["CLIP_ESQUIVA_ALEX","CLIP_ROLAMENTO_ALEX"], 0.15, "preparacao ativa sem hit"),
 "esquiva_volta": (["CLIP_ESQUIVA_ALEX","CLIP_ROLAMENTO_ALEX"], 0.9, "volta ativa sem hit"),
 "andar_tras_prep": (["CLIP_ANDAR_TRAS_ALEX","CLIP_ANDAR_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "andar_tras_volta": (["CLIP_ANDAR_TRAS_ALEX","CLIP_ANDAR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "impacto_guarda_prep": (["CLIP_IMPACTO_GUARDA_ALEX","CLIP_BLOQUEAR_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "impacto_guarda_volta": (["CLIP_IMPACTO_GUARDA_ALEX","CLIP_BLOQUEAR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "impacto_guarda_agachado_prep": (["CLIP_IMPACTO_GUARDA_ALEX","CLIP_BLOQUEAR_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "impacto_guarda_agachado_volta": (["CLIP_IMPACTO_GUARDA_ALEX","CLIP_BLOQUEAR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "derrota_prep": (["CLIP_DERROTA_ALEX","CLIP_CAIR_ALEX"], 0.15, "preparacao ativa sem hit"),
 "derrota_volta": (["CLIP_DERROTA_ALEX","CLIP_CAIR_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "sair_guarda_prep": (["CLIP_SAIR_GUARDA_ALEX","CLIP_IDLE_ALEX","CLIP_ENTRAR_GUARDA_ALEX"], 0.15, "preparacao ativa sem hit; vizinho declarado se clip proprio esgotou"),
 "sair_guarda_volta": (["CLIP_SAIR_GUARDA_ALEX","CLIP_IDLE_ALEX","CLIP_ENTRAR_GUARDA_ALEX"], 0.9, "volta ativa sem hit; vizinho declarado se clip proprio esgotou"),
}
def main():
    kt = KT.read_text()
    if "TRIPLO21_ALEX_2026_12_29" in kt:
        print("ja aplicado"); return
    clip_re = re.compile(r'val (CLIP_\w+) by lazy \{ ClipAnim\("[^"]+", listOf\((.*?)\)(?:, loop = \w+)?\) \}', re.S)
    clips = {m.group(1): (m.start(2), m.end(2)) for m in clip_re.finditer(kt)}
    frame_re = re.compile(r'QuadroAnim\("([^"]+)", (\d+)([^)]*)\)')
    usados, trocas = set(), []
    for item in MAN["poses"]:
        pose = item["pose"]; alvo = f"a21_{pose}"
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
    linhas = "\n".join(f'        "a21_{p}" -> 1.1818f' for p in sorted(poses))
    fun = ("\n    // 0.506.0 triplo21 Alex: canvas 520 pes na base\n"
           "    private fun fatorPoseA2120261229(pose: String): Float? = when (pose) {\n"
           + linhas + "\n        else -> null\n    }\n")
    ancora = "        fatorPoseN2120261229(pose) ?:\n        1f"
    assert kt.count(ancora) == 1, kt.count(ancora)
    kt = kt.replace(ancora, "        fatorPoseN2120261229(pose) ?:\n        fatorPoseA2120261229(pose) ?:\n        1f", 1)
    ancora_fun = "    private fun fatorPosePvVideo(pose: String): Float? = when (pose) {"
    assert kt.count(ancora_fun) == 1
    kt = kt.replace(ancora_fun, fun+"\n"+ancora_fun, 1)
    lista = ", ".join(f'"a21_{p}"' for p in sorted(poses))
    ancora_pre = "    private val POSES_PRELOAD_TRIPLO21_NUSCAS = listOf("
    assert kt.count(ancora_pre) == 1
    kt = kt.replace(ancora_pre, "    // 0.506.0 triplo21 Alex (so alex; Sombra copia le a pasta alex)\n"
                    f"    private val POSES_PRELOAD_TRIPLO21_ALEX = listOf({lista})\n\n"+ancora_pre, 1)
    ramo = "                        POSES_PRELOAD_TRIPLO20_ALEX +\n"
    assert kt.count(ramo) == 1, kt.count(ramo)
    kt = kt.replace(ramo, ramo + "                        POSES_PRELOAD_TRIPLO21_ALEX +\n", 1)
    velho = 'private val VERSAO_JOGO = "0.505.0" /* TRIPLO21_NUSCAS_2026_12_29'
    assert kt.count(velho) == 1
    novo = ('private val VERSAO_JOGO = "0.506.0" /* TRIPLO21_ALEX_2026_12_29: '
            '24 poses novas a21_* do Alex preparacao/volta de taunt/vitoria/apanhar_aereo/tonto/cair/rolamento/esquiva/andar_tras/impacto_guarda/impacto_guarda_agachado/derrota/sair_guarda (folhas chroma magenta da opcao D + contato triplo20, '
            'conferidas uma a uma, nenhuma descartada, sem aprovacao do Guigo, careca bandana azul royal camiseta preta cargo azul royal munhequeiras pretas nao musculoso) canvas 520, '
            'cada uma substituindo slot blend a_b_* sem hit do clip proprio/vizinho declarado, ticks/caixas '
            'intactos (blend 121->97/942, Alex 480->504 poses novas); '
            'fatorPoseA2120261229 1.1818f, preload so alex, Sombra sem duplicar; '
            'ressalvas bracos definidos alguns, voltas le guarda, cair diagonal, derrota ajoelhado, ativas sem hit; Jhonatan fora; local sem subir ainda, nao pronto */ '
            '// 0.505.0 /* TRIPLO21_NUSCAS_2026_12_29')
    kt = kt.replace(velho, novo, 1)
    KT.write_text(kt)
    g = GRADLE.read_text()
    assert "versionCode = 568" in g and 'versionName = "0.505.0"' in g
    GRADLE.write_text(g.replace("versionCode = 568","versionCode = 569").replace('versionName = "0.505.0"','versionName = "0.506.0"'))
    (Path(__file__).parent/"trocas-clips.json").write_text(json.dumps(
        [{"pose":a,"slot_antigo":t,"clip":c,"quadro":i,"ressalva":r} for _p,t,a,c,i,r in trocas],
        ensure_ascii=False, indent=1), encoding="utf-8")
    for _p,t,a,c,i,r in trocas: print(a,"<-",t,c,i,r)
    print("versao 0.506.0/569 trocas",len(trocas))
if __name__ == "__main__": main()
